# Codex Praedium

**The open standard for licensee-in-the-loop AI in real estate.**
Published by the [Real Estate AI Task Force](https://realestateaitaskforce.com/), an initiative of the [American Real Estate Association](https://americanrea.org).

**Website: [RealEstateAITaskForce.com](https://realestateaitaskforce.com/)** · **Join: [Join.RealEstateAITaskForce.com](https://join.realestateaitaskforce.com/)** · Status: **v0.1 Public RFC Draft**, open for comment through January 31, 2027 · License: [CC0-1.0](LICENSE)

---

## What it is

Codex Praedium (Latin for "Code of Real Property") sets one rule for AI in real estate: **software may assist in a transaction, but it may not replace a state-licensed human fiduciary.** The framework was first set out in the Chair's April 17, 2025 white paper ([PDF](https://joinrefb.com/api/v1/file/2a92f2be-f789-4eff-af39-b2fa1d30cd49.pdf)). See the [timeline](docs/research.md#timeline). The standard has three parts:

| Component | What it does | Source |
| :--- | :--- | :--- |
| **Bill Memo & Model Act** | A generic bill memo for legislative staff, and the Fiduciary AI Accountability Act, a ten-section reference framework that every state adapts to its own law. | [`docs/bill-memo.md`](docs/bill-memo.md), [`docs/legislation.md`](docs/legislation.md) |
| **Technical Standard** | Eight vendor-neutral controls (CP-1 to CP-8), a reference pre-execution gate and a broker compliance checklist. | [`docs/standards.md`](docs/standards.md) |
| **3-Point Legislative Litmus Test** | Three benchmarks for evaluating any state AI bill: Identifiable Fiduciary, Pre-Execution Human Sign-Off, Direct Enforcement Teeth. | [`docs/index.md`](docs/index.md) |

Start here: [Bill Memo](docs/bill-memo.md) · [State Adoption Guide](docs/state-guide.md) · [One-Page Briefs](docs/briefs.md)

Supporting pages: [Why Inaction Is Not an Option](docs/why-act-now.md) · [Real Estate Is Physical](docs/physical-world.md) · [Operator Use Cases](docs/operator-use-cases.md) · [Consumer Use Cases](docs/consumer-use-cases.md) · [Definitions](docs/definitions.md) · [FAQ](docs/faq.md) · [Governance & Leadership](docs/governance.md) · [Prior Work & Timeline](docs/research.md) · [Version & Changelog](docs/changelog.md) · [Get Involved](docs/participate.md)

## How to contribute

* **No GitHub needed:** [join the Task Force](https://join.realestateaitaskforce.com/) for town halls and workgroups. We only contact participants about the work of the Task Force, never with marketing messages. The Task Force files your input as public issues.
* **Comment on the draft:** [open an RFC](https://github.com/dmk23/codex-praedium/issues/new?template=rfc_feedback.md) using the structured template.
* **Join an advisory track:** [submit a panel nomination](https://github.com/dmk23/codex-praedium/issues/new?template=panel_nomination.md).
* **Propose exact wording:** open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

All contributions follow the [Code of Discourse](docs/governance.md#code-of-discourse): consumer protection over protectionism, vendor neutrality, and keeping marketing topics separate.

## How to cite

> Real Estate AI Task Force, *Codex Praedium: The Fiduciary AI Accountability Act and Technical Standard*, v0.1 Public RFC Draft (2026), [RealEstateAITaskForce.com](https://realestateaitaskforce.com/).

GitHub also offers a "Cite this repository" button, generated from [`CITATION.cff`](CITATION.cff).

## Building the site locally

```bash
pip install -r requirements.txt
mkdocs serve          # preview at http://127.0.0.1:8000
mkdocs build --strict # the same check CI runs on every pull request
```

Pushes to `main` deploy to GitHub Pages at [RealEstateAITaskForce.com](https://realestateaitaskforce.com/). The custom domain is pinned by `docs/CNAME`, and the old `dmk23.github.io/codex-praedium/` address redirects to it. The build publishes `sitemap.xml`, `robots.txt`, `llms.txt` and `llms-full.txt`. To put the site back into review mode, set `extra.noindex: true` in `mkdocs.yml`.

The sign-up form and landing page are hosted at [Join.RealEstateAITaskForce.com](https://join.realestateaitaskforce.com/). After submitting, people are redirected to the site's `/thank-you/` page (`docs/thank-you.md`, not in the navigation and not indexed).

## One-page briefs

The PDFs in `docs/assets/downloads/` are generated from `briefs/build_briefs.py`, using headless Chrome:

```bash
python3 briefs/build_briefs.py   # writes Legislative-Executive-Brief.pdf, Practitioner-Brief.pdf, MLS-Brief.pdf and Consumer-Brief.pdf
```

## Disclaimer

Codex Praedium is model language for public discussion. It is not legal advice. Any bill or brokerage policy based on it should be reviewed by counsel licensed in the relevant state.
