"""Builds the Use cases pages: use-cases/index.html and one article per field.
Run: python3 -I _build/build_usecases.py  (Jekyll skips folders starting with _, so this isn't published.)"""
import html, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "use-cases")
SITE = "https://wandassistant.com"
DL = "https://github.com/wwang72/wand-releases/releases/latest/download/Wand-Setup.exe"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from usecases_content import CASES

CSS = """
:root{color-scheme:dark;--bg:#05080f;--bg2:#0a1020;--ink:#f2f4f8;--mut:#8b93a7;--line:#1b2233;--cy:#00e5f5;--bl:#2f6bff}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.7 Inter,system-ui,sans-serif}
a{color:var(--cy)}
h1,h2,h3,.logo{font-family:"Space Grotesk",Inter,sans-serif}
:focus-visible{outline:2px solid var(--cy);outline-offset:3px}
.wrap{max-width:1240px;margin:0 auto;padding:0 max(16px,4vw)}
nav{position:sticky;top:0;z-index:5;background:#05080fcc;backdrop-filter:blur(12px);border-bottom:1px solid #ffffff0d}
nav .wrap{display:flex;align-items:center;gap:24px;height:64px}
.logo{display:flex;align-items:center;gap:8px;font-size:21px;font-weight:600;letter-spacing:.06em;text-decoration:none;color:var(--ink);flex:1}
.logo img{width:30px;height:30px;border-radius:7px}
.links{display:flex;gap:28px;font-size:15px;font-weight:500}
.links a{text-decoration:none;color:#c6ccd8}.links a:hover,.links a[aria-current]{color:#fff}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:0 22px;border-radius:6px;font-weight:600;font-size:15px;text-decoration:none;background:var(--cy);color:#04121a}
.btn:hover{filter:brightness(1.1)}
.btn.gh{background:none;border:1px solid #ffffff2e;color:#fff}
main{padding:56px 0 96px;background:radial-gradient(ellipse 50% 30% at 10% 0%,#1a1236 0%,transparent 70%),var(--bg)}
.crumbs{font-size:14px;color:var(--mut);margin-bottom:20px}.crumbs a{color:var(--mut)}
.eyebrow{color:var(--cy);font-weight:600;font-size:14px;margin-bottom:10px;letter-spacing:.02em}
h1{font-size:clamp(36px,5.4vw,60px);line-height:1.05;font-weight:600;letter-spacing:-.01em;margin:0 0 18px;max-width:900px}
.lead{font-size:clamp(18px,1.8vw,21px);color:var(--mut);max-width:760px;margin:0 0 40px;line-height:1.5}
.art{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:56px;align-items:start}
.body{max-width:720px}
.body h2{font-size:clamp(26px,3vw,32px);line-height:1.15;margin:52px 0 14px;font-weight:600}
.body h3{font-size:21px;margin:34px 0 8px;font-weight:600}
.body p,.body li{color:#c9cfdb}
.body ul,.body ol{padding-left:22px}.body li{margin:6px 0}
.body strong{color:var(--ink)}
.say{background:#0f1a2e;border:1px solid #1f2c47;border-left:3px solid var(--cy);border-radius:10px;padding:12px 16px;margin:14px 0 18px;color:var(--ink);font-size:16px}
.say::before{content:"Try saying";display:block;color:var(--cy);font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;margin-bottom:4px}
.callout{background:#0d1424;border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:22px 0;color:#c9cfdb;font-size:16px}
.callout b{color:var(--ink)}
.plan{display:inline-block;font-size:12px;font-weight:600;color:#04121a;background:var(--cy);border-radius:4px;padding:0 6px;margin-left:6px;vertical-align:2px;line-height:1.6}
aside.side{position:sticky;top:88px}
.win{background:#0b111e;border:1px solid #23304a;border-radius:14px;box-shadow:0 40px 80px -30px #2f6bff55;overflow:hidden}
.wtop{display:flex;align-items:center;gap:10px;padding:12px 16px;border-bottom:1px solid #1c2538;font-size:13px;color:var(--mut)}
.wtop .t{flex:1;text-align:center}
.model{border:1px solid #2a3550;border-radius:6px;padding:3px 10px;color:#cfd6e4}
.wbody{padding:18px;display:flex;flex-direction:column;gap:12px;font-size:14px;line-height:1.5}
.msg{align-self:flex-end;background:#16213a;padding:10px 14px;border-radius:12px 12px 2px 12px;max-width:90%}
.steps{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.steps li{display:flex;gap:10px;align-items:flex-start;color:#c6ccd8}
.steps b{flex:none;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;background:#00e5f51f;color:var(--cy);font-size:11px;margin-top:1px}
.steps li.done b{background:var(--cy);color:#04121a}
.ans{background:#0f1a2e;border:1px solid #1f2c47;border-radius:12px;padding:10px 12px}
.note{font-size:13px;color:#5f6880;margin:10px 2px 0}
.next{margin-top:28px;border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.next h4{margin:0 0 8px;font:600 14px Inter;color:var(--mut)}
.next.bottom{display:none}
.next a{display:block;text-decoration:none;padding:4px 0;color:#c6ccd8}.next a:hover{color:var(--cy)}
.vid{display:block;width:100%;height:auto;aspect-ratio:1/1;border-radius:14px;border:1px solid var(--line);margin-bottom:20px;background:#05080f}
@media(prefers-reduced-motion:reduce){.vid{display:none}}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.card{display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--ink);background:#0b111e;border:1px solid var(--line);border-radius:14px;padding:26px 24px;transition:border-color .15s,transform .15s}
.card:hover{border-color:#00e5f566;transform:translateY(-2px)}
.card .ico{font-size:28px}
.card h2{font-size:23px;margin:0;font-weight:600}
.card p{margin:0;color:var(--mut);font-size:16px}
.card .q{font-size:14px;color:#c6ccd8;background:#0f1a2e;border-radius:8px;padding:8px 10px;margin-top:auto}
.card .go{color:var(--cy);font-weight:600;font-size:15px}
.cta-band{margin-top:64px;border:1px solid var(--line);border-radius:16px;padding:36px;text-align:center;background:radial-gradient(ellipse 60% 100% at 50% 100%,#0d2a6b 0%,transparent 70%)}
.cta-band h2{margin:0 0 10px;font-size:30px}
.cta-band p{color:var(--mut);margin:0 0 22px}
footer{border-top:1px solid var(--line);padding:28px 0;color:#5f6880;font-size:14px}
footer .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer a{color:#8b93a7}
@media(max-width:980px){.art{grid-template-columns:1fr}aside.side{position:static;order:-1;max-width:520px}aside.side .next{display:none}.next.bottom{display:block;margin-top:40px}}
@media(max-width:760px){.links{display:none}}
"""

def head(title, desc, path):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/logo.png">
<style>{CSS}</style>
<script src="/stats.js" defer></script>
</head>
<body>
<nav><div class="wrap">
  <a class="logo" href="/" aria-label="Wand home"><img src="/logo.svg" alt="" width="30" height="30">wand</a>
  <div class="links"><a href="/#features">Features</a><a href="/use-cases/" aria-current="page">Use cases</a><a href="/#vision">Vision</a></div>
  <a class="btn" href="{DL}">Download for Windows</a>
</div></nav>
"""

FOOT = """<footer><div class="wrap"><span>© 2026 Wand</span><span><a href="/">Home</a> · <a href="/use-cases/">Use cases</a> · <a href="https://wandassistant.com/privacy.html">Privacy Policy</a> · <a href="https://wandassistant.com/terms.html">Terms of Use</a></span></div></footer>
</body>
</html>
"""

# Pages that also show a short demo video (from marketing/ad in the app repo).
VIDEOS = {
    "property-management": ("property", "Wand finds tenants who are late on rent, logs a repair request, and answers a tenant question"),
    "customer-support": ("property", "Wand answers a customer question, logs a request, and drafts follow-ups"),
}

def video(c):
    v = VIDEOS.get(c["slug"])
    if not v: return ""
    return f"""<video class="vid" src="/media/wand-ad-{v[0]}.mp4" poster="/media/wand-ad-{v[0]}.jpg" autoplay muted loop playsinline preload="metadata" width="720" height="720" aria-label="{html.escape(v[1])}"></video>"""

def demo(c):
    d = c["demo"]
    steps = "".join(
        f'<li class="done"><b>✓</b>{html.escape(s)}</li>' for s in d["steps"]
    ) + (f'<li><b>{len(d["steps"])+1}</b>{html.escape(d["wait"])}</li>' if d.get("wait") else "")
    label = f'Wand app window. The user asks: {d["ask"]} Wand shows its steps and replies.'
    return f"""<div class="win" role="img" aria-label="{html.escape(label)}">
  <div class="wtop"><span>●●●</span><span class="t">Wand</span><span class="model">{d.get('model','Claude')}</span></div>
  <div class="wbody">
    <div class="msg">{html.escape(d['ask'])}</div>
    <ul class="steps">{steps}</ul>
    <div class="ans">{html.escape(d['answer'])}</div>
  </div>
</div>
<p class="note">Illustration of the app. The example task and names are made up.</p>"""

def cta():
    return f"""<div class="cta-band">
  <h2>Try it on your own work</h2>
  <p>Free to download for Windows 10 and 11. Every paid feature is open for the first 7 days.</p>
  <a class="btn" href="{DL}">Download for Windows</a>
</div>"""

def article(c, others):
    path = f"/use-cases/{c['slug']}.html"
    nxt = "".join(f'<a href="/use-cases/{o["slug"]}.html">{o["icon"]} {html.escape(o["domain"])}</a>' for o in others)
    ld = {"@context":"https://schema.org","@type":"Article","headline":c["title"],"description":c["desc"],
          "datePublished":"2026-12-21","author":{"@type":"Organization","name":"Wand"},
          "publisher":{"@type":"Organization","name":"Wand","logo":{"@type":"ImageObject","url":SITE+"/logo.png"}},
          "mainEntityOfPage":SITE+path}
    return head(f"{c['title']} | Wand", c["desc"], path) + f"""<script type="application/ld+json">{json.dumps(ld)}</script>
<main><div class="wrap">
  <div class="crumbs"><a href="/use-cases/">Use cases</a> › {html.escape(c['domain'])}</div>
  <div class="eyebrow">{c['icon']} {html.escape(c['domain'].upper())}</div>
  <h1>{html.escape(c['title'])}</h1>
  <p class="lead">{html.escape(c['lead'])}</p>
  <div class="art">
    <article class="body">{c['body']}<div class="next bottom"><h4>More use cases</h4>{nxt}</div></article>
    <aside class="side">{demo(c)}<div class="next"><h4>More use cases</h4>{nxt}</div></aside>
  </div>
  {cta()}
</div></main>
""" + FOOT

def index():
    cards = "".join(f"""<a class="card" href="/use-cases/{c['slug']}.html"><span class="ico" aria-hidden="true">{c['icon']}</span><h2>{html.escape(c['domain'])}</h2><p>{html.escape(c['card'])}</p><span class="q">“{html.escape(c['demo']['ask'])}”</span><span class="go">Read the guide →</span></a>""" for c in CASES)
    return head("Use cases: what Wand does for sales, finance, operations and more | Wand",
                "Practical guides to using Wand, the AI assistant for Windows, in sales, finance, operations, marketing, HR and customer support, with prompts you can copy.",
                "/use-cases/") + f"""<main><div class="wrap">
  <div class="eyebrow">USE CASES</div>
  <h1>The busywork in your job, handed to Wand.</h1>
  <p class="lead">Every team has hours of copying, checking and chasing. These guides show what Wand can take off your plate in eight kinds of work, with requests you can copy straight into the app.</p>
  <div class="cards">{cards}</div>
  {cta()}
</div></main>
""" + FOOT

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "index.html"), "w") as f: f.write(index())
for c in CASES:
    others = [o for o in CASES if o is not c]
    with open(os.path.join(OUT, c["slug"] + ".html"), "w") as f: f.write(article(c, others))
# Homepage demo data
with open(os.path.join(ROOT, "_build", "homepage_demos.json"), "w") as f:
    json.dump([{"slug":c["slug"],"domain":c["domain"],"icon":c["icon"],**c["demo"]} for c in CASES], f, ensure_ascii=False)
import re
for c in CASES:
    words = len(re.sub("<[^>]+>", " ", c["body"]).split())
    print(f"{c['slug']}: {words} words")
