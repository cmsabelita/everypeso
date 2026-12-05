"""Render 1200x630 share images to assets/img/og/ with headless Chrome. Run from the site root."""
import html, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from articles import ARTICLES, TOOLS, TOPICS

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPIC = {k: n for k, n, _ in TOPICS}
ICON = "file://" + os.path.join(ROOT, "assets/img/icon-192.png")

def h1(s):
    return s[0].upper() + s[1:]

jobs = [(a["slug"], TOPIC[a["topic"]], h1(a["h1"])) for a in ARTICLES]
jobs += [(t["slug"], "Free calculator", h1(t["h1"])) for t in TOOLS]
jobs += [("learn", "Money tips", "Money tips for Filipinos"), ("tools", "Free calculators", "Budget, emergency fund and net worth calculators")]

tmp = tempfile.mkdtemp()
for slug, label, title in jobs:
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;background:#121212;color:#fff;font-family:-apple-system,"SF Pro Display",system-ui,sans-serif;
padding:72px 80px;display:flex;flex-direction:column;justify-content:space-between;
background-image:radial-gradient(circle at 100% 0,rgba(49,162,76,.35),transparent 55%)}}
.label{{color:#31a24c;font-size:30px;font-weight:700;letter-spacing:.5px;text-transform:uppercase}}
h1{{font-size:{76 if len(title) < 40 else 64}px;line-height:1.1;font-weight:800;max-width:1000px;margin-top:24px}}
.brand{{display:flex;align-items:center;gap:18px;font-size:34px;font-weight:700}}
.brand img{{width:64px;height:64px;border-radius:14px}}
.brand span{{color:#98989d;font-weight:500;font-size:28px;margin-left:auto}}
</style></head><body><div><div class="label">{html.escape(label)}</div><h1>{html.escape(title)}</h1></div>
<div class="brand"><img src="{ICON}">EveryPeso<span>everypeso.everyapp.site</span></div></body></html>"""
    src = os.path.join(tmp, slug + ".html")
    open(src, "w").write(page)
    png = os.path.join(tmp, slug + ".png")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--window-size=1200,630", f"--screenshot={png}", "file://" + src], check=True, capture_output=True)
    out = os.path.join(ROOT, "assets/img/og", slug + ".jpg")
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82", png, "--out", out], check=True, capture_output=True)
print(len(jobs), "images")
