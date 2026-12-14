# Contributing to Codex Praedium

Thank you for helping build the standard. Every stakeholder and business model is welcome. Every contribution is public and is decided on the record.

> **Antitrust notice.** The Task Force is a public-policy effort. In any issue, pull request, meeting or channel, do **not** discuss or agree on commissions, fees, rebates, pricing or compensation; dividing markets or customers; boycotting any competitor, vendor, platform or business model; or admitting or excluding specific competitors from any MLS, association or service. Moderators will close or stop such discussions.

**Not technical? You don't need GitHub.** [Join the Task Force](https://join.realestateaitaskforce.com/) for town halls and workgroups, and the Task Force will file your input as public issues for you.

## Ways to contribute

1. **RFC feedback (anyone).** [Open an RFC issue](https://github.com/dmk23/codex-praedium/issues/new?template=rfc_feedback.md). Name the section or control, the jurisdiction, the consumer or fiduciary risk, and your proposed wording.
2. **Advisory track nomination.** [Nominate yourself or a colleague](https://github.com/dmk23/codex-praedium/issues/new?template=panel_nomination.md) for one of the five tracks: Technical, Products & AI Systems, Brokerage Operations & Supervision, State Legislative, Legal & Advocacy, Consumer & Fiduciary Advocacy, or Frontline Practitioners & End Users. Lobbying is coordinated through ARA's registered lobbyists.
3. **Pull requests (exact wording).** Fork the repository, create a branch, and edit the relevant file in `docs/`. Run `mkdocs build --strict` before you open the PR. CI runs the same check, and it fails on broken links or anchors.

## How decisions are made

Submissions are triaged to an advisory track. The track makes a recommendation, and the Core Drafting Committee decides. Public input is advisory: nothing is adopted automatically. Each decision is posted on the issue or PR with its rationale and any recusals. The full process is in [Governance & Leadership](docs/governance.md#how-decisions-are-made).

## Ground rules

* Follow the [Code of Discourse](docs/governance.md#code-of-discourse). Argue from consumer protection and fiduciary accountability, not from fees or competition.
* Do not promote, demo or link to commercial products or services.
* Disclose any commercial interest in the provision you are commenting on.
* Be civil and specific. Critique the text, not the person.

## Style for the standard

* Model Act text uses numbered sections and lettered subsections. Bracket state-specific choices, for example `[State]`, `[Commission]`, `[$____]`.
* Keep each fact in one canonical place and link to it rather than repeating it:
    * the Litmus Test and statehouse table: `index.md`
    * statutory definitions: `legislation.md` §2
    * tracks and policies: `governance.md`
* Cite outside sources with footnotes and links to the original.

## License

By contributing, you agree that your contribution is released under [CC0-1.0](LICENSE).
