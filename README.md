# Codex Praedium

**The open standard for licensee-in-the-loop AI in real estate.**
Published by the Real Estate AI Task Force, an initiative of the [American Real Estate Association](https://americanrea.org).

**Review preview: [dmk23.github.io/codex-praedium](https://dmk23.github.io/codex-praedium/)** (not indexed; the production domain launches after team review) · Status: **v0.1 Public RFC Draft**, open for comment through January 31, 2027 · License: [CC0-1.0](LICENSE)

---

## What it is

Codex Praedium (Latin for "Code of Real Property") sets one rule for AI in real estate: **software may assist in a transaction, but it may not replace a state-licensed human fiduciary.** The framework was first set out in the Chair's April 17, 2025 white paper ([PDF](https://joinrefb.com/api/v1/file/2a92f2be-f789-4eff-af39-b2fa1d30cd49.pdf)). See the [timeline](docs/research.md#timeline). The standard has three parts:

| Component | What it does | Source |
| :--- | :--- | :--- |
| **Model Act** | The Fiduciary AI Accountability Act: ten sections of model state legislation covering licensing, tiered licensee-in-the-loop oversight, fiduciary duties, broker supervision, fair housing and enforcement. | [`docs/legislation.md`](docs/legislation.md) |
| **Technical Standard** | Eight vendor-neutral controls (CP-1 to CP-8), a reference pre-execution gate and a broker compliance checklist. | [`docs/standards.md`](docs/standards.md) |
| **3-Point Legislative Litmus Test** | Three benchmarks for evaluating any state AI bill: Identifiable Fiduciary, Pre-Execution Human Sign-Off, Direct Enforcement Teeth. | [`docs/index.md`](docs/index.md) |

Supporting pages: [Definitions](docs/definitions.md) · [FAQ](docs/faq.md) · [Governance & Leadership](docs/governance.md) · [Problem Use Cases](docs/use-cases.md) · [Prior Work & Timeline](docs/research.md) · [Version & Changelog](docs/changelog.md) · [Get Involved](docs/participate.md)

## How to contribute

* **Comment on the draft:** [open an RFC](https://github.com/dmk23/codex-praedium/issues/new?template=rfc_feedback.md) using the structured template.
* **Join an advisory track:** [submit a panel nomination](https://github.com/dmk23/codex-praedium/issues/new?template=panel_nomination.md).
* **Propose exact wording:** open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

All contributions follow the [Code of Discourse](docs/governance.md#code-of-discourse): consumer protection over protectionism, vendor neutrality, and keeping marketing topics separate.

## How to cite

> Real Estate AI Task Force, *Codex Praedium: The Fiduciary AI Accountability Act and Technical Standard*, v0.1 Public RFC Draft (2026), https://github.com/dmk23/codex-praedium.

GitHub also offers a "Cite this repository" button, generated from [`CITATION.cff`](CITATION.cff).

## Building the site locally

```bash
pip install -r requirements.txt
mkdocs serve          # preview at http://127.0.0.1:8000
mkdocs build --strict # the same check CI runs on every pull request
```

Pushes to `main` deploy to GitHub Pages at https://dmk23.github.io/codex-praedium/ in **review mode**: every page carries a `noindex, nofollow` tag and `robots.txt` disallows crawling.

**Moving to the production domain** (only after the team signs off):

1. Set `site_url: https://realestateaitaskforce.com/` and `extra.noindex: false` in `mkdocs.yml`.
2. Add `docs/CNAME` containing `realestateaitaskforce.com`.
3. Replace `docs/robots.txt` with an `Allow: /` file that points to the production sitemap.
4. Update the preview URLs in `.github/ISSUE_TEMPLATE/` and `CITATION.cff`.

## Disclaimer

Codex Praedium is model language for public discussion. It is not legal advice. Any bill or brokerage policy based on it should be reviewed by counsel licensed in the relevant state.
