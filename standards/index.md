# Technical Standard

**The Technical Standard turns the Model Act into controls that engineering and compliance teams can build, test and audit.** Each control (CP-1 to CP-8) cites the section of the [Model Act](https://realestateaitaskforce.com/legislation/index.md) it puts into practice. Brokerages can use it to choose vendors. Vendors can use it to show that their products comply. Regulators can use it as a reference point for what "reasonable supervision" of an AI system looks like.

Status: v0.1 Public RFC Draft

The controls are vendor-neutral and technology-neutral. They say *what* a system must guarantee, not which product or architecture to use. The Technical, Products & AI Systems track reviews them in public. See [Get Involved](https://realestateaitaskforce.com/participate/index.md).

______________________________________________________________________

## Controls

| Control  | Requirement                                      | Model Act                                                                                                        |
| -------- | ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| **CP-1** | Identifiable licensee and consumer disclosure    | [§4(a), §4(e)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)       |
| **CP-2** | Tier classification of every AI output           | [§4(b)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)              |
| **CP-3** | Pre-execution gate bound to the approved content | [§4(c)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)              |
| **CP-4** | Human escalation path                            | [§4(d)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)              |
| **CP-5** | Tamper-evident audit record                      | [§6(c)](https://realestateaitaskforce.com/legislation/#section-6-broker-supervision-of-ai-systems)               |
| **CP-6** | Client data confidentiality                      | [§5(c)](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation) |
| **CP-7** | Fair housing monitoring                          | [§7](https://realestateaitaskforce.com/legislation/#section-7-fair-housing-and-algorithmic-steering)             |
| **CP-8** | Written AI supervision policy                    | [§6(a)](https://realestateaitaskforce.com/legislation/#section-6-broker-supervision-of-ai-systems)               |

### Physical-world facts

Some of the most important facts in a transaction are physical: the condition of the property, its boundaries, and its surroundings. [Model Act §5(f)](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation) keeps a licensee's duties to inspect, investigate and disclose in force when AI is used. The controls below apply to those facts as follows:

- **Classification (CP-2).** Any statement to a consumer about physical condition, boundaries, improvements or surroundings is at least Tier 2, whatever its source.
- **Source labels.** Each condition statement carries a source label: *licensee-verified*, *third-party inspection*, *seller-provided*, *public record*, or *AI analysis of images or sensor data*. Unverified statements say so and recommend inspection.
- **Pre-execution gate (CP-3).** Disclosure forms, repair requests and addenda, repair-completion statements and walk-through releases are binding documents. The approving licensee records what was verified, and how.
- **Audit record (CP-5).** The record keeps the sources behind each condition statement in a Tier 2 or Tier 3 output.
- **Altered images.** Digitally altered or AI-generated property images are labeled, and the originals remain available, consistent with state rules such as California's [AB 723](https://legiscan.com/CA/text/AB723/).

See [Real Estate Is Physical](https://realestateaitaskforce.com/physical-world/index.md) for the reasoning and examples.

### CP-1. Identifiable Licensee and Disclosure

Every consumer-facing AI workflow carries the supervising licensee's ID and the supervising broker's ID. The system refuses to start a session without both. The disclosure is shown at or before the first substantive message, in the same channel as the conversation.

**Model disclosure:**

> You are communicating with an AI assistant operated by **[Brokerage name]**. Your licensed agent is **[Licensee name], license #[number]**, supervised by **[Broker name]**. The licensed agent and brokerage, not this software, are responsible to you. To speak with a person, **[reply "agent" / call number]**.

### CP-2. Tier Classification

Every AI output is tagged Tier 1 (informational), Tier 2 (advisory) or Tier 3 (binding) before it is released. If the classification is uncertain, the output is treated as the higher tier. Any output that contains a material term addressed to a counterparty is Tier 3.

### CP-3. Pre-Execution Gate

A Tier 3 output generated or modified by AI cannot leave the brokerage's systems until the supervising licensee approves it. The approval is bound to a cryptographic hash of the exact content, so any later change invalidates the approval. The reference implementation below is illustrative, and teams may implement the same guarantee in any language or workflow engine.

```
import hashlib
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Optional


class Tier(Enum):
    INFORMATIONAL = 1  # Model Act §4(b), Tier 1
    ADVISORY = 2       # Model Act §4(b), Tier 2
    BINDING = 3        # Model Act §4(b), Tier 3


class GateViolation(Exception):
    """Raised when an artifact can never be transmitted as configured."""


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Approval:
    licensee_id: str
    content_sha256: str  # hash of the exact content the licensee approved
    approved_at: datetime


@dataclass
class TransactionArtifact:
    artifact_id: str
    content: str
    tier: Tier
    generated_by_ai: bool
    supervising_licensee_id: str
    supervising_broker_id: str
    approval: Optional[Approval] = None


def may_transmit(artifact: TransactionArtifact) -> bool:
    """Pre-execution gate (Model Act §4(c); Technical Standard CP-3).

    Returns True only if the artifact may leave the brokerage's systems.
    Every call should be written to the audit log (CP-5), whatever the result.
    """
    if not artifact.supervising_licensee_id or not artifact.supervising_broker_id:
        raise GateViolation("No identifiable supervising licensee and broker (§4(a)).")

    if artifact.tier is not Tier.BINDING or not artifact.generated_by_ai:
        return True  # Tiers 1-2 follow disclosure and review rules, not this gate.

    approval = artifact.approval
    if approval is None:
        return False  # Awaiting licensee sign-off.
    if approval.licensee_id != artifact.supervising_licensee_id:
        raise GateViolation("Approver is not the assigned supervising licensee.")
    if approval.content_sha256 != sha256(artifact.content):
        return False  # Content changed after approval; a new approval is required.
    return True


def approve(artifact: TransactionArtifact, licensee_id: str) -> Approval:
    """Record a licensee's approval of the artifact's current content."""
    artifact.approval = Approval(
        licensee_id=licensee_id,
        content_sha256=sha256(artifact.content),
        approved_at=datetime.now(timezone.utc),
    )
    return artifact.approval
```

### CP-4. Human Escalation

A consumer can reach a human licensee at any point, using a stated keyword, button or phone number. Questions outside the system's configured scope are routed to a licensee instead of being answered. Escalations are logged, with time to human response.

### CP-5. Audit Record

For each Tier 2 and Tier 3 output, the system records:

- the output ID and tier;
- the AI output and the approved content (or their hashes);
- the reviewing licensee;
- the generation, approval and transmission timestamps;
- the recipient.

Records are append-only or hash-chained so that any alteration can be detected. They are kept for the retention period the state sets for transaction records.

### CP-6. Client Data Confidentiality

Approved vendors are contractually bound to: use client data only to provide the service; not train shared models on it without the client's informed written consent; not sell or disclose it; and maintain reasonable safeguards. The brokerage keeps these contract terms on file for each system in its AI inventory.

### CP-7. Fair Housing Monitoring

Systems that recommend properties, target advertising or communicate with consumers are tested before deployment, and then periodically, for outcomes that differ by protected class. Results and fixes are documented under the brokerage's AI supervision policy.

### CP-8. Written AI Supervision Policy

The brokerage keeps a written policy that covers the inventory, vendor due diligence, training, sampling review, complaints and error correction, and a named responsible person, as required by Model Act §6(a).

______________________________________________________________________

## Broker Compliance Checklist

- Every consumer-facing AI workflow is assigned to a named supervising licensee (CP-1).
- The model disclosure, or an equivalent the Commission has approved, appears at first contact (CP-1).
- Every AI output is classified by tier, and uncertain outputs default to the higher tier (CP-2).
- No AI-generated binding document can be sent without a content-bound licensee approval (CP-3).
- Consumers can reach a human licensee at any time (CP-4).
- Audit records for Tier 2 and 3 outputs are tamper-evident and kept for the state retention period (CP-5).
- Every AI vendor contract includes the client data terms (CP-6).
- AI systems are tested for fair housing outcomes before deployment and periodically after (CP-7).
- A written AI supervision policy is adopted, with training records and a named owner (CP-8).
- The engagement agreement tells clients which categories of AI are used, and at which tier (Model Act §5(b)).
- Statements about physical condition carry a source label, unverified statements recommend inspection, and no repair or condition is reported as verified on AI-gathered information alone (Model Act §5(f)).

______________________________________________________________________

## Future: monitoring and enforcement tools

**The Task Force intends to help create open tools that anyone can use to find and stop unlicensed AI brokerage: real estate commissions, attorneys general, MLSs, brokerages and consumer advocates.**

Why tools? Leading AI vendors can build safety measures into their own models, and that is worth encouraging. But capable open-source and open-weight models can be downloaded and run by anyone, outside any vendor's control. So asking the largest AI developers to block misuse can't be the whole answer. Unlicensed operators have to be found **by what they do in the market**, and at the scale of the internet that takes software. See [Why Inaction Is Not an Option](https://realestateaitaskforce.com/why-act-now/#model-vendors-cant-solve-this-alone).

Tools the Task Force hopes to facilitate, with partners, include:

| Tool                           | What it would do                                                                                                                | Primary users                  |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| **Marketplace monitor**        | Flags websites and apps that market transaction execution to a state's residents without a disclosed supervising licensee.      | Commissions, attorneys general |
| **Licensee disclosure check**  | Lets a consumer or regulator check that the licensee and brokerage named by an AI service exist and hold active licenses.       | Consumers, commissions         |
| **Listing-content monitor**    | Detects MLS listing content and photos reused outside licensed channels, to support MLS copyright and data-license enforcement. | MLSs, participants             |
| **Compliance self-assessment** | Lets a brokerage or vendor test its workflows against controls CP-1 to CP-8 and produce evidence for regulators.                | Brokerages, vendors            |
| **Bill scorecard**             | Compares introduced bills and amendments with the Litmus Test and the Model Act's components.                                   | Legislators, advocates         |

Guiding principles for these tools:

- **Open source:** the tools are built in public, like the standard itself.
- **Evidence for people to act on:** they flag conduct for human review. They don't make automated accusations.
- **Privacy-respecting:** they look at public marketing and transactions, not consumers' private data.
- **Independently verified:** where tools test compliance, their results should be checked independently, not taken from the company being tested. This follows the lesson of independent evaluation emerging in healthcare AI.

Technologists, MLS data teams and regulators who want to help shape these tools can join the **Technical, Products & AI Systems** track through [Get Involved](https://realestateaitaskforce.com/participate/#choose-your-track).
