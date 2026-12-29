"""Draws the project cards, the stack card and the link buttons. Edit the text here and run: python3 scripts/cards.py"""
import pathlib, random
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
F = '-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif'
M = 'ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'
T = {"dark": dict(ink="#fff", soft="#9a9a9a", line="#2a2a2a", bg="#0a0a0a", dim="#3a3a3a", chip="#1a1a1a"),
     "light": dict(ink="#111", soft="#666", line="#e4e4e4", bg="#fff", dim="#d0d0d0", chip="#f3f3f3")}
BASE = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"

def lazur(c):
    r = random.Random(4); s = ""
    for i in range(17):
        h = 14 + r.random() * 66
        s += f'<rect x="{i*12}" y="{60-h/2:.0f}" width="6" height="{h:.0f}" rx="3" fill="{c["ink"] if i<11 else c["dim"]}" style="animation:w {.8+r.random()*.7:.2f}s ease-in-out {-r.random():.2f}s infinite alternate;transform-origin:0 60px"/>'
    return s + f'<path d="M176 92l9 27 6-11 12-5Z" fill="{c["ink"]}" stroke="{c["bg"]}" stroke-width="3"/>', "@keyframes w{from{transform:scaleY(.35)}}"
def senti(c):
    s = "".join(f'<g style="animation:p 6s {i*.5}s infinite"><rect x="0" y="{i*30}" width="{w}" height="21" rx="10.500" fill="{c["chip"]}" stroke="{c["line"]}"/><rect x="10" y="{i*30+8}" width="{w-22}" height="5" rx="2.500" fill="{c["dim"]}"/></g>' for i, w in enumerate((84, 62, 96, 70)))
    s += f'<path d="M108 60h20m-7-7 7 7-7 7" fill="none" stroke="{c["soft"]}" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/>'
    return s + "".join(f'<rect x="{144+i*17}" y="{112-h}" width="11" height="{h}" rx="3" fill="{c["ink"]}" style="animation:g 6s {1.6+i*.15}s infinite;transform-origin:0 112px"/>' for i, h in enumerate((34, 58, 82, 106))), "@keyframes p{0%{opacity:0;transform:translateX(-14px)}10%,90%{opacity:1;transform:none}100%{opacity:0}}@keyframes g{0%{transform:scaleY(.08)}16%,86%{transform:none}100%{transform:scaleY(.08)}}"
def roast(c):
    return (f'<rect x="4" y="2" width="118" height="114" rx="10" fill="{c["chip"]}" stroke="{c["line"]}"/>' + "".join(f'<rect x="16" y="{y}" width="{w}" height="{h}" rx="3" fill="{c["dim"]}"/>' for y, w, h in ((16, 72, 12), (36, 92, 6), (48, 80, 6), (66, 44, 16), (92, 92, 6)))
            + f'<rect x="4" y="0" width="118" height="3" fill="{c["ink"]}" style="animation:s 3.4s ease-in-out infinite alternate"/>'
            + f'<circle cx="172" cy="60" r="30" fill="none" stroke="{c["dim"]}" stroke-width="8"/><circle cx="172" cy="60" r="30" fill="none" stroke="{c["ink"]}" stroke-width="8" stroke-linecap="round" stroke-dasharray="66 189" transform="rotate(-90 172 60)" style="animation:r 3.4s ease-in-out infinite alternate"/>'), "@keyframes s{to{transform:translateY(113px)}}@keyframes r{from{stroke-dasharray:6 189}}"
def search(c):
    s = ""
    for i, (a, b) in enumerate((("ai search", "ready"), ("robots.txt", "ready"), ("llms.txt", "ready"))):
        s += f'<g transform="translate(0 {8+i*36})"><g style="animation:b 5s {i*.45}s infinite"><rect width="204" height="26" rx="6" fill="{c["chip"]}" stroke="{c["line"]}"/><path d="M132 0h66a6 6 0 0 1 6 6v14a6 6 0 0 1-6 6h-66Z" fill="{c["ink"]}"/><path d="M11 13.500l4 4 7-9" fill="none" stroke="{c["ink"]}" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/><text x="32" y="17.500" font-family="{M}" font-size="13" fill="{c["ink"]}">{a}</text><text x="168" y="17.500" text-anchor="middle" font-family="{M}" font-size="13" font-weight="700" fill="{c["bg"]}">{b}</text></g></g>'
    return s, "@keyframes b{0%{opacity:0;transform:translateX(18px)}10%,92%{opacity:1;transform:none}100%{opacity:0}}"
def fin(c):
    P = [(100, 58, 11), (28, 26, 7), (52, 100, 8), (156, 20, 8), (190, 66, 6), (146, 104, 9), (86, 8, 5), (8, 70, 5)]
    E = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 6), (2, 7), (3, 4)]
    s = "".join(f'<path d="M{P[a][0]} {P[a][1]}L{P[b][0]} {P[b][1]}" stroke="{c["dim"]}" stroke-width="2"/><path d="M{P[a][0]} {P[a][1]}L{P[b][0]} {P[b][1]}" stroke="{c["ink"]}" stroke-width="2.500" stroke-linecap="round" stroke-dasharray="10 130" style="animation:f 2.4s {i*.22:.2f}s linear infinite"/>' for i, (a, b) in enumerate(E))
    return s + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["ink"] if i in (0,3,5) else c["soft"]}"/>' for i, (x, y, r) in enumerate(P)) + f'<circle cx="100" cy="58" r="11" fill="none" stroke="{c["ink"]}" stroke-width="2" style="animation:o 2.4s ease-out infinite;transform-origin:100px 58px"/>', "@keyframes f{from{stroke-dashoffset:10}to{stroke-dashoffset:-130}}@keyframes o{to{transform:scale(3.4);opacity:0}}"
def chain(c):
    s = ""
    for i, h in enumerate(("0000a3", "00007f", "0000c1")):
        s += f'<g transform="translate({i*74} 32)"><g style="animation:k 6s {i*.7}s infinite"><rect width="56" height="56" rx="9" fill="{c["chip"]}" stroke="{c["ink"]}" stroke-width="2"/><text x="28" y="24" text-anchor="middle" font-family="{M}" font-size="11.500" font-weight="700" fill="{c["ink"]}">{h}</text><rect x="11" y="33" width="34" height="4" rx="2" fill="{c["dim"]}"/><rect x="11" y="42" width="22" height="4" rx="2" fill="{c["dim"]}"/></g></g>'
        if i < 2: s += f'<path d="M{60+i*74} 60h10" stroke="{c["ink"]}" stroke-width="3" stroke-linecap="round" style="animation:k 6s {.5+i*.7}s infinite"/>'
    return s, "@keyframes k{0%{opacity:0;transform:translateY(-16px)}9%,92%{opacity:1;transform:none}100%{opacity:0}}"
def lens(c):
    k = c["ink"]
    return (f'<circle cx="104" cy="48" r="22" fill="{c["chip"]}" stroke="{c["soft"]}" stroke-width="2"/><path d="M62 112c4-24 20-34 42-34s38 10 42 34" fill="{c["chip"]}" stroke="{c["soft"]}" stroke-width="2"/>'
            f'<path d="M52 24V10h14M156 24V10h-14M52 98v14h14M156 98v14h-14" fill="none" stroke="{k}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" style="animation:z 2.6s ease-in-out infinite alternate;transform-origin:104px 61px"/>'
            f'<path d="M56 61h96" stroke="{k}" stroke-width="2" style="animation:y 2.6s ease-in-out infinite alternate"/>'), "@keyframes z{from{transform:scale(1.13)}}@keyframes y{from{transform:translateY(-44px)}to{transform:translateY(44px)}}"
def focal(c):
    P = [(104, 12), (156, 48), (136, 104), (72, 104), (52, 48)]
    s = "".join(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{c["dim"]}" stroke-width="2"/>' for i, a in enumerate(P) for b in P[i+1:])
    return s + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c["bg"]}" stroke="{c["ink"]}" stroke-width="2.500"/><circle cx="{x}" cy="{y}" r="13" fill="{c["ink"]}" style="animation:t 5s {i-5}s infinite"/>' for i, (x, y) in enumerate(P)), "@keyframes t{0%,20%{opacity:1}26%,96%{opacity:0}100%{opacity:1}}"

CARDS = [
 ("lazur", "lazur", "now building", ["an ai friend by your cursor.", "you talk, your mac does it."], "founder and ceo", lazur),
 ("getsentimate", "getsentimate", "live", ["thousands of youtube comments", "in, what your fans want out."], "founder and dev", senti),
 ("roastthepage", "roastthepage", "live", ["finds what's killing conversions", "on your landing page."], "founder", roast),
 ("amisearchable", "amisearchable", "open code", ["a readme badge that shows if", "ai search can reach your site."], "next.js, typescript", search),
 ("finfluence", "finfluence", "hackathon", ["a 3d graph of how news moves", "through sectors and stocks."], "next.js, three.js, openai", fin),
 ("blackeye", "blackeye", "from scratch", ["my own blockchain in python.", "mining, wallets, signatures."], "python, sha-256, ecdsa", chain),
 ("memorylens", "memorylens", "ai", ["remembers every face you meet", "and what you talked about."], "fastapi, insightface, gemini", lens),
 ("focal", "focal ai", "team", ["five ai agents argue about your", "idea, then write the plan."], "next.js, python", focal),
]
def card(c, name, tag, lines, foot, art):
    a, css = art(c)
    w = 20 + len(tag) * 8.6
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 250" role="img" aria-label="{name}: {" ".join(lines)}"><style>.x{{font-family:{F};fill:{c["ink"]}}}.s{{fill:{c["soft"]}}}{css}{BASE}</style>'
            f'<rect x="1" y="1" width="598" height="248" rx="22" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
            f'<text class="x" x="34" y="62" font-size="31" font-weight="700" letter-spacing="-1">{name}</text>'
            + "".join(f'<text class="x s" x="34" y="{102+i*27}" font-size="19">{l}</text>' for i, l in enumerate(lines))
            + f'<rect x="34" y="190" width="{w:.0f}" height="30" rx="15" fill="{c["chip"]}" stroke="{c["line"]}"/><text class="x" x="{34+w/2:.0f}" y="210" text-anchor="middle" font-size="14.500" font-weight="600">{tag}</text>'
            f'<text class="x s" x="{34+w+14:.0f}" y="210" font-size="14.500">{foot}</text><g transform="translate(362 40)">{a}</g></svg>')

ROWS = [["typescript", "python", "javascript", "next.js", "react", "node", "fastapi", "django", "flask", "tailwind"],
        ["gemini", "openai", "insightface", "deepgram", "three.js", "mongodb", "postgres", "mysql", "firebase", "supabase", "cloudflare workers", "chrome extensions"]]
def stack(c):
    s = ""; css = ""
    for r, row in enumerate(ROWS):
        x = 0; g = ""
        for t in row:
            w = 44 + len(t) * 11.6
            g += f'<g transform="translate({x:.0f} 0)"><rect width="{w:.0f}" height="50" rx="25" fill="{c["chip"]}" stroke="{c["line"]}" stroke-width="1.500"/><text class="x" x="{w/2:.0f}" y="32" text-anchor="middle" font-size="20" font-weight="600">{t}</text></g>'
            x += w + 14
        css += f"@keyframes m{r}{{{'from' if r else 'to'}{{transform:translateX(-{x:.0f}px)}}}}"
        s += f'<g transform="translate(0 {30+r*66})"><g style="animation:m{r} {38+r*8}s linear infinite">{g}<g transform="translate({x:.0f} 0)">{g}</g></g></g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 176" role="img" aria-label="{", ".join(sum(ROWS, []))}"><style>.x{{font-family:{F};fill:{c["ink"]}}}{css}{BASE}</style>'
            f'<defs><linearGradient id="f"><stop offset="0" stop-color="#000"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="k"><rect width="1200" height="176" fill="url(#f)"/></mask><clipPath id="c"><rect width="1200" height="176"/></clipPath></defs><g clip-path="url(#c)" mask="url(#k)">{s}</g></svg>')
def button(c, t, solid):
    w = 48 + len(t) * 10.4
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="42" viewBox="0 0 {w:.0f} 42" role="img" aria-label="{t}"><rect x="1" y="1" width="{w-2:.0f}" height="40" rx="20" fill="{c["ink"] if solid else c["bg"]}" stroke="{c["ink"] if solid else c["line"]}" stroke-width="1.500"/><text x="{w/2:.0f}" y="26.500" text-anchor="middle" font-family="{F}" font-size="16" font-weight="600" fill="{c["bg"] if solid else c["ink"]}">{t}</text></svg>'

if __name__ == "__main__":
    for th, c in T.items():
        for f, *a in CARDS: (OUT / f"card-{f}-{th}.svg").write_text(card(c, *a))
        (OUT / f"stack-{th}.svg").write_text(stack(c))
        for i, (f, t) in enumerate((("site", "vaidik.tech"), ("x", "x / twitter"), ("linkedin", "linkedin"), ("email", "email"))): (OUT / f"btn-{f}-{th}.svg").write_text(button(c, t, i == 0))
