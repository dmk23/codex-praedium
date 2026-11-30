---
title: Problem Use Cases
description: Anonymized real-world patterns of AI systems performing regulated real estate brokerage activity without a supervising licensee, and how the Model Act addresses each one.
---

# Problem Use Cases

**These are the patterns that make the Model Act necessary.** Each one is drawn from platforms that the Task Force Chair documented and submitted to California regulators in May 2025, from the [December 2025 white paper](research.md#timeline), and from a review of those platforms' public websites in November 2026.

!!! note "How to read this page"
    Use cases are described as **patterns, not companies**. Nothing on this page alleges that any specific business has broken the law. Whether a particular service needs a license is for regulators and courts to decide. The question this page asks is narrower: *if a service works this way, for compensation, who is the accountable licensed fiduciary?* Where the answer is "no one," the law needs to be enforced or clarified.

## Where this list comes from

In May 2025, after the [April 2025 white paper](research.md#timeline) was circulated, the Chair sent California Department of Real Estate legal staff a documented list of platforms deploying AI agents in ways that appeared to require a broker license. The list included links to each platform's home page, FAQs, terms of service and product walkthroughs. He described it as "a summary of use cases that need to be brought under legitimate regulatory oversight," so that the innovation would ultimately benefit consumers with proper protections. As of November 2026, the Task Force is not aware of any public enforcement action on these use cases. A commission can't act decisively without a clear statutory mandate, and the [Model Act](legislation.md) is written to provide one.

Several of the documented platforms have since changed. Those changes are noted below, because they show both how quickly the market moves and that a compliant model is achievable.

## Summary

| # | Pattern | Regulated activity at issue | Model Act |
| :--- | :--- | :--- | :--- |
| UC-1 | AI-managed FSBO marketplace | Soliciting and managing listings, negotiating for sellers and buyers | [§3](legislation.md#section-3-prohibition-on-unlicensed-autonomous-brokerage), [§4](legislation.md#section-4-licensee-in-the-loop-requirements) |
| UC-2 | AI "home agent" that replaces the human | Individualized pricing advice, offer comparison, guidance to closing | [§2(j)](legislation.md#section-2-definitions), [§4(b)](legislation.md#section-4-licensee-in-the-loop-requirements) |
| UC-3 | AI buyer guide that disclaims agency | Advising buyers on price, terms and offers | [§3(c)](legislation.md#section-3-prohibition-on-unlicensed-autonomous-brokerage), [§5](legislation.md#section-5-fiduciary-duties-in-ai-assisted-representation) |
| UC-4 | Subscription offer-writing and negotiation platform | Preparing binding documents and handling counters for a fee | [§2(j)(2)](legislation.md#section-2-definitions), [§9(a)(2)](legislation.md#section-9-exemptions-and-safe-harbor) |
| UC-5 | Autonomous AI voice agent soliciting listings | Soliciting sellers and booking listing appointments | [§2(j)(5)](legislation.md#section-2-definitions), [§4(e)](legislation.md#section-4-licensee-in-the-loop-requirements) |
| UC-6 | Open-source "DIY real estate agent" toolkits | Enables any operator to deploy unlicensed agents | [§2(i)](legislation.md#section-2-definitions), [§3](legislation.md#section-3-prohibition-on-unlicensed-autonomous-brokerage) |
| UC-7 | Licensed firm automating fiduciary work at scale | Nominal supervision of high-volume AI activity | [§3(d)](legislation.md#section-3-prohibition-on-unlicensed-autonomous-brokerage), [§6(b)](legislation.md#section-6-broker-supervision-of-ai-systems) |

---

## UC-1. AI-managed FSBO marketplace

**Pattern.** A nationwide for-sale-by-owner marketplace in which AI agents manage both sides: they help sellers list and price, field buyer inquiries, schedule showings, and negotiate terms. The terms of service state that the platform is not a brokerage, while the service does what brokers do. When it was documented in 2025, the platform showed active listings in California and was reporting nationwide growth.

**Why it matters.** Soliciting and managing listings for sale and negotiating for buyers and sellers are core licensed activities in every state. A disclaimer in the terms of service doesn't change what the software does.

**What the Model Act does.** It treats the operator as engaged in unlicensed brokerage ([§3(b)](legislation.md#section-3-prohibition-on-unlicensed-autonomous-brokerage)) and voids the disclaimer ([§3(c)](legislation.md#section-3-prohibition-on-unlicensed-autonomous-brokerage)). The same service is lawful if it runs under a named supervising licensee with pre-execution sign-off ([§4](legislation.md#section-4-licensee-in-the-loop-requirements)).

**Status, November 2026.** The documented platform has repositioned as an AI deal-screening tool for real estate investors. Its FSBO marketplace pages no longer resolve. The pattern itself remains easy to reproduce (see UC-6).

## UC-2. AI "home agent" that replaces the human

**Pattern.** A consumer app that markets an AI agent as doing the work end to end. The 2025 beta stated plainly that AI would do all the work and replace humans. The current version presents a personal AI agent for homeowners that, among other services, recommends a list price or budget, compares homes and offers, preps, lists and prices a home, and guides the consumer through closing. Bringing in a human agent is optional, step by step.

**Why it matters.** Recommending a list price for a specific home and guiding a seller through offers is individualized advice in a specific transaction, which is regulated brokerage activity when done for compensation. A consumer relying on the app may have no idea who, if anyone, owes them a fiduciary duty.

**What the Model Act does.** Advisory output is Tier 2: it needs a named supervising licensee, a disclosure, and a path to a human ([§4(b)](legislation.md#section-4-licensee-in-the-loop-requirements)). Offers and counteroffers are Tier 3 and need sign-off before they are sent. A consumer using a free tool to manage their own home is exempt ([§9(a)(2)](legislation.md#section-9-exemptions-and-safe-harbor)). An operator paid to advise them on a specific sale is not.

**Status, November 2026.** Offered as early access. Whether and how users pay, and which steps a licensee supervises, aren't stated on the public site.

## UC-3. AI buyer guide that disclaims agency

**Pattern.** A buyer-only service that advises buyers on every key decision, including writing offers, while its FAQs disclaim any agency relationship. When documented in 2025, it focused on a state its founders apparently viewed as lightly regulated.

**Why it matters.** Advising a buyer on price and terms and preparing their offer is buyer representation. A buyer who believes they have an advocate may have no one who owes them loyalty, disclosure or confidentiality.

**What the Model Act does.** Fiduciary duties stay with a licensee and can't be disclaimed ([§3(c)](legislation.md#section-3-prohibition-on-unlicensed-autonomous-brokerage), [§5](legislation.md#section-5-fiduciary-duties-in-ai-assisted-representation)).

**Status, November 2026: a model of compliance.** The documented service now operates in three states with licensed brokers who lead every negotiation, named and licensed agents, a transaction coordinator, AI-powered property insights, and a commission credit to buyers. This is close to licensee-in-the-loop in practice: AI does the analysis, and a licensed fiduciary owns the offer. It shows the Model Act asks for something achievable, and that it is compatible with low-cost, consumer-friendly pricing.

## UC-4. Subscription offer-writing and negotiation platform

**Pattern.** A platform, charging a monthly subscription, that turns a questionnaire into a complete set of offer documents. It then manages counters, amendments and communications with the seller, with deadline alerts and e-signature through closing. It states that it is not a brokerage and does not provide real estate services, and that buyers sign contracts on their own behalf. It markets itself as a way to avoid agent commissions.

**Why it matters.** A consumer is free to represent themselves. When a paid operator generates binding transaction documents and handles negotiation communications, the line between self-help and unlicensed preparation and negotiation for another person becomes unclear, and so does the consumer's recourse when a deadline or contingency is mishandled.

**What the Model Act does.** It draws that line explicitly. Consumer self-help is exempt ([§9(a)(2)](legislation.md#section-9-exemptions-and-safe-harbor)). An operator who, for compensation, prepares binding transaction documents or negotiates for the consumer is performing regulated brokerage activity ([§2(j)(2)](legislation.md#section-2-definitions)). The Act takes no position on fees. A low-cost offer service is fully lawful under a supervising licensee.

**Status, November 2026.** Operating, with a monthly subscription, and marketed nationwide.

## UC-5. Autonomous AI voice agent soliciting listings

**Pattern.** A homeowner fills in a "what's my home worth?" form at 2:00 a.m. An AI voice agent calls them back within minutes, qualifies their intent to sell, handles objections, and books a listing appointment. No human is involved and no licensee is disclosed. The [December 2025 white paper](research.md#timeline) describes this capability as available today.

**Why it matters.** Soliciting sellers for a listing is a licensed activity. When the caller is software deployed by an unlicensed lead-generation operator, the consumer is being solicited by no one who is accountable.

**What the Model Act does.** It names solicitation as regulated brokerage activity ([§2(j)(5)](legislation.md#section-2-definitions)). It requires the AI disclosure and the supervising licensee's identity at the first substantive interaction ([§4(e)](legislation.md#section-4-licensee-in-the-loop-requirements)), consistent with the disclosure and human-handoff approach of California's 2025 companion-chatbot law.

## UC-6. Open-source "DIY real estate agent" toolkits

**Pattern.** Free tutorials and open-source code repositories that show anyone how to build an autonomous AI real estate agent for the home-buying process, with walkthrough videos. These are not companies, and publishing code is not brokerage. But they mean that copycat unlicensed services can be launched in days.

**Why it matters.** Enforcement that relies on spotting a few well-known startups won't keep up. The law has to attach to whoever *deploys* the agent for compensation.

**What the Model Act does.** It regulates the **operator**, meaning whoever deploys and controls the system for consumers ([§2(i)](legislation.md#section-2-definitions)), not the developer or the publication of code. That keeps the Act focused on conduct.

## UC-7. Licensed firm automating fiduciary work at scale

**Pattern.** A well-capitalized, licensed brokerage publicly commits to an "AI-first" model and to drastically reducing its human agents. Consumers deal mostly with the platform, while a small licensed staff is nominally responsible for a very large volume of AI-driven transactions.

**Why it matters.** Holding a license is not the same as supervising. If one license covers thousands of AI interactions that no person reviews, the consumer gets the form of licensing without its substance.

**What the Model Act does.** It requires supervisory capacity proportionate to the AI activity ([§6(b)](legislation.md#section-6-broker-supervision-of-ai-systems)), review of all Tier 3 approvals, and audit records. It treats lending a license to unsupervised software as a violation ([§3(d)](legislation.md#section-3-prohibition-on-unlicensed-autonomous-brokerage)). Licensed firms can automate as much as they like, provided a licensee can actually supervise what is automated.

---

## Report a use case

If you know of an AI service that appears to perform regulated brokerage activity without a supervising licensee, submit it as a **consumer-harm case report** through the [RFC template](https://github.com/dmk23/codex-praedium/issues/new?template=rfc_feedback.md). Describe the pattern, the state, and what the consumer experiences. Public submissions should describe conduct and must not accuse named parties. Documentation intended for regulators can be sent privately through the [American Real Estate Association](https://americanrea.org).
