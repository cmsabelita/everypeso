"""Build /learn/ and /tools/ pages, redirects from the old article URLs, the sitemap and llms.txt.

Run from the site root:  python3 _build/build.py
Share images are rendered separately with _build/og.py.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from articles import ARTICLES, SOURCES, TOOLS, TOPICS  # noqa: E402
from rates import CHECKED_LABEL, RATE_GROUPS, TAX  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://everypeso.everyapp.site"
PUBLISHED = "2026-12-05"
REVIEWED = "2026-12-05"
REVIEWED_LABEL = "December 5, 2026"
APP_URL = "https://apps.apple.com/app/id6755925451"
APPLE = (
    "M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 "
    "1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 "
    "3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-"
    "1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-"
    "2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"
)
TOPIC = {t[0]: t for t in TOPICS}
BY_SLUG = {a["slug"]: a for a in ARTICLES}
TOOL = {t["slug"]: t for t in TOOLS}
ORG = {"@type": "Organization", "name": "EveryPeso", "url": BASE + "/"}
PUBLISHER = {**ORG, "logo": {"@type": "ImageObject", "url": BASE + "/assets/img/icon-192.png"}}

e = html.escape


def ld(obj):
    return '    <script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + "\n    </script>\n"


def crumbs(items):
    """items: [(name, path)], path relative to the site root, '' for home."""
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{BASE}/{p}"} for i, (n, p) in enumerate(items)
        ],
    }


def page(path, title, desc, body, *, og_image, og_type="website", current=None, schemas=(), extra_head=""):
    url = f"{BASE}/{path}"
    nav = [("/#features", "Features", True), ("/guide.html", "Guide", True), ("/learn/", "Learn", False), ("/tools/", "Calculators", True), ("/faq.html", "FAQ", False)]
    links = "\n".join(
        f'          <a href="{h}"' + (' class="hide-sm"' if hide else "") + (' aria-current="page"' if h == current else "") + f">{t}</a>"
        for h, t, hide in nav
    )
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}" />
    <link rel="canonical" href="{url}" />
    <meta name="apple-itunes-app" content="app-id=6755925451" />
    <meta name="theme-color" content="#121212" />
    <meta property="og:type" content="{og_type}" />
    <meta property="og:site_name" content="EveryPeso" />
    <meta property="og:locale" content="en_PH" />
    <meta property="og:title" content="{e(title)}" />
    <meta property="og:description" content="{e(desc)}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{BASE}{og_image}" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="manifest" href="/site.webmanifest" />
    <link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png" />
    <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png" />
    <link rel="stylesheet" href="/assets/css/site.css" />
{extra_head}{"".join(ld(s) for s in schemas)}  </head>
  <body>
    <header class="site-header">
      <div class="wrap">
        <a class="brand" href="/">
          <img src="/assets/img/icon-64.png" alt="" width="32" height="32" />
          EveryPeso
        </a>
        <nav class="site-nav" aria-label="Main">
{links}
          <a class="btn-store small" href="{APP_URL}" aria-label="Download EveryPeso on the App Store">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="{APPLE}" /></svg>
            <strong>Get the app</strong>
          </a>
        </nav>
      </div>
    </header>

    <main class="page">
      <div class="wrap">
{body}
      </div>
    </main>

    <footer class="site-footer">
      <div class="wrap">
        <span>© 2026 EveryPeso</span>
        <nav aria-label="Footer">
          <a href="/guide.html">User Guide</a>
          <a href="/learn/">Money Tips</a>
          <a href="/tools/">Calculators</a>
          <a href="/faq.html">FAQ</a>
          <a href="/contact.html">Contact</a>
          <a href="/privacy-policy.html">Privacy Policy</a>
          <a href="/terms.html">Terms of Use</a>
        </nav>
      </div>
    </footer>
  </body>
</html>
"""


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(text)


def words(fragment):
    return len(re.sub(r"<[^>]+>", " ", fragment).split())


def store_button():
    return (
        f'<a class="btn-store" href="{APP_URL}" aria-label="Download EveryPeso on the App Store">'
        f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{APPLE}" /></svg>'
        "<span><small>Download on the</small><strong>App Store</strong></span></a>"
    )


def card(href, heading, text, label=None):
    pill = f'<span class="pill-label">{e(label)}</span>' if label else ""
    return f'<a class="card card-link" href="{href}">{pill}<h3>{e(heading)}</h3><p>{e(text)}</p></a>'


def short(a):
    return a["h1"][0].upper() + a["h1"][1:]


# ---------------- Articles ----------------
for a in ARTICLES:
    topic = TOPIC[a["topic"]]
    path = f"learn/{a['slug']}/"
    minutes = max(2, round((words(a["body"]) + sum(len((q + x).split()) for q, x in a["faq"])) / 200))
    faq_html = "\n".join(f"<details><summary>{e(q)}</summary><div><p>{e(x)}</p></div></details>" for q, x in a["faq"])
    sources_html = "\n".join(f'<li><a href="{SOURCES[s][1]}" rel="noopener">{e(SOURCES[s][0])}</a></li>' for s in a["sources"])
    related = [r for r in ARTICLES if r["topic"] == a["topic"] and r["slug"] != a["slug"]][:3]
    related_cards = [card(f"/learn/{r['slug']}/", short(r), r["summary"]) for r in related]
    related_cards += [card(f"/tools/{t}/", TOOL[t]["h1"][0].upper() + TOOL[t]["h1"][1:], TOOL[t]["summary"], "Calculator") for t in a["tools"]]
    body = f"""        <nav class="crumbs" aria-label="Breadcrumb"><a href="/learn/">Money tips</a> › <a href="/learn/#{topic[0]}">{e(topic[1])}</a></nav>
        <h1>{e(short(a))}</h1>
        <p class="lead">{e(a['summary'])}</p>
        <p class="byline">By the EveryPeso team · Reviewed {REVIEWED_LABEL} · {minutes} min read</p>
        <article class="prose">
{a['body'].strip()}
        </article>

        <h2>Common questions</h2>
{faq_html}

        <h2>Sources</h2>
        <ul class="sources">
{sources_html}
        </ul>
        <p class="updated">This article is general information, not financial advice. Rules, rates and limits change, so check the official sources above before you decide. Your situation may call for a different plan.</p>

        <div class="about-box">
          <strong>About EveryPeso</strong>
          <p>EveryPeso is a personal finance app for Filipinos. It tracks expenses, budgets, savings goals, bills, investments and net worth. The team that builds the app writes these guides.</p>
        </div>

        <h2>Keep reading</h2>
        <div class="article-list two">
{chr(10).join('          ' + c for c in related_cards)}
        </div>

        <div class="cta" style="margin-top: 48px">
          <h2>Track it in EveryPeso</h2>
          <p>{e(a['cta'])}</p>
          {store_button()}
        </div>"""
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": a["title"],
            "description": a["desc"],
            "image": f"{BASE}/assets/img/og/{a['slug']}.jpg",
            "datePublished": PUBLISHED,
            "dateModified": REVIEWED,
            "inLanguage": "en-PH",
            "articleSection": topic[1],
            "author": ORG,
            "publisher": PUBLISHER,
            "mainEntityOfPage": f"{BASE}/{path}",
            "citation": [SOURCES[s][1] for s in a["sources"]],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in a["faq"]
            ],
        },
        crumbs([("EveryPeso", ""), ("Money Tips", "learn/"), (short(a), path)]),
    ]
    write(path + "index.html", page(path, a["title"], a["desc"], body, og_image=f"/assets/img/og/{a['slug']}.jpg",
                                    og_type="article", schemas=schemas))

# ---------------- Learn hub ----------------
sections = []
for key, name, blurb in TOPICS:
    items = [a for a in ARTICLES if a["topic"] == key]
    cards = "\n".join("            " + card(f"/learn/{a['slug']}/", short(a), a["summary"]) for a in items)
    sections.append(f"""        <section class="topic" id="{key}">
          <h2>{e(name)}</h2>
          <p class="section-lead">{e(blurb)}</p>
          <div class="article-list two">
{cards}
          </div>
        </section>""")
tool_cards = "\n".join("            " + card(f"/tools/{t['slug']}/", t["h1"][0].upper() + t["h1"][1:], t["summary"], "Calculator") for t in TOOLS)
chips = " ".join(f'<a href="#{k}">{e(n)}</a>' for k, n, _ in TOPICS) + ' <a href="#calculators">Calculators</a>'
learn_body = f"""        <h1>Money tips for Filipinos</h1>
        <p class="lead">Practical guides to budgeting, saving, getting out of debt and growing your net worth, in pesos.</p>
        <nav class="chips" aria-label="Topics">{chips}</nav>
{chr(10).join(sections)}
        <section class="topic" id="calculators">
          <h2>Free calculators</h2>
          <p class="section-lead">Run the numbers for your own situation.</p>
          <div class="article-list two">
{tool_cards}
          </div>
        </section>
        <p style="margin-top: 32px">Looking for help with the app itself? Read the <a href="/guide.html">user guide</a>.</p>"""
learn_schemas = [
    {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "Money tips for Filipinos",
        "url": f"{BASE}/learn/",
        "inLanguage": "en-PH",
        "publisher": PUBLISHER,
        "mainEntity": {
            "@type": "ItemList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": f"{BASE}/learn/{a['slug']}/", "name": a["title"]}
                for i, a in enumerate(ARTICLES)
            ],
        },
    },
    crumbs([("EveryPeso", ""), ("Money Tips", "learn/")]),
]
write("learn/index.html", page(
    "learn/", "Money Tips for Filipinos: Budget, Ipon and Utang - EveryPeso",
    "Practical money guides for Filipinos: budgeting your sweldo, building your ipon and emergency fund, paying off utang, MP2, UITFs and stocks.",
    learn_body, og_image="/assets/img/og/learn.jpg", current="/learn/", schemas=learn_schemas))

# ---------------- Calculators ----------------
CALC_JS = r"""
<script>
(function () {
  var fmt = new Intl.NumberFormat("en-PH", { style: "currency", currency: "PHP", maximumFractionDigits: 0 });
  function num(id) { var v = parseFloat(String(document.getElementById(id).value).replace(/,/g, "")); return isFinite(v) && v > 0 ? v : 0; }
  var results = {};
  function out(id, text) { results[id] = text; document.getElementById(id).textContent = text; }
  var form = document.querySelector("form.calc");
  function run() { results = {}; window.CALC(num, out, fmt); }
  form.addEventListener("input", run);
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    run();
    // WebMCP: an AI agent that called this form as a tool gets the computed results back.
    if (ev.agentInvoked) ev.respondWith(Promise.resolve(results));
  });
  run();
})();
</script>"""

CALCS = {
    "emergency-fund-calculator": ("""
        <form class="calc" toolname="emergency_fund_calculator" tooldescription="Compute an emergency fund target in Philippine pesos from monthly essential expenses and months to cover, and how long it takes to reach it at a monthly saving amount." toolautosubmit>
          <label>Essential expenses per month (₱)<input id="essentials" name="essentials" inputmode="decimal" value="25000" /></label>
          <label>Months to cover
            <select id="months" name="months"><option value="3">3 months</option><option value="4">4 months</option><option value="6" selected>6 months</option><option value="9">9 months</option><option value="12">12 months</option></select>
          </label>
          <label>Already saved (₱)<input id="saved" name="saved" inputmode="decimal" value="20000" /></label>
          <label>You can save per month (₱)<input id="monthly" name="monthly" inputmode="decimal" value="5000" /></label>
        </form>
        <div class="calc-results" aria-live="polite">
          <div><span>Target</span><strong id="target"></strong></div>
          <div><span>Still to save</span><strong id="gap"></strong></div>
          <div><span>Time to reach it</span><strong id="time"></strong></div>
        </div>""", r"""
<script>
window.CALC = function (num, out, fmt) {
  var target = num("essentials") * parseInt(document.getElementById("months").value, 10);
  var gap = Math.max(0, target - num("saved"));
  var monthly = num("monthly");
  out("target", fmt.format(target));
  out("gap", fmt.format(gap));
  if (gap === 0) { out("time", "You're there"); return; }
  if (!monthly) { out("time", "Add a monthly amount"); return; }
  var m = Math.ceil(gap / monthly);
  out("time", m < 12 ? m + (m === 1 ? " month" : " months") : Math.floor(m / 12) + " yr " + (m % 12) + " mo");
};
</script>"""),
    "net-worth-calculator": ("""
        <form class="calc" toolname="net_worth_calculator" tooldescription="Compute net worth in Philippine pesos: total assets (cash, bank, investments, property, vehicles) minus total liabilities (credit cards, loans, other debts)." toolautosubmit>
          <fieldset><legend>What you own</legend>
            <label>Cash and e-wallets (₱)<input id="cash" name="cash" inputmode="decimal" value="10000" /></label>
            <label>Bank savings and time deposits (₱)<input id="bank" name="bank" inputmode="decimal" value="150000" /></label>
            <label>Investments: stocks, UITFs, MP2 (₱)<input id="invest" name="invest" inputmode="decimal" value="50000" /></label>
            <label>Property, at resale value (₱)<input id="property" name="property" inputmode="decimal" value="0" /></label>
            <label>Vehicles, at resale value (₱)<input id="vehicle" name="vehicle" inputmode="decimal" value="0" /></label>
            <label>Other assets (₱)<input id="otherA" name="otherAssets" inputmode="decimal" value="0" /></label>
          </fieldset>
          <fieldset><legend>What you owe</legend>
            <label>Credit card balances (₱)<input id="cards" name="cards" inputmode="decimal" value="15000" /></label>
            <label>Home and car loan balances (₱)<input id="secured" name="secured" inputmode="decimal" value="0" /></label>
            <label>Personal and salary loans (₱)<input id="personal" name="personal" inputmode="decimal" value="0" /></label>
            <label>Other debts (₱)<input id="otherL" name="otherDebts" inputmode="decimal" value="0" /></label>
          </fieldset>
        </form>
        <div class="calc-results" aria-live="polite">
          <div><span>Assets</span><strong id="assets"></strong></div>
          <div><span>Liabilities</span><strong id="liabilities"></strong></div>
          <div><span>Net worth</span><strong id="networth"></strong></div>
        </div>""", r"""
<script>
window.CALC = function (num, out, fmt) {
  var a = num("cash") + num("bank") + num("invest") + num("property") + num("vehicle") + num("otherA");
  var l = num("cards") + num("secured") + num("personal") + num("otherL");
  out("assets", fmt.format(a));
  out("liabilities", fmt.format(l));
  out("networth", fmt.format(a - l));
};
</script>"""),
    "budget-calculator": ("""
        <form class="calc" toolname="budget_calculator" tooldescription="Split a monthly take-home pay in Philippine pesos into needs, wants and savings by percentage (default 50/30/20), per month and per semi-monthly payday." toolautosubmit>
          <label>Monthly take-home pay (₱)<input id="pay" name="pay" inputmode="decimal" value="30000" /></label>
          <label>Needs (%)<input id="needs" name="needs" inputmode="decimal" value="50" /></label>
          <label>Wants (%)<input id="wants" name="wants" inputmode="decimal" value="30" /></label>
          <label>Savings and debt (%)<input id="savings" name="savings" inputmode="decimal" value="20" /></label>
        </form>
        <p class="calc-note" id="check" aria-live="polite"></p>
        <div class="table-wrap"><table>
          <thead><tr><th></th><th>Per month</th><th>Per payday (15th and 30th)</th></tr></thead>
          <tbody>
            <tr><td>Needs</td><td id="needsMonthly"></td><td id="needsPerPayday"></td></tr>
            <tr><td>Wants</td><td id="wantsMonthly"></td><td id="wantsPerPayday"></td></tr>
            <tr><td>Savings and debt</td><td id="savingsMonthly"></td><td id="savingsPerPayday"></td></tr>
          </tbody>
        </table></div>""", r"""
<script>
window.CALC = function (num, out, fmt) {
  var pay = num("pay"), n = num("needs"), w = num("wants"), s = num("savings");
  var total = n + w + s;
  out("check", total === 100 ? "" : "Your percentages add up to " + total + "%. Adjust them to total 100%.");
  [["needs", n], ["wants", w], ["savings", s]].forEach(function (p) {
    var m = pay * p[1] / 100;
    out(p[0] + "Monthly", fmt.format(m));
    out(p[0] + "PerPayday", fmt.format(m / 2));
  });
};
</script>"""),
}


def pct(rate):
    return f"{rate:.4f}".rstrip("0").rstrip(".") + "%"


def rate_row(r):
    rates = [b[1] for b in r["bands"]]
    keep = 1 if r.get("tax_free") else 1 - TAX
    before, after = (
        pct(min(rates) * k) if len(rates) == 1 else f"{pct(min(rates) * k)} to {pct(max(rates) * k)}" for k in (1, keep)
    )
    term = f" · {r['term']}" if "term" in r else ""
    return f"""            <details name="rates">
              <summary><span>{e(r["name"])}<small>{before} a year{e(term)}</small></span><strong id="{r["id"]}"></strong></summary>
              <div><p>{e(r["note"])} After tax: {after}. <a href="{e(r["url"])}" rel="noopener">Source: {e(r.get("source", "official page"))}</a></p></div>
            </details>"""


rate_tabs = "\n".join(
    f'            <button type="button" role="tab" id="tab-{key}" aria-controls="{key}">{e(tab)}</button>'
    for key, tab, *_ in RATE_GROUPS
)
rate_panels = "\n".join(f"""          <section role="tabpanel" id="{key}" aria-labelledby="tab-{key}">
            <h2>{e(name)}<small>1 year, after tax</small></h2>
{chr(10).join(rate_row(r) for r in rows)}
            <p class="updated">{e(blurb)}</p>
          </section>""" for key, _, name, blurb, rows in RATE_GROUPS)
rate_data = [
    {"id": r["id"], "bands": r["bands"], "marginal": r.get("marginal", False), "max": r.get("max"),
     "keep": 1 if r.get("tax_free") else 1 - TAX}
    for *_, rows in RATE_GROUPS for r in rows
]
CALCS["savings-rates"] = (f"""
        <form class="calc rates-amount" toolname="savings_rates" tooldescription="Estimate one year of after-tax earnings in Philippine pesos for an amount saved in Philippine digital banks, traditional banks, time deposits, Treasury securities and Pag-IBIG MP2." toolautosubmit>
          <label>Amount to save (₱)<input id="amount" name="amount" inputmode="decimal" value="100000" /></label>
        </form>
        <div class="rates">
          <div class="rates-tabs" role="tablist" aria-label="Type of savings" hidden>
{rate_tabs}
          </div>
{rate_panels}
        </div>
        <p class="calc-note" id="check" aria-live="polite"></p>
        <p class="updated">Tap a row for conditions and the source. Rates checked {CHECKED_LABEL}. They change often, so confirm with the bank before you move money.</p>

        <h2>How to compare them</h2>
        <ul>
          <li><strong>Look at the rate after tax.</strong> Interest from deposits, Treasury bills and bonds has a 20% final tax. MP2 dividends are tax-free.</li>
          <li><strong>Check when you can withdraw.</strong> A higher rate usually means locking your money. Keep your <a href="/learn/emergency-fund/">emergency fund</a> where you can take it out anytime.</li>
          <li><strong>Stay within PDIC insurance.</strong> Bank deposits are insured up to ₱1 million per depositor, per bank. Check the current limit at <a href="https://www.pdic.gov.ph/deposit-insurance" rel="noopener">pdic.gov.ph</a>.</li>
          <li><strong>Read the conditions on big numbers.</strong> "Up to" rates often need monthly spending or apply only to part of your balance.</li>
        </ul>
        <p>One-year earnings are simple interest at today's rate, assuming the full amount stays in all year and shorter terms are renewed at the same rate. Banks are listed for comparison, not as a recommendation. We leave out rates we couldn't confirm.</p>""", r"""
<script>
window.CALC = function (num, out, fmt) {
  var amount = num("amount");
  out("check", amount > 1000000 ? "This is above the ₱1 million PDIC insurance limit per depositor, per bank." : "");
  """ + "var rows = " + json.dumps(rate_data) + r""";
  rows.forEach(function (r) {
    if (amount < r.bands[0][0]) { out(r.id, "Needs " + fmt.format(r.bands[0][0])); return; }
    if (r.max && amount > r.max) { out(r.id, "Above " + fmt.format(r.max) + " limit"); return; }
    var interest = 0;
    r.bands.forEach(function (b, i) {
      if (amount < b[0]) return;
      if (!r.marginal) { interest = amount * b[1] / 100; return; }
      var next = r.bands[i + 1];
      interest += (Math.min(amount, next ? next[0] : amount) - b[0]) * b[1] / 100;
    });
    out(r.id, fmt.format(interest * r.keep));
  });
};
(function () {
  var list = document.querySelector(".rates-tabs");
  var tabs = Array.from(list.querySelectorAll("[role=tab]"));
  function show(tab) {
    tabs.forEach(function (t) {
      t.setAttribute("aria-selected", t === tab);
      t.tabIndex = t === tab ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = t !== tab;
    });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { show(t); });
    t.addEventListener("keydown", function (ev) {
      var step = { ArrowRight: 1, ArrowLeft: -1 }[ev.key];
      if (!step) return;
      var next = tabs[(i + step + tabs.length) % tabs.length];
      show(next);
      next.focus();
    });
  });
  list.hidden = false;
  show(tabs[0]);
})();
</script>""")

for t in TOOLS:
    path = f"tools/{t['slug']}/"
    form, js = CALCS[t["slug"]]
    learn_cards = "\n".join("          " + card(f"/learn/{s}/", short(BY_SLUG[s]), BY_SLUG[s]["summary"]) for s in t["learn"])
    body = f"""        <nav class="crumbs" aria-label="Breadcrumb"><a href="/tools/">Calculators</a></nav>
        <h1>{e(t['h1'][0].upper() + t['h1'][1:])}</h1>
        <p class="lead">{e(t['summary'])}</p>
{form}
        <p class="updated">Results are estimates for planning, not financial advice. Nothing you type leaves your browser.</p>

        <h2>Learn more</h2>
        <div class="article-list two">
{learn_cards}
        </div>

        <div class="cta" style="margin-top: 48px">
          <h2>Track the real numbers in EveryPeso</h2>
          <p>Add your accounts, budgets and goals once, and EveryPeso keeps these numbers up to date for you.</p>
          {store_button()}
        </div>
{js}
{CALC_JS}"""
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "WebApplication",
            "name": t["title"],
            "description": t["desc"],
            "url": f"{BASE}/{path}",
            "applicationCategory": "FinanceApplication",
            "operatingSystem": "Any",
            "browserRequirements": "Requires JavaScript",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
            "publisher": PUBLISHER,
        },
        crumbs([("EveryPeso", ""), ("Calculators", "tools/"), (t["h1"][0].upper() + t["h1"][1:], path)]),
    ]
    write(path + "index.html", page(path, t["title"] + " - EveryPeso", t["desc"], body,
                                    og_image=f"/assets/img/og/{t['slug']}.jpg", schemas=schemas))

tools_body = f"""        <h1>Free money calculators</h1>
        <p class="lead">Calculators for budgeting, saving and net worth, in pesos. Nothing you type leaves your browser.</p>
        <h2>Budget, emergency fund and net worth</h2>
        <div class="article-list two">
{tool_cards}
        </div>
        <p style="margin-top: 32px">Want the why behind the numbers? Read our <a href="/learn/">money tips</a>.</p>"""
write("tools/index.html", page(
    "tools/", "Free Money Calculators in Pesos - EveryPeso",
    "Free peso calculators for Filipinos: 50/30/20 budget, emergency fund and net worth. Quick, private and no sign-up.",
    tools_body, og_image="/assets/img/og/tools.jpg", current="/tools/",
    schemas=[crumbs([("EveryPeso", ""), ("Calculators", "tools/")])]))

# ---------------- Redirects from old URLs ----------------
REDIRECTS = {a["old"]: f"/learn/{a['slug']}/" for a in ARTICLES if a.get("old")}
REDIRECTS["learn.html"] = "/learn/"
for old, new in REDIRECTS.items():
    write(old, f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Moved - EveryPeso</title>
    <link rel="canonical" href="{BASE}{new}" />
    <meta name="robots" content="noindex" />
    <meta http-equiv="refresh" content="0; url={new}" />
  </head>
  <body>
    <p>This page has moved to <a href="{new}">{BASE}{new}</a>.</p>
  </body>
</html>
""")

# ---------------- Sitemap ----------------
sm_path = os.path.join(ROOT, "sitemap.xml")
sm = open(sm_path).read()
sm = re.sub(r"\s*<url>\s*<loc>[^<]*/(learn\.html|budget-kinsenas-katapusan\.html|emergency-fund-philippines\.html|how-to-compute-net-worth\.html|learn/[^<]*|tools/[^<]*)</loc>[\s\S]*?</url>", "", sm)
new_urls = [("learn/", REVIEWED), ("tools/", REVIEWED)]
new_urls += [(f"learn/{a['slug']}/", a.get("updated", REVIEWED)) for a in ARTICLES]
new_urls += [(f"tools/{t['slug']}/", t.get("updated", REVIEWED)) for t in TOOLS]
entries = "".join(f"  <url>\n    <loc>{BASE}/{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n" for u, d in new_urls)
sm = sm.replace("</urlset>", entries + "</urlset>")
open(sm_path, "w").write(sm)

# ---------------- llms.txt ----------------
llms = [
    "# EveryPeso",
    "",
    "> EveryPeso is a personal finance app for iPhone and iPad, made for the Philippines. It tracks expenses, budgets, "
    "savings goals, bills, investments (PSE stocks, UITFs) and net worth, in pesos and other currencies. Free to use, "
    "with an optional Pro subscription.",
    "",
    f"- App Store: {APP_URL}",
    "",
    "## App",
    "",
    f"- [Home]({BASE}/): features, screenshots and pricing",
    f"- [User guide]({BASE}/guide.html): how to set up and use the app",
    f"- [FAQ]({BASE}/faq.html): common questions about features, Pro, sync and data",
    f"- [Contact]({BASE}/contact.html): support email and how to report a problem",
    "",
]
for key, name, _ in TOPICS:
    llms += [f"## Money tips: {name}", ""]
    llms += [f"- [{a['title']}]({BASE}/learn/{a['slug']}/): {a['summary']}" for a in ARTICLES if a["topic"] == key]
    llms.append("")
llms += ["## Calculators", ""]
llms += [f"- [{t['title']}]({BASE}/tools/{t['slug']}/): {t['summary']}" for t in TOOLS]
llms += ["", "## Optional", "", f"- [Privacy policy]({BASE}/privacy-policy.html)", f"- [Terms of use]({BASE}/terms.html)", ""]
write("llms.txt", "\n".join(llms))

print(f"{len(ARTICLES)} articles, {len(TOOLS)} calculators, {len(REDIRECTS)} redirects, sitemap {sm.count('<loc>')} URLs")
