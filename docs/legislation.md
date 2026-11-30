---
title: Model Act
description: The Fiduciary AI Accountability Act, model state legislation that requires a named, licensed human fiduciary to supervise any AI system performing regulated real estate brokerage activity.
---

# Model Act: The Fiduciary AI Accountability Act

!!! info "Status: v0.1 Public RFC Draft"
    This is model language for public comment. It is not legal advice, and it is not a bill pending in any legislature. Bracketed text such as `[State]`, `[Commission]` or `[$____]` marks choices that each state's legislative counsel must adapt to local law. Comments are open through **January 31, 2027**. See [Get Involved](participate.md).

**Software may assist in a real estate transaction. It may not replace a state-licensed human fiduciary.** The Act draws that line by *activity*, not by technology. When software does what a licensee does, a named licensee must supervise it and answer for it. The same rules apply to traditional brokerages, virtual firms, teams and digital platforms.

The Act has ten sections. Terms in quotation marks are defined in [Section 2](#section-2-definitions). Plain-language explanations are in the [Glossary](definitions.md). The [Technical Standard](standards.md) shows how a brokerage or vendor puts each section into practice.

---

## Section 1. Short Title, Findings and Purpose

**(a) Short title.** This Act may be cited as the Fiduciary AI Accountability Act.

**(b) Findings.** The Legislature finds that:

1. Real estate licensing laws protect the public in what is, for most consumers, the largest financial transaction of their lives.
2. Artificial intelligence systems can now carry out activities reserved by law to licensees, such as advising on price, negotiating terms and preparing offers, with little or no human involvement.
3. Software terms of service and disclaimers are being used to deny that such activity is brokerage. Consumers are left without a fiduciary, without a license to hold accountable, and without a regulator with clear jurisdiction.
4. A consumer harmed by an unlicensed operator has none of the protections that license law provides: no fiduciary, no mandated agency or property disclosures, no disciplinary process, and no access to the [State real estate recovery fund].
5. Licensed professionals and consumers benefit from AI tools. The public interest is best served by rules that are technology-neutral and apply equally to every business model.

**(c) Purpose.** The purpose of this Act is to ensure that whenever an AI system performs regulated brokerage activity, an identifiable licensee supervises it and is accountable for it, and the [Commission] can enforce the law against anyone who performs that activity without a license. It is not the purpose of this Act to restrict the development or use of AI tools by licensees or consumers.

---

## Section 2. Definitions

As used in this Act:

**(a) "AI system"** means software that uses machine learning, a large language model or a similar technique to generate content, recommendations, decisions or actions.

**(b) "Agentic AI system"** means an AI system that can take actions toward a goal, including sending communications, completing documents or interacting with other systems, with limited or no human direction for each action.

**(c) "Binding transaction document"** means an offer, counteroffer, acceptance, purchase or lease agreement, addendum or amendment, or any other communication that creates, modifies or terminates a legal obligation of a party to a real estate transaction.

**(d) "Commission"** means the [State Real Estate Commission or other licensing authority].

**(e) "Compensation"** means anything of value received directly or indirectly in connection with a real estate transaction or a consumer's use of an AI system for a transaction. It includes a commission, flat fee, subscription or software fee charged to a consumer, lead or referral fee, revenue share, rebate arrangement, and the sale or monetization of consumer data.

**(f) "Consumer"** means a buyer, seller, landlord, tenant or prospective party to a real estate transaction who uses or is served by an AI system.

**(g) "Licensee"** means a person holding an active real estate broker or salesperson license under [cite State license law].

**(h) "Material term"** means price; financing, appraisal or inspection contingencies; earnest money; closing or possession dates; concessions or credits; compensation of any licensee; and any other term the [Commission] designates by rule.

**(i) "Operator"** means a person who deploys, controls or offers to consumers an AI system that performs regulated brokerage activity, whether or not that person developed the system.

**(j) "Regulated brokerage activity"** means any act for which a license is required under [cite State license law] when performed for another and for compensation, including:

1. negotiating, or offering to negotiate, the sale, purchase, lease or exchange of real property;
2. preparing, presenting or transmitting a binding transaction document;
3. advising a consumer on price, terms or strategy for a specific property transaction; and
4. representing, or holding oneself out as representing, a buyer, seller, landlord or tenant; and
5. soliciting, on behalf of another, a listing or a prospective buyer, seller, landlord or tenant.

Whether an act is regulated brokerage activity depends on what is done, not on how the person performing it describes itself or its service.

**(k) "Supervising broker"** means the [broker of record / designated or managing broker] responsible under [State law] for supervising a licensee.

**(l) "Supervising licensee"** means the licensee assigned to a consumer-facing AI workflow under [Section 4(a)](#section-4-licensee-in-the-loop-requirements).

---

## Section 3. Prohibition on Unlicensed Autonomous Brokerage

**(a)** No person may, for compensation, use or offer an AI system to perform regulated brokerage activity unless that person is a licensee or a brokerage licensed under [State law], and the activity is supervised in accordance with Sections 4 through 6.

**(b)** An operator that is not a licensee and offers an AI system that performs regulated brokerage activity is engaged in unlicensed brokerage within the meaning of [cite State unlicensed-activity statute].

**(c)** No terms of service, disclaimer or other agreement may waive or limit the requirements of this Act, the licensing requirements of [State law], or the fiduciary duties owed by a licensee. Any such term is void as against public policy. To the extent permitted by federal law, a forum-selection clause, liability waiver or limitation of remedies that would prevent a consumer from enforcing this Act is likewise void. No agreement may limit a consumer's right to file a complaint with the [Commission].

**(d) Lending a license.** A licensee who allows an operator to use the licensee's license, name or brokerage affiliation for an AI system that the licensee does not actually supervise under Section 6 violates this Act. That licensee is jointly and severally liable with the operator.

!!! note "Drafter's commentary"
    Section 3 follows the structure of existing unlicensed-practice statutes. As the Task Force's [April 2025 white paper](research.md#timeline) put it, license law defines regulated activities by their nature, not by the label an actor applies to them. Section 3 turns on what the system *does* for compensation, not on what the software is called. The [Problem Use Cases](use-cases.md) page describes the patterns it is aimed at. Subsection (c) closes the "it's just software" defense. Subsection (d) closes the "thin-broker" loophole, where one license is used as a rubber stamp for activity no human reviews.

---

## Section 4. Licensee-in-the-Loop Requirements

**(a) Identifiable supervising licensee.** Every consumer-facing AI workflow that performs regulated brokerage activity must be assigned to a named supervising licensee.

**(b) Tiers of AI output.** Each output of an AI system used in regulated brokerage activity falls into one of three tiers. The obligations for each tier are:

| Tier | What it covers | Required oversight |
| :--- | :--- | :--- |
| **Tier 1: Informational** | General information about properties, markets or the transaction process that is not tailored advice for a specific transaction | The disclosure in subsection (e) |
| **Tier 2: Advisory** | Advice to a specific consumer on price, terms or strategy for a specific transaction, and negotiation communications that do not themselves create obligations | The disclosure; escalation under subsection (d); after-the-fact review by the supervising licensee under the brokerage's policy in Section 6; prompt correction of material errors |
| **Tier 3: Binding** | Binding transaction documents, and communications of material terms to a counterparty | Pre-execution sign-off under subsection (c) |

**(c) Pre-execution sign-off.** No binding transaction document that was generated or modified by an AI system may be transmitted until the supervising licensee has reviewed its final content and recorded an approval. This applies to transmission to a counterparty, a counterparty's agent, an escrow or closing agent, or any system that executes the document. The approval must identify the licensee, the time, and the exact content approved. Any change to the content after approval requires a new approval.

**(d) Escalation to a human.** When a consumer asks, or when a question falls outside the scope the AI system is configured to handle, the communication must be routed to the supervising licensee or another licensee of the same brokerage [within a reasonable time / within one business day].

**(e) Consumer disclosure.** At or before the first substantive interaction, the consumer must receive a clear and conspicuous disclosure, in the same medium as the interaction, stating:

1. that the consumer is interacting with an AI system;
2. the supervising licensee's name, license number and supervising brokerage;
3. how to reach a human licensee; and
4. that fiduciary duties, where they exist, are owed by the licensee and brokerage, not by the software; and
5. every disclosure that [State law] requires of a licensee in the same circumstances, including agency relationship disclosures.

The [Commission] may prescribe the form of the disclosure. A model disclosure appears in the [Technical Standard](standards.md#cp-1-identifiable-licensee-and-disclosure).

!!! note "Drafter's commentary"
    The tiers make the rule workable. A licensee doesn't have to approve every chat message. Advice must be reviewable and escalation must be available, and nothing binding goes out without human sign-off. Tying the approval to the exact content, in subsection (c), stops a document from being changed after it has been approved. The disclosure and escalation requirements follow the same approach as California's 2025 law on companion chatbots (SB 243): tell users they are dealing with AI, prevent foreseeable harm, and hand off to a human when the stakes call for it. This section applies that approach to real estate, where the human is a licensed fiduciary.

---

## Section 5. Fiduciary Duties in AI-Assisted Representation

**(a) Duties are not delegable.** Using an AI system does not reduce or delegate any fiduciary duty a licensee owes under [State law] or an agency agreement. These include the duties of loyalty, obedience, disclosure, confidentiality, reasonable care and accounting.

**(b) Disclosure of AI use to the client.** A licensee representing a consumer must disclose in writing, in or with the representation agreement, the categories of AI systems used in the representation and the tier at which each operates.

**(c) Client data confidentiality.** A licensee may not enter a client's confidential information into an AI system unless the provider is contractually bound to:

1. use the information only to provide the service to the licensee or brokerage;
2. not use it to train models made available to others without the client's informed written consent;
3. not sell, license or disclose it except as required by law; and
4. maintain reasonable administrative, technical and physical safeguards.

**(d) Conflicts of interest.** Some AI systems make recommendations that could be influenced by the operator's or licensee's financial interest, such as an affiliated lender, title company or listing. In that case the interest must be disclosed to the consumer before the recommendation is made.

**(e) Allocation of accountability.** The supervising licensee and supervising broker are accountable to the client for the AI system's outputs as if the licensee had performed the act personally. Nothing in this section relieves an operator, developer or vendor of liability under this Act or any other law.

!!! note "Drafter's commentary"
    Subsection (e) keeps the client's remedy simple: there is always a licensed person who owes the duty. Vendors are not given a free pass. Their liability for unlicensed brokerage (Section 3), consumer protection violations and contract breaches remains in place.

---

## Section 6. Broker Supervision of AI Systems

**(a) Written AI supervision policy.** Every brokerage whose licensees use AI systems in regulated brokerage activity must adopt and enforce a written policy that includes:

1. an inventory of approved AI systems and the tier at which each operates;
2. vendor due diligence, including the data terms required by [Section 5(c)](#section-5-fiduciary-duties-in-ai-assisted-representation);
3. training for licensees before they use an approved system;
4. periodic review of a representative sample of Tier 2 outputs, and of all Tier 3 approvals;
5. a procedure for consumer complaints and for correcting AI errors; and
6. the designation of the person responsible for the policy.

**(b) Supervisory capacity.** The supervising broker must have reasonable capacity to supervise the volume of AI-assisted activity conducted under the brokerage's license. The [Commission] may set factors by rule. A structure in which a licensee is nominally responsible for AI activity that the licensee cannot realistically review is not reasonable supervision.

**(c) Audit records.** For each Tier 2 and Tier 3 output, the brokerage must keep a record of the AI output, the content approved, the reviewing licensee, the timestamps and the transmission. The record must be protected against alteration and kept for [the retention period for transaction records under State law / ____ years].

**(d) Model-neutral application.** This section applies equally to every licensed entity, whatever its business model, size or technology.

---

## Section 7. Fair Housing and Algorithmic Steering

**(a)** No person may use an AI system in regulated brokerage activity in a way that steers, limits or discriminates against any consumer on a basis prohibited by the federal Fair Housing Act, 42 U.S.C. § 3601 et seq., or [cite State fair housing law].

**(b)** The policy required by Section 6(a) must include periodic testing and monitoring for discriminatory outcomes in AI systems used for property recommendations, advertising or consumer communications.

**(c)** Nothing in this Act limits any obligation under federal or state fair housing law.

---

## Section 8. Enforcement

**(a) Jurisdiction.** The [Commission] has jurisdiction over any person, licensed or not, who violates this Act.

**(b) Administrative remedies.** The [Commission] may investigate, issue subpoenas and cease-and-desist orders, and impose civil penalties of up to [$____] per violation. Each consumer transaction counts as a separate violation. The [Commission] may also seek injunctive relief, restitution and disgorgement of compensation. The [Attorney General] has concurrent authority under [cite State consumer protection statute].

**(c) Licensee discipline.** A violation by a licensee is grounds for discipline under [cite State license law].

**(d) Private right of action.** A consumer harmed by a violation of Section 3 may bring a civil action against the operator and any licensee liable under Section 3(d). The consumer may recover actual damages, the return of all compensation paid, [up to three times actual damages for knowing violations], and reasonable attorney's fees and costs. Remedies against licensees under existing law are preserved.

**(e) Consumer recovery.** A consumer harmed by AI-assisted regulated brokerage activity of a licensee may seek recovery from the [State real estate recovery fund] on the same terms as for any other act of that licensee.

**(f) Remedies are cumulative.** The remedies in this Act are in addition to any other remedy available by law.

---

## Section 9. Exemptions and Safe Harbor

**(a) Exemptions.** Sections 3 and 4 do not apply to:

1. AI tools a licensee uses internally, where the licensee personally reviews the output before it reaches a consumer or counterparty. Sections 5 through 7 continue to apply.
2. A consumer using an AI system to act on the consumer's own behalf in the consumer's own transaction. This paragraph does not exempt an operator who, for compensation, prepares binding transaction documents for the consumer or negotiates on the consumer's behalf.
3. The publication of general information to the public, including listings, market data and automated value estimates that are not individualized representation of a consumer.
4. An attorney licensed in [State] acting within the practice of law, and a licensed or certified appraiser acting under [cite State appraisal law].
5. A lead-generation or referral service that only collects consumer inquiries and refers them to licensees, and does not negotiate, advise or prepare documents, as permitted by [State law].
6. A technology provider that supplies an AI system to licensees but does not itself offer that system to consumers. The licensee who deploys the system is the operator.

**(b) Safe harbor.** A licensee and brokerage that comply with Sections 4 through 7 and the [Commission]'s rules are presumed to have reasonably supervised the AI system. The presumption may be rebutted by clear and convincing evidence.

!!! note "Drafter's commentary"
    The exemptions keep the Act focused on representation for compensation. General information, consumer self-help and the tools licensees already use stay legal. Because the Act regulates the conduct of brokerage rather than the publication of information, it is also on firmer constitutional footing.

---

## Section 10. Rulemaking, Severability and Effective Date

**(a) Rulemaking.** The [Commission] shall adopt rules to implement this Act within [12] months of enactment.

**(b) Severability.** If any provision of this Act, or its application to any person or circumstance, is held invalid, the invalidity does not affect the other provisions or applications of the Act.

**(c) Effective date.** This Act takes effect [one year] after enactment, to give brokerages and operators time to comply.

---

## Using the Act

* **Lawmakers and staff:** Measure this Act, or any other AI bill, against the [3-Point Legislative Litmus Test](index.md#the-3-point-legislative-litmus-test). This Act is drafted to meet all three points.
* **Brokerages and vendors:** The [Technical Standard](standards.md) maps each section to concrete controls and a compliance checklist.
* **Everyone:** Propose line-by-line amendments through the [Public RFC process](participate.md#submit-public-feedback-rfc-process).
