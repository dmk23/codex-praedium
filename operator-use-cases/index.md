# Operator Use Cases

**This page is about the businesses that deploy AI, and how the same technology can be deployed the wrong way or the right way.** The patterns come from platforms that the Task Force Chair documented and submitted to California regulators in May 2025, the [2025 white papers](https://realestateaitaskforce.com/research/#the-foundational-white-papers), public discussion since then, and reviews of those platforms' public websites in late 2026. For what these patterns mean for buyers, sellers and tenants, see [Consumer Use Cases](https://realestateaitaskforce.com/consumer-use-cases/index.md).

How to read this page

Use cases describe **patterns, not companies**. Nothing on this page alleges that any specific business has broken the law. Whether a particular service requires a license is for regulators and courts to decide. The question here is narrower: *if a service works this way, for compensation, who is the accountable licensed fiduciary?* Every business model is welcome under Codex Praedium. The "right way" examples show that each pattern can be run lawfully.

Pivots don't close the gap

Several platforms documented in 2025 have since pivoted. One that ran an AI-managed FSBO marketplace now sells an unrelated investor tool. A pivot by one company doesn't change the law. With open-source agent toolkits and AI coding assistants, **anyone can launch the next unlicensed AI brokerage any day**. Until the law is clear and a commission is equipped to enforce it, the only thing preventing that is each operator's own choice. See [Why Inaction Is Not an Option](https://realestateaitaskforce.com/why-act-now/index.md).

## Summary

Patterns are organized in **four groups**, and each is numbered by group and then by pattern: OP-4.1 is the first pattern in group 4. Groups 1 to 3 come from documented services. Group 4 is illustrative.

1. [AI services that stand in for the agent](#1-ai-services-that-stand-in-for-the-agent): OP-1.1, OP-1.2, OP-1.3, OP-1.4
1. [Outreach, identity and leasing](#2-outreach-identity-and-leasing): OP-2.1, OP-2.2, OP-2.3
1. [Enablers and scale](#3-enablers-and-scale): OP-3.1, OP-3.2, OP-3.3
1. [The physical world (illustrative)](#4-the-physical-world-illustrative): OP-4.1, OP-4.2, OP-4.3

| #      | Pattern                                             | Regulated activity at issue                                             | Model Act                                                                                                                                                                                                                       |
| ------ | --------------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OP-1.1 | AI-managed FSBO marketplace                         | Listing, pricing and negotiating for both parties                       | [§3](https://realestateaitaskforce.com/legislation/#section-3-prohibition-on-unlicensed-autonomous-brokerage), [§4](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)                 |
| OP-1.2 | AI "home agent" that replaces the human             | Individual pricing advice, offer comparison, guidance to closing        | [§2(j)](https://realestateaitaskforce.com/legislation/#section-2-definitions), [§4(b)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)                                              |
| OP-1.3 | AI buyer guide that disclaims agency                | Advising buyers on price, terms and offers                              | [§3(c)](https://realestateaitaskforce.com/legislation/#section-3-prohibition-on-unlicensed-autonomous-brokerage), [§5](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation) |
| OP-1.4 | Subscription offer-writing and negotiation platform | Preparing binding documents and handling counters for a fee             | [§2(j)(2)](https://realestateaitaskforce.com/legislation/#section-2-definitions), [§9(a)(2)](https://realestateaitaskforce.com/legislation/#section-9-exemptions-and-safe-harbor)                                               |
| OP-2.1 | Autonomous AI voice and outreach agents             | Soliciting sellers and booking listing appointments                     | [§2(j)(5)](https://realestateaitaskforce.com/legislation/#section-2-definitions), [§4(e)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)                                           |
| OP-2.2 | Brokerage marketed as an "AI agent" persona         | Consumer confusion about who the fiduciary is                           | [§4(e)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements), [§5](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation)              |
| OP-2.3 | AI leasing agent                                    | Negotiating leases and screening tenants for owners                     | [§2(j)](https://realestateaitaskforce.com/legislation/#section-2-definitions), [§7](https://realestateaitaskforce.com/legislation/#section-7-fair-housing-and-algorithmic-steering)                                             |
| OP-3.1 | Listing-data scrapers feeding unlicensed agents     | Using MLS listing content without a license to power brokerage services | [§8](https://realestateaitaskforce.com/legislation/#section-8-enforcement)                                                                                                                                                      |
| OP-3.2 | Open-source "DIY real estate agent" toolkits        | Enabling anyone to deploy an unlicensed agent                           | [§2(i)](https://realestateaitaskforce.com/legislation/#section-2-definitions), [§3](https://realestateaitaskforce.com/legislation/#section-3-prohibition-on-unlicensed-autonomous-brokerage)                                    |
| OP-3.3 | Licensed firm automating fiduciary work at scale    | Nominal supervision of high-volume AI activity                          | [§3(d)](https://realestateaitaskforce.com/legislation/#section-3-prohibition-on-unlicensed-autonomous-brokerage), [§6(b)](https://realestateaitaskforce.com/legislation/#section-6-broker-supervision-of-ai-systems)            |
| OP-4.1 | Remote-only AI listing service                      | Pricing, describing and disclosing a property no one has seen           | [§5(f)](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation), [§4(b)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)           |
| OP-4.2 | Unaccompanied self-tours run by AI                  | Showing property and answering condition questions with no one present  | [§5(f)](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation), [§4(d)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)           |
| OP-4.3 | Remote AI transaction coordinator                   | Managing inspections, repairs and the walk-through from data alone      | [§5(f)](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation), [§4(c)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)           |

______________________________________________________________________

## 1. AI services that stand in for the agent

Documented services that advise, price, write offers or negotiate for consumers.

### OP-1.1. AI-managed FSBO marketplace

A nationwide for-sale-by-owner marketplace in which AI agents handle both sides: they help sellers list and price, field buyer inquiries, schedule showings and negotiate. The 2025 white paper described this pattern as an AI-run FSBO platform whose terms of service disclaim brokerage status while it performs a broker's functions.

Wrong way

The platform charges for the service, its AI negotiates between buyer and seller, and its terms say "we are not a brokerage." No licensee is named. One system advises both parties, and neither party has a fiduciary.

Right way

The marketplace operates under a licensed brokerage. A named supervising licensee is disclosed to each party, any dual representation is disclosed and consented to as state law requires, and offers and counteroffers are approved by a licensee before they are sent.

**Model Act:** [§3(b)–(c)](https://realestateaitaskforce.com/legislation/#section-3-prohibition-on-unlicensed-autonomous-brokerage) treat the unlicensed operator as engaged in brokerage and void the disclaimer. [§4](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements) sets out the compliant model. **Status, late 2026:** The documented platform has pivoted to an investor deal-screening product, and its marketplace pages no longer resolve. The pattern is easy to reproduce (see OP-3.2).

### OP-1.2. AI "home agent" that replaces the human

A consumer app that markets an AI agent as doing the work end to end. Its 2025 beta stated that AI would do all the work and replace humans. The current version recommends a list price or budget, compares homes and offers, preps, lists and prices a home, and guides the consumer through closing, with an option to bring in a human agent.

Wrong way

A paid service gives individualized pricing advice on a specific sale and guides the seller through offers, with no named licensee and no human review.

Right way

The same app offers general information and home-management help freely. When it gives transaction advice or prepares offers for pay, it does so under a named supervising licensee, with a visible path to a human and sign-off on offers before they are sent.

**Model Act:** Advisory output is Tier 2 and binding output is Tier 3 ([§4(b)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)). A consumer using a free tool for their own home is exempt ([§9(a)(2)](https://realestateaitaskforce.com/legislation/#section-9-exemptions-and-safe-harbor)).

### OP-1.3. AI buyer guide that disclaims agency

A buyer-only service that advises buyers on every key decision, including writing offers, while its FAQs disclaim any agency relationship.

Wrong way

The buyer believes they have an advocate. The terms say otherwise. No one owes them loyalty, confidentiality or disclosure.

Right way: observed in practice

By late 2026, the documented service operated in several states with licensed brokers leading every negotiation, named and licensed agents, a transaction coordinator, AI property insights and a commission credit to buyers. AI does the analysis, and a licensed fiduciary owns the offer. Low cost and licensee-in-the-loop are compatible.

**Model Act:** [§3(c)](https://realestateaitaskforce.com/legislation/#section-3-prohibition-on-unlicensed-autonomous-brokerage) and [§5](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation).

### OP-1.4. Subscription offer-writing and negotiation platform

A platform, on a monthly subscription, that turns a questionnaire into a complete set of offer documents. It then manages counters, amendments and seller communications through closing. It states that it is not a brokerage and that buyers sign on their own behalf, and it markets itself as a way to avoid agent commissions.

Wrong way

A paid operator generates binding contracts and handles negotiation communications for the consumer, with no licensee reviewing anything and no recourse if a contingency or deadline is mishandled.

Right way

Either the platform offers true self-help (blank forms and education, with the consumer doing the drafting and negotiating), or it offers preparation and negotiation services under a supervising licensee, at whatever price it chooses.

**Model Act:** [§2(j)(2)](https://realestateaitaskforce.com/legislation/#section-2-definitions) and the self-help limit in [§9(a)(2)](https://realestateaitaskforce.com/legislation/#section-9-exemptions-and-safe-harbor). The Act takes no position on fees.

______________________________________________________________________

## 2. Outreach, identity and leasing

Documented patterns in how AI contacts consumers, presents itself and handles leases.

### OP-2.1. Autonomous AI voice and outreach agents

A homeowner fills in a "what's my home worth?" form at 2:00 a.m., and an AI voice agent calls back within minutes, qualifies their intent to sell, and books a listing appointment. A related pattern is AI "seller farming": personalized AI-written outreach to homeowners in a target ZIP code to generate listings.

Wrong way

An unlicensed lead-generation operator's AI solicits sellers on its own, doesn't say it is an AI, and names no licensee. The appointment is then sold to the highest bidder.

Right way

A licensee or brokerage deploys the outreach under its own license. The AI identifies itself as AI, names the licensee and brokerage, follows telemarketing and anti-spam law, and hands the consumer to a human on request.

**Model Act:** Solicitation is regulated activity under [§2(j)(5)](https://realestateaitaskforce.com/legislation/#section-2-definitions), and disclosure is required at first contact under [§4(e)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements).

### OP-2.2. Brokerage marketed as an "AI agent" persona

A licensed brokerage markets a named AI persona as "the world's first AI real estate agent" that "pays you" a share of "her" commission, while licensed human agents in fact write the offers and handle the transaction. Its FAQs may say the AI can do "anything a traditional agent can do," including negotiating. Some versions also show inconsistent advertised rebate figures on different pages.

Wrong way

The consumer can't tell whether a person or a program is advising them, who their fiduciary is, or which advertised terms apply.

Right way

AI branding is fine. The named licensee who owes the consumer fiduciary duties is disclosed prominently, it is clear which steps are done by AI and which by licensed humans, and advertised compensation terms are accurate and consistent.

**Model Act:** Disclosure under [§4(e)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements), and fiduciary duties staying with the licensee under [§5](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation). This pattern is mostly compliant in structure. It shows why clear disclosure rules help licensed firms that use AI, too.

### OP-2.3. AI leasing agent

An AI system markets rentals, answers prospective tenants, screens applicants and negotiates lease terms for property owners, often around the clock and across many properties.

Wrong way

An unlicensed operator's AI negotiates leases for owners for a fee where state law requires a license, and screens tenants with criteria that have never been tested for discriminatory effects.

Right way

Leasing runs under a licensed broker or property manager where state law requires it. Screening criteria are documented and tested for fair housing compliance, and lease terms are approved by a licensee.

**Model Act:** [§2(j)](https://realestateaitaskforce.com/legislation/#section-2-definitions) (leasing for others) and [§7](https://realestateaitaskforce.com/legislation/#section-7-fair-housing-and-algorithmic-steering) (fair housing monitoring).

______________________________________________________________________

## 3. Enablers and scale

Documented patterns that supply data or code to unlicensed services, or stretch one license over automated volume.

### OP-3.1. Listing-data scrapers feeding unlicensed agents

Unlicensed AI agents need listing data: photos, descriptions, agent remarks and status changes. MLSs and their participants invest heavily in that content, and license it under strict terms. Web scrapers can harvest it at scale from listing displays and syndication feeds and use it to power AI services that market transaction execution to consumers, without any data license or brokerage license.

Wrong way

A scraper copies listing content and photos in violation of the data license, and an unlicensed AI service uses that content to advise buyers and draft offers. The MLS's intellectual property and the consumer's protection are lost together.

Right way

AI services get listing data through licensed feeds under MLS rules and display requirements, as a licensed participant or with one, and operate under licensee-in-the-loop.

**Why this matters for MLSs.** Copyright and data-license enforcement are MLS and participant rights under federal and contract law. A state license law cannot replace them, but the two efforts reinforce each other. Unlicensed AI operators often rely on unlicensed data, and the evidence that shows one frequently shows the other. Under [§8](https://realestateaitaskforce.com/legislation/#section-8-enforcement), the commission's enforcement program coordinates with MLSs and data licensors. The Task Force invites MLSs to help design [monitoring tools](https://realestateaitaskforce.com/standards/#future-monitoring-and-enforcement-tools) that serve both purposes. See the [invitation to MLSs](https://realestateaitaskforce.com/participate/#an-invitation-to-mlss).

### OP-3.2. Open-source "DIY real estate agent" toolkits

Free tutorials and code repositories show anyone how to build an autonomous AI agent for the home-buying process, with walkthrough videos.

Wrong way

Someone downloads a toolkit, adds payment processing, and launches an unlicensed AI "agent" service within days, in any state.

Right way

Publishing code and education stays free and lawful. Whoever deploys the agent to consumers for compensation does so as, or with, a licensee.

**Model Act:** It regulates the **operator**, whoever deploys the system for consumers ([§2(i)](https://realestateaitaskforce.com/legislation/#section-2-definitions)), not developers or the publication of code. That keeps the law focused on conduct and on firm constitutional footing.

### OP-3.3. Licensed firm automating fiduciary work at scale

A well-capitalized licensed brokerage commits publicly to an "AI-first" model and to sharply reducing its human agents. Consumers deal mostly with the platform, while a small licensed staff is nominally responsible for a very large volume of AI-driven transactions.

Wrong way

One license covers thousands of AI interactions that no person reviews. The consumer gets the form of licensing without the substance.

Right way

Automate freely, with supervisory capacity proportionate to the AI activity, review of every binding approval, and audit records that show the supervision actually happened.

**Model Act:** [§6(b)](https://realestateaitaskforce.com/legislation/#section-6-broker-supervision-of-ai-systems) supervisory capacity, and [§3(d)](https://realestateaitaskforce.com/legislation/#section-3-prohibition-on-unlicensed-autonomous-brokerage) on lending a license.

______________________________________________________________________

## 4. The physical world (illustrative)

**Illustrative patterns**, not documented services: they describe how AI services built today could easily handle the physical side of a transaction, and the consumer harms that follow. Each one is a plausible extension of tools already on the market. See [Real Estate Is Physical](https://realestateaitaskforce.com/physical-world/index.md).

### OP-4.1. Remote-only AI listing service

A service lists a home without anyone visiting it. The seller uploads phone photos and answers a questionnaire. AI writes the description, recommends the price, enhances the photos and fills in the seller's disclosure form from the seller's answers.

Wrong way

No one representing the seller ever sees the property. Defects that a visit would have revealed go unmentioned, the photos are enhanced without disclosure, and the price reflects the pictures rather than the house. Buyers who rely on the listing are misled, and the seller faces liability for disclosures an AI drafted.

Right way

AI does the drafting, research and photo work. A licensee walks the property, or arranges for it to be inspected, before the listing goes live. They check the description and measurements against what they saw, make sure altered images are labeled, and review the disclosures with the seller. Where state law imposes a visual-inspection duty, such as [California Civil Code § 2079](https://codes.findlaw.com/ca/civil-code/civ-sect-2079/), the licensee performs it.

**Model Act:** Pricing advice is Tier 2 ([§4(b)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)). [§5(f)](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation) keeps the licensee's duties to inspect, investigate and disclose in place, and requires statements about condition to show their source.

### OP-4.2. Unaccompanied self-tours run by AI

A platform lets buyers or renters tour homes alone with a smart-lock code, while an AI assistant answers their questions by chat. Self-touring is already common in single-family rentals and some home sales.

Wrong way

The AI answers questions about condition, noise, the neighborhood and the HOA from whatever data it has, and no one checks. Identity checks are minimal, vacant homes are exposed, and a visitor who notices a problem has no one to tell.

Right way

Self-touring stays available as a convenience. A named licensee supervises the program and verifies visitors' identities. Questions about condition or the neighborhood go to a person who knows the property, and the licensee checks the home regularly between visits.

**Model Act:** Escalation to a human ([§4(d)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)); [§5(f)](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation) for statements about condition; fair housing monitoring of who is offered tours ([§7](https://realestateaitaskforce.com/legislation/#section-7-fair-housing-and-algorithmic-steering)).

### OP-4.3. Remote AI transaction coordinator

An AI coordinator manages the transaction from contract to close: it schedules inspections, builds the repair request, tracks repairs and sends the buyer a walk-through checklist.

Wrong way

Repairs are marked complete on the seller's word and a photo. The walk-through is a form the buyer fills out alone. When the inspector's report reveals something serious, the system treats it as one more line item.

Right way

AI keeps the schedule and the paperwork. A licensee reads the inspection findings in context, recommends specialists, confirms that repairs were done, with receipts and permits, and attends the walk-through before anything binding is signed.

**Model Act:** Repair addenda and releases are binding documents that need pre-execution sign-off ([§4(c)](https://realestateaitaskforce.com/legislation/#section-4-licensee-in-the-loop-requirements)). [§5(f)](https://realestateaitaskforce.com/legislation/#section-5-fiduciary-duties-in-ai-assisted-representation) applies to statements that repairs were completed.

______________________________________________________________________

## Report a use case

If you know of an AI service that appears to perform regulated brokerage activity without a supervising licensee, or a scraper using listing data without a license, submit it as a **case report** through the [RFC template](https://github.com/dmk23/codex-praedium/issues/new?template=rfc_feedback.md), or [join the Task Force](https://join.realestateaitaskforce.com/) and tell us in a workgroup. Public submissions describe conduct and must not accuse named parties. Documentation intended for regulators can be shared privately with the Task Force.
