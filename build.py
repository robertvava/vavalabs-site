"""Builds the static site from content/ into the repository root.

Run `python3 build.py` after editing content/ or templates/, then commit the
generated HTML. Legal documents in content/ are copied from the texpa repo's
legal/ directory.
"""
import html
import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).parent
TEMPLATE = (ROOT / "templates" / "page.html").read_text(encoding="utf-8")
EFFECTIVE_DATE = "8 December 2026"
LINKS = {"EULA.md": "/texpa/eula/", "TERMS.md": "/texpa/terms/", "PRIVACY.md": "/texpa/privacy/"}


def render(path, title, description, body, main_class=""):
    out = ROOT / path / "index.html" if path else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEMPLATE.format(title=html.escape(title), description=html.escape(description),
                                   body=body, main_class=main_class), encoding="utf-8")


def legal(source, path, title, description):
    text = (ROOT / "content" / source).read_text(encoding="utf-8")
    text = re.sub(r"\n> \*\*Draft for review\.\*\*.*?\n\n", "\n", text, count=1, flags=re.S)
    heading, rest = text.split("\n", 1)
    if source != "DELETE_DATA.md" and "Effective date:" not in rest:
        rest = f"\n*Effective date: {EFFECTIVE_DATE}*\n" + rest
    for name, url in LINKS.items():
        rest = rest.replace(f"]({name})", f"]({url})")
    body = markdown.markdown(heading + "\n" + rest, extensions=["tables"])
    render(path, title, description, body, "legal")


HOME = """
<h1>Small, dependable software.</h1>
<p class="lead">VavaLabs makes focused productivity tools that keep your data on your device.</p>
<a class="card" href="/texpa/">
  <h2>Texpa</h2>
  <p>Fast, private text expansion for Windows. Type a short trigger and Texpa writes the rest.</p>
</a>
<p><a class="store-badge" href="https://apps.microsoft.com/detail/9NNQDMSF7ZDL?mode=direct">
  <img src="/assets/microsoft-store-badge.svg" alt="Get it from Microsoft" width="161" height="44"></a></p>
<p>Questions or feedback: <a href="mailto:support@vavalabs.co.uk">support@vavalabs.co.uk</a></p>
"""

TEXPA = """
<h1>Texpa</h1>
<p class="lead">Fast, private text expansion for Windows. Type a short trigger like <code>/sig</code> and Texpa
expands it into your signature, an address, a reply template or anything else you write often.</p>
<p><a class="store-badge" href="https://apps.microsoft.com/detail/9NNQDMSF7ZDL?mode=direct">
  <img src="/assets/microsoft-store-badge.svg" alt="Get it from Microsoft" width="161" height="44"></a></p>

<h2>Free</h2>
<ul>
  <li>Up to 15 plain-text shortcuts, including multi-line text and emoji (unlimited during the beta)</li>
  <li>Fill-in arguments and conditions</li>
  <li>Groups to organise your shortcuts</li>
  <li>Works in almost every Windows app, and pauses itself in password fields</li>
</ul>

<h2>Texpa Pro</h2>
<p>£4.99/month, £35/year, or £59 once for lifetime access. Free during the beta.</p>
<ul>
  <li>Unlimited shortcuts</li>
  <li>Formatted text expansion</li>
  <li>Script expansion: insert the output of a script</li>
  <li>File expansion: insert the contents of a file</li>
  <li>AI commands (Labs): use your own OpenAI key to draft text in place</li>
</ul>

<h2>Private by design</h2>
<p>Your shortcuts stay on your computer. Texpa has no accounts, analytics, advertising or tracking.
Read the <a href="/texpa/privacy/">privacy policy</a> for details.</p>

<h2>Support</h2>
<ul>
  <li>Email <a href="mailto:support@vavalabs.co.uk">support@vavalabs.co.uk</a></li>
  <li><a href="/texpa/delete-data/">Deleting your Texpa data</a></li>
  <li><a href="/texpa/terms/">Terms of use</a> and <a href="/texpa/eula/">licence agreement</a></li>
</ul>
"""

render("", "VavaLabs", "VavaLabs makes focused productivity tools, including Texpa for Windows.", HOME)
render("texpa", "Texpa: text expansion for Windows",
       "Texpa is a fast, private text expander for Windows by VavaLabs.", TEXPA)
legal("PRIVACY.md", "texpa/privacy", "Texpa Privacy Policy", "How Texpa for Windows handles personal data.")
legal("TERMS.md", "texpa/terms", "Texpa Terms of Use", "Terms of use and subscription terms for Texpa.")
legal("EULA.md", "texpa/eula", "Texpa End-User Licence Agreement", "Licence agreement for Texpa for Windows.")
legal("DELETE_DATA.md", "texpa/delete-data", "Deleting your Texpa data",
      "How to remove everything Texpa stores on your computer.")
(ROOT / "404.html").write_text(TEMPLATE.format(
    title="Page not found", description="Page not found", main_class="",
    body='<h1>Page not found</h1><p><a href="/">Go to the VavaLabs home page</a></p>'), encoding="utf-8")
