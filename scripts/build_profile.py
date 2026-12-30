#!/usr/bin/env python3
"""Rebuilds the auto-generated parts of the profile README from the public GitHub API.
Runs in GitHub Actions (hourly). No secrets beyond the built-in GITHUB_TOKEN; reads public data only."""
import json, os, re, urllib.request, urllib.parse, html, datetime

USER = os.environ.get("PROFILE_USER", "khemraj73-coder")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SKIP = {USER.lower()}

def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "krb-profile"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise

EMOJI = {"krb-nepali-patro": "🗓️", "nepali-translit": "🔤", "nepali-translit-keyboard": "⌨️", "type-mala": "🏁",
         "barnamala-sikai": "🧒", "krb-downloader": "⚡", "himal-video-player": "🎬", "himal-os": "🏔️",
         "krb-w10-pe": "🪟", "pasal-khata": "📒", "retailflow-erp": "🏬", "opsflow": "⚙️",
         "shuvam-recondition-house": "🏍️"}
LANG_COLOR = {"JavaScript": "F7DF1E", "TypeScript": "3178C6", "Python": "3776AB", "Kotlin": "7F52FF", "Dart": "0175C2",
              "PowerShell": "5391FE", "HTML": "E34F26", "Rust": "DEA584", "CSS": "1572B6"}
LANG_LOGO = {"JavaScript": "javascript", "TypeScript": "typescript", "Python": "python", "Kotlin": "kotlin", "Dart": "dart",
             "PowerShell": "powershell", "HTML": "html5", "Rust": "rust", "CSS": "css3"}

def badge(label, msg, color, logo=None):
    q = lambda s: urllib.parse.quote(str(s).replace("-", "--").replace("_", "__"), safe="")
    u = f"https://img.shields.io/badge/{q(label)}-{q(msg)}-{color}?style=flat-square"
    if logo:
        u += f"&logo={logo}&logoColor=white"
    return u

def title(name):
    t = name.replace("-", " ").replace("_", " ")
    return " ".join(w if w.isupper() else w.capitalize() for w in t.split())

def main():
    repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&sort=pushed") or []
    repos = [r for r in repos if not r["fork"] and not r["archived"] and not r["private"] and r["name"].lower() not in SKIP]
    items = []
    for r in repos:
        rels = get(f"https://api.github.com/repos/{USER}/{r['name']}/releases?per_page=1") or []
        rel = rels[0] if rels else None
        items.append((r, rel))
    langs = sorted({r["language"] for r, _ in items if r["language"]})
    shipped = sum(1 for _, rel in items if rel)

    cells = []
    for r, rel in items:
        n = r["name"]; em = EMOJI.get(n.lower(), "📦")
        desc = html.escape((r["description"] or "Work in progress.").strip())
        if len(desc) > 170:
            desc = desc[:167].rstrip() + "…"
        b = []
        if r["language"]:
            b.append(f'<img src="{badge("", r["language"], LANG_COLOR.get(r["language"], "6D28D9"), LANG_LOGO.get(r["language"]))}" />')
        if rel:
            b.append(f'<img src="{badge("release", rel["tag_name"], "FF8A5B")}" />')
        upd = r["pushed_at"][:10]
        b.append(f'<img src="{badge("updated", upd, "1B1F4B")}" />')
        topics = " ".join(f"<code>{html.escape(t)}</code>" for t in (r.get("topics") or [])[:4])
        links = [f'<a href="{r["html_url"]}">Code</a>']
        if rel:
            links.append(f'<a href="{r["html_url"]}/releases/latest">Download</a>')
        if r.get("homepage"):
            links.append(f'<a href="{html.escape(r["homepage"])}">Live</a>')
        cells.append(f'<td width="50%" valign="top">\n<h3>{em} <a href="{r["html_url"]}">{html.escape(title(n))}</a></h3>\n'
                     f'{" ".join(b)}<br/>\n<sub>{desc}</sub><br/>\n{topics + "<br/>" if topics else ""}\n<b>{" · ".join(links)}</b>\n</td>')
    rows = ""
    for i in range(0, len(cells), 2):
        pair = cells[i:i + 2] + ([] if len(cells[i:i + 2]) == 2 else ['<td width="50%"></td>'])
        rows += "<tr>\n" + "\n".join(pair) + "\n</tr>\n"
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    block = (f'<div align="center">\n\n<img src="{badge("projects", len(items), "6D28D9", "github")}" /> '
             f'<img src="{badge("with releases", shipped, "FF8A5B", "rocket")}" /> '
             f'<img src="{badge("languages", len(langs), "1B1F4B", "codeforces")}" />\n\n</div>\n\n'
             f'<table>\n{rows}</table>\n\n<sub>🔄 This list updates itself whenever a new public project appears · last sync {stamp}</sub>')
    path = os.path.join(ROOT, "README.md")
    s = open(path, encoding="utf-8").read()
    s = re.sub(r"(<!-- PROJECTS:START -->).*?(<!-- PROJECTS:END -->)", lambda m: f"{m.group(1)}\n{block}\n{m.group(2)}", s, flags=re.S)
    open(path, "w", encoding="utf-8").write(s)
    terminal(items)

def terminal(items):
    lines = [("cmd", f"$ krb ls --projects --user {USER}")]
    for r, rel in items:
        lang = (r["language"] or "—")[:10]
        ver = rel["tag_name"] if rel else "dev"
        lines.append(("row", (EMOJI.get(r["name"].lower(), "📦"), r["name"][:30], lang, ver, bool(rel))))
    lines.append(("ok", f"✔ {len(items)} projects · offline-first · Nepali + English"))
    lh = 26; h = 70 + lh * len(lines) + 20
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" width="900" height="{h}">',
           '<style>.l{opacity:0;animation:t .35s ease-out forwards}@keyframes t{from{opacity:0;transform:translateX(-8px)}to{opacity:1;transform:none}}'
           '.c{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}'
           'text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:16px}</style>',
           f'<rect width="900" height="{h}" rx="18" fill="#0B0F2A"/>',
           '<rect width="900" height="40" rx="18" fill="#1B1F4B"/><rect y="22" width="900" height="18" fill="#1B1F4B"/>',
           '<circle cx="28" cy="20" r="7" fill="#FF5F57"/><circle cx="52" cy="20" r="7" fill="#FEBC2E"/><circle cx="76" cy="20" r="7" fill="#28C840"/>',
           '<text x="450" y="26" text-anchor="middle" fill="#9AA4FF" style="font-size:14px">krb@himalaya: ~</text>']
    y = 72
    for i, (k, t) in enumerate(lines):
        col = {"cmd": "#FFD58A", "row": "#D9DCFF", "ok": "#7CF29A"}[k]
        d = f"animation-delay:{0.4 + i * 0.28:.2f}s"
        if k == "row":
            em, nm, lg, vr, ok = t
            out.append(f'<text class="l" y="{y}" style="{d}"><tspan x="28">{em}</tspan><tspan x="60" fill="{col}">{html.escape(nm)}</tspan>'
                       f'<tspan x="420" fill="#9AA4FF">{html.escape(lg)}</tspan><tspan x="580" fill="#FFB347">{html.escape(vr)}</tspan>'
                       f'<tspan x="700" fill="{'#7CF29A' if ok else '#9AA4FF'}">{'● ready' if ok else '◌ building'}</tspan></text>')
        else:
            out.append(f'<text class="l" x="28" y="{y}" fill="{col}" style="{d}">{html.escape(t)}</text>')
        y += lh
    out.append(f'<rect class="c" x="28" y="{y - 16}" width="10" height="18" fill="#FFD58A"/>')
    out.append("</svg>")
    open(os.path.join(ROOT, "assets", "terminal.svg"), "w", encoding="utf-8").write("\n".join(out))

if __name__ == "__main__":
    main()
