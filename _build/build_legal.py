"""Rebuild terms.html and privacy.html from the app's src/shared/legal.ts, so the site and app say the same thing."""
import html, re, sys
SRC = "/mnt/c/Users/wwk55/code/wand/src/shared/legal.ts"
SITE = "/home/pwwang/wand-site/"
ts = open(SRC, encoding="utf-8").read()

def doc(name):
    m = re.search(r"export const " + name + r" = `(.*?)`;", ts, re.S)
    return m.group(1).replace("\\`", "`").replace("\\$", "$").replace("\\\\", "\\")

# Plain names in the app's text that become links on the site (Google's review checks these two).
LINKS = {
    "myaccount.google.com/permissions": "https://myaccount.google.com/permissions",
    "Google API Services User Data Policy": "https://developers.google.com/terms/api-services-user-data-policy",
}

def inline(t):
    t = html.escape(t)
    t = re.sub(r"https://[^\s<)]+[^\s<).,;]", lambda m: f'<a href="{m.group(0)}">{m.group(0)}</a>', t)
    t = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+[\w]", lambda m: f'<a href="mailto:{m.group(0)}">{m.group(0)}</a>', t)
    for text, url in LINKS.items():
        t = t.replace(text, f'<a href="{url}">{text}</a>')
    return t

def body(md):
    out, items = [], []
    def flush():
        if items: out.append("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"); items.clear()
    first = True
    for line in md.strip().splitlines():
        line = line.strip()
        if not line: flush(); continue
        if line.startswith("- "): items.append(inline(line[2:])); continue
        flush()
        if line.startswith("## "):
            out.append(f"<h1>{inline(line[3:])}</h1>" if first else f"<h2>{inline(line[3:])}</h2>"); first = False
        else: out.append(f"<p>{inline(line)}</p>")
    flush()
    return "\n".join(out)

for name, file in (("TERMS", "terms.html"), ("PRIVACY", "privacy.html")):
    page = open(SITE + file, encoding="utf-8").read()
    head, rest = page.split("<main>", 1)
    tail = rest.split("</main>", 1)[1]
    open(SITE + file, "w", encoding="utf-8").write(head + "<main>" + body(doc(name)) + "\n</main>" + tail)
    print("wrote", file)
