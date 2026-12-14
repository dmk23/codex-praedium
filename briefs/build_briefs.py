#!/usr/bin/env python3
"""Build the one-page PDF briefs in docs/assets/downloads/.

Usage:
    python3 briefs/build_briefs.py [SITE_URL]

SITE_URL defaults to the production site, https://realestateaitaskforce.com.
Every reference to a page is a hyperlinked word, never a bare URL.
Requires Google Chrome (headless) for HTML-to-PDF printing.
"""
import html
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "assets" / "downloads"
SITE = (sys.argv[1] if len(sys.argv) > 1 else "https://realestateaitaskforce.com").rstrip("/")
SITE_LABEL = "RealEstateAITaskForce.com"
JOIN = "https://join.realestateaitaskforce.com/"
JOIN_LABEL = "Join.RealEstateAITaskForce.com"
ARA = "https://americanrea.org"
LOGO = (ROOT / "docs" / "assets" / "ara-logo.svg").as_uri()

# Download file names (capitalized for readability)
FILENAMES = {
    "legislative-executive-brief": "Legislative-Executive-Brief.pdf",
    "practitioner-brief": "Practitioner-Brief.pdf",
    "mls-brief": "MLS-Brief.pdf",
    "consumer-brief": "Consumer-Brief.pdf",
}


def L(path, text):
    """A hyperlinked word or phrase pointing to a page on the site."""
    path, _, anchor = path.partition("#")
    href = SITE + "/" + (path.strip("/") + "/" if path.strip("/") else "")
    if anchor:
        href += "#" + anchor
    return f'<a href="{href}">{text}</a>'


def J(text="Join the Task Force"):
    return f'<a href="{JOIN}">{text}</a>'

CSS = """
@page { size: letter; margin: 0.45in 0.5in; }
* { box-sizing: border-box; }
body { font-family: Inter, 'DejaVu Sans', sans-serif; color: #17221a; font-size: 9.6pt; line-height: 1.36; margin: 0; }
.band { background: #0a441e; color: #fff; padding: 12px 16px 10px; border-radius: 6px; display: flex; gap: 16px; align-items: center; }
.band img { height: 46px; width: auto; flex: none; }
.band .txt { flex: 1; border-left: 1.5px solid #82e072; padding-left: 14px; }
.kicker { font-size: 7.8pt; letter-spacing: .08em; text-transform: uppercase; color: #82e072; font-weight: 600; }
a { color: #146c32; text-decoration: underline; text-decoration-thickness: .6px; }
.band a { color: #fff; }
h1 { font-size: 16.5pt; line-height: 1.15; margin: 3px 0 4px; }
.sub { font-size: 9.4pt; opacity: .95; }
h2 { font-size: 10.6pt; color: #0a441e; margin: 10px 0 4px; border-bottom: 1.4px solid #82e072; padding-bottom: 2px; }
p { margin: 3px 0 5px; }
ul { margin: 2px 0 4px; padding-left: 15px; }
li { margin: 1.5px 0; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0 18px; }
table { width: 100%; border-collapse: collapse; margin: 3px 0 4px; font-size: 9pt; }
th, td { text-align: left; vertical-align: top; padding: 4px 6px; border-bottom: 1px solid #dfeadc; }
th { background: #e7f7e3; color: #0a441e; font-weight: 600; }
.lead { font-size: 10.2pt; margin-top: 8px; }
.callout { background: #eef9eb; border-left: 3px solid #0a441e; padding: 5px 9px; margin: 6px 0; font-size: 9pt; }
.foot { margin-top: 8px; font-size: 7.6pt; color: #4d5a50; border-top: 1px solid #cfe3ca; padding-top: 5px; }
.foot a { color: #146c32; }
b, strong { font-weight: 600; }
.num { color: #0a441e; font-weight: 700; }
"""


def page(kicker, title, sub, body):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>{CSS}</style></head><body>
<div class="band"><a href="{ARA}"><img src="{LOGO}" alt="American Real Estate Association"></a><div class="txt"><div class="kicker">{kicker}</div><h1>{title}</h1><div class="sub">{sub}</div></div></div>
{body}
<div class="foot">{L("", "Real Estate AI Task Force")}, an initiative of the <a href="{ARA}">American Real Estate Association</a> &middot; Codex Praedium v0.1 Public RFC Draft (December 2026) &middot;
Full text at <b>{L("", SITE_LABEL)}</b> &middot; Join at <b>{J(JOIN_LABEL)}</b> (Task Force updates only, never marketing) &middot; Released under CC0-1.0. Model language for discussion, not legal advice; every state must adapt it to its own law.</div>
</body></html>"""


BRIEFS = {
"legislative-executive-brief": page(
    "1-Page Legislative Executive Brief",
    "Licensee-in-the-Loop: Keep a Licensed Fiduciary Accountable When AI Does Real Estate Work",
    "A plain-language summary for legislators and legislative staff seeing this issue for the first time.",
    f"""
<p class="lead"><b>The issue.</b> AI agents can now search listings, contact buyers and sellers, negotiate terms and generate contracts with little or no human involvement. Some operators sell these services to the public while stating in their terms that they are "not a brokerage." When something goes wrong, the consumer has no fiduciary, no licensee to hold accountable, and often no practical remedy. And real estate is physical: contamination, defects and local history are found on site, not in the data an AI sees.</p>
<div class="cols"><div>
<h2>Why existing law isn't enough</h2>
<ul>
<li>License law binds <b>licensees</b>. It is far less effective against <b>unlicensed software operators</b>, many of them out of state.</li>
<li>Commissions lack a clear mandate, investigative tools and funding to pursue them.</li>
<li>Open-source AI lets anyone launch a new unlicensed service in days. Pivots by individual companies don't close the gap.</li>
</ul>
</div><div>
<h2>What the bill does not do</h2>
<ul>
<li>Ban or license AI software, or regulate AI developers.</li>
<li>Set or affect commissions, fees or business models.</li>
<li>Restrict consumers' own use of AI tools.</li>
<li>Restrict licensees' supervised use of AI.</li>
</ul>
</div></div>
<h2>The 3-Point Legislative Litmus Test</h2>
<table><tr><th style="width:27%">Benchmark</th><th>Requirement</th></tr>
<tr><td><span class="num">1</span> Identifiable Fiduciary</td><td>A named, state-licensed professional is disclosed to the consumer for any AI workflow that performs brokerage activity.</td></tr>
<tr><td><span class="num">2</span> Pre-Execution Sign-Off</td><td>A licensee approves any offer, counteroffer or binding term <i>before</i> it is sent.</td></tr>
<tr><td><span class="num">3</span> Direct Enforcement Teeth</td><td>The commission can investigate, fine and enjoin <i>unlicensed</i> operators, not only discipline licensees.</td></tr></table>
<div class="cols"><div>
<h2>Key provisions</h2>
<ul>
<li><b>Scope by activity:</b> what the software does for pay, not what the operator calls itself.</li>
<li><b>Tiered oversight:</b> disclosure for information; human access for advice; sign-off for binding documents.</li>
<li><b>Fiduciary duties preserved:</b> disclaimers can't waive them; client data is protected.</li>
<li><b>Broker supervision:</b> a written AI policy, audit records and real supervisory capacity.</li>
<li><b>Fair housing:</b> no AI steering, with outcomes monitored.</li>
</ul>
</div><div>
<h2>Enforcement that works</h2>
<ul>
<li>A dedicated <b>unlicensed-AI enforcement program</b> at the commission.</li>
<li><b>Subpoena authority</b> over ownership, licensing records and AI system logs of any operator marketing transaction services to residents.</li>
<li><b>Joint work with the attorney general</b> on out-of-state operators.</li>
<li>A dedicated <b>enforcement account</b> and an <b>annual public report</b>.</li>
</ul>
</div></div>
<div class="callout"><b>Every state is different.</b> Start with the <b>{L("bill-memo", "Bill Memo")}</b> and the <b>{L("state-guide", "State Adoption Guide")}</b>. The {L("legislation", "Model Act")} is a reference framework to adapt, not a bill to copy. On request, the Task Force can review an introduced bill against the Litmus Test.</div>
<p><b>Learn more:</b> {L("bill-memo", "Bill Memo")} &middot; {L("state-guide", "State Adoption Guide")} &middot; {L("why-act-now", "Why Inaction Is Not an Option")} &middot; {L("consumer-use-cases", "Consumer Use Cases")} &middot; {L("operator-use-cases", "Operator Use Cases")} &middot; <b>{J()}</b></p>
"""),

"practitioner-brief": page(
    "1-Page Brief for Agents & Brokers",
    "AI Can Help You. It Can't Replace Your License.",
    "What licensee-in-the-loop means for working real estate professionals and the brokers who supervise them.",
    f"""
<p class="lead"><b>The short version.</b> Use any AI tool you like. When AI does licensed work for a client, a named licensee stays accountable, and anything binding gets your sign-off before it is sent. That is good practice today, and it is what the standard asks of everyone, including operators who never got licensed.</p>
<div class="cols"><div>
<h2>Why this protects you</h2>
<ul>
<li><b>A level playing field:</b> unlicensed operators can't undercut you by skipping licensing, supervision and liability.</li>
<li><b>Clear rules:</b> you know exactly what supervision looks like.</li>
<li><b>Safe harbor:</b> follow the standard and you are presumed to have supervised reasonably.</li>
<li><b>Your value is recognized:</b> being at the property, knowing the neighborhood, judgment and fiduciary duty are what consumers can't get from a bot.</li>
</ul>
</div><div>
<h2>What stays the same</h2>
<ul>
<li>Your internal AI tools (drafting, research, marketing) when you review the output.</li>
<li>Your fees and business model. The standard says nothing about them.</li>
<li>Consumers' freedom to use any AI tool for their own deal.</li>
</ul>
</div></div>
<h2>A practical checklist</h2>
<table><tr><th style="width:50%">For agents</th><th>For brokers</th></tr>
<tr><td>Review AI output before it reaches a client or counterparty.</td><td>Adopt a written AI policy: approved tools, training, review.</td></tr>
<tr><td>Never let AI send an offer, counter or addendum you haven't approved.</td><td>Make sure vendor contracts protect client data.</td></tr>
<tr><td>Keep client financial data and wire details out of unvetted tools.</td><td>Keep tamper-evident records of AI-assisted approvals.</td></tr>
<tr><td>Tell clients which AI tools you use, and how. Never pass off AI-gathered condition facts as verified.</td><td>Make sure supervision capacity matches AI volume, and test for fair housing.</td></tr></table>
<h2>Get involved. No GitHub needed</h2>
<p>Join the <b>{L("participate#choose-your-track", "Frontline Practitioners &amp; End Users")}</b> track (agents, transaction coordinators, loan officers, escrow and title, appraisers, inspectors, property managers) or the <b>Brokerage Operations &amp; Supervision</b> track. {J("Join the Task Force")} and you'll be invited to town halls and workgroups where your input becomes part of the public record. We only contact you about the work of the Task Force, never for marketing.</p>
<p><b>Learn more:</b> {L("standards", "Technical Standard and broker checklist")} &middot; {L("faq", "FAQ")} &middot; {L("participate", "Get Involved")} &middot; <b>{J()}</b></p>
"""),

"mls-brief": page(
    "1-Page Brief for MLSs",
    "Protect Your Listing Data. Protect Consumers. It's the Same Fight.",
    "Why MLSs have a direct stake in stopping unlicensed AI brokerage, and what the Task Force offers.",
    f"""
<p class="lead"><b>The vulnerability.</b> Unlicensed AI agents run on listing data. Web scrapers can harvest MLS listing content, photos and status changes at scale, outside licensed feeds and display rules, and use it to power AI services that advise buyers and draft offers with no license and no data license.</p>
<div class="cols"><div>
<h2>What's at stake for MLSs</h2>
<ul>
<li><b>Intellectual property:</b> photos, remarks and compilations your participants invest in.</li>
<li><b>Data integrity:</b> stale or altered listings presented to consumers as fact.</li>
<li><b>Participant trust:</b> licensed participants competing with operators who use their content for free.</li>
</ul>
</div><div>
<h2>How the standard helps</h2>
<ul>
<li>The {L("legislation", "Model Act")} directs commission enforcement programs to <b>coordinate with MLSs and data licensors</b>.</li>
<li>Investigative and subpoena authority over operators that market transaction services to residents.</li>
<li>Evidence of unlicensed data use often points to unlicensed brokerage, and the reverse.</li>
</ul>
</div></div>
<h2>What the Task Force offers MLSs</h2>
<table><tr><th style="width:30%">Offer</th><th>What it means</th></tr>
<tr><td>Monitoring tools</td><td>Open tools, built with partners, to detect listing content reused outside licensed channels.</td></tr>
<tr><td>Shared evidence base</td><td>Anonymized operator patterns, and a channel for reporting suspected unlicensed use.</td></tr>
<tr><td>A seat at the table</td><td>MLS data teams in the Technical, Products &amp; AI Systems track, shaping controls and tools.</td></tr>
<tr><td>No strings</td><td>Open to every MLS, whatever its affiliations. Copyright and data-license enforcement remain yours.</td></tr></table>
<div class="callout"><b>Antitrust note:</b> Task Force work is public policy only. It never addresses MLS access decisions about specific competitors, fees or compensation.</div>
<p><b>Learn more:</b> {L("operator-use-cases", "Operator Use Cases")} &middot; {L("standards", "Technical Standard and monitoring-tools roadmap")} &middot; {L("participate#an-invitation-to-mlss", "An invitation to MLSs")} &middot; <b>{J()}</b></p>
"""),

"consumer-brief": page(
    "1-Page Brief for Consumers",
    "Before You Let AI Handle Your Home Purchase, Sale or Lease",
    "Six questions to ask any AI real estate service, and why the answers matter.",
    f"""
<p class="lead"><b>AI can make real estate faster and cheaper.</b> It also makes mistakes with confidence. For most people, buying or selling a home is the largest financial decision of their lives. When something goes wrong, you need a licensed person who owes you a duty, not a terms-of-service page.</p>
<h2>Ask these six questions</h2>
<table><tr><th style="width:40%">Ask</th><th>Why it matters</th></tr>
<tr><td><span class="num">1</span> Who is the licensed agent responsible for my transaction?</td><td>A named licensee owes you loyalty, confidentiality and care, and answers to a regulator.</td></tr>
<tr><td><span class="num">2</span> Can I reach a human whenever I want?</td><td>AI may not understand your situation, and you should never be stuck with a bot.</td></tr>
<tr><td><span class="num">3</span> Who approves my offer or contract before it's sent?</td><td>A missing credit or wrong date in an AI-drafted document can cost you thousands.</td></tr>
<tr><td><span class="num">4</span> How is my information used?</td><td>Your budget and negotiating position should stay confidential, and not be used to train others' models.</td></tr>
<tr><td><span class="num">5</span> Does this service also work for the other side, or earn money from my lender or title company?</td><td>Hidden conflicts can steer you toward choices that benefit someone else.</td></tr>
<tr><td><span class="num">6</span> What happens if something goes wrong?</td><td>Look out for terms that cap liability, force out-of-state arbitration, or say "we are not a brokerage."</td></tr></table>
<div class="cols"><div>
<h2>Warning signs</h2>
<ul>
<li>No licensed agent or brokerage named anywhere.</li>
<li>"We're just software" while it negotiates or writes offers for you.</li>
<li>Wire instructions arriving by chat, from no person you can call to confirm.</li>
<li>A caller who never says it's an AI.</li>
<li>No one from the service has ever seen the home.</li>
</ul>
</div><div>
<h2>What we are working for</h2>
<ul>
<li>A named licensee behind every AI service that does real estate work for pay.</li>
<li>Human sign-off before anything binding is sent.</li>
<li>Regulators equipped to stop operators who skip the rules.</li>
</ul>
</div></div>
<p><b>Learn more:</b> {L("consumer-use-cases", "Consumer Use Cases: real examples, explained")} &middot; <b>Share your experience:</b> {J()}</p>
"""),
}


def main():
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        sys.exit("Google Chrome or Chromium is required to print the briefs.")
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for name, doc in BRIEFS.items():
            src = pathlib.Path(tmp) / f"{name}.html"
            src.write_text(doc, encoding="utf-8")
            dest = OUT / FILENAMES[name]
            subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu",
                            "--no-pdf-header-footer", f"--print-to-pdf={dest}", src.as_uri()],
                           check=True, capture_output=True, timeout=120)
            print(f"wrote {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
