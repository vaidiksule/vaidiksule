"""Draws assets/activity-dark.svg and assets/activity-light.svg from the public GitHub activity page.
Runs every day in GitHub Actions. No tokens, no packages."""
import datetime as dt, json, pathlib, re, sys, urllib.request

USER = "vaidiksule"
ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / "assets" / "activity.json"
FONT = '-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif'


def fetch():
    req = urllib.request.Request(f"https://github.com/users/{USER}/contributions", headers={"User-Agent": USER})
    html = urllib.request.urlopen(req, timeout=30).read().decode()
    ids = {i: d for d, i in re.findall(r'data-date="([\d-]+)"[^>]*?id="([^"]+)"', html)}
    days = {}
    for i, tip in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)', html):
        if i in ids:
            m = re.match(r"([\d,]+) contribution", tip.strip())
            days[ids[i]] = int(m.group(1).replace(",", "")) if m else 0
    if len(days) < 300:
        raise RuntimeError("activity page looks different than expected")
    return dict(sorted(days.items()))


def draw(days, dark):
    ink, soft, line, bg = ("#fff", "#9a9a9a", "#2a2a2a", "#0a0a0a") if dark else ("#111", "#666", "#e4e4e4", "#fff")
    # top, left, right shade of a block for each level
    shades = ([("#1d1d1d", "#151515", "#101010"), ("#5a5a5a", "#444", "#333"), ("#8c8c8c", "#6c6c6c", "#525252"), ("#c4c4c4", "#999", "#767676"), ("#fff", "#cfcfcf", "#a3a3a3")]
              if dark else
              [("#f1f1f1", "#e6e6e6", "#dcdcdc"), ("#c4c4c4", "#adadad", "#989898"), ("#8f8f8f", "#777", "#646464"), ("#555", "#434343", "#333"), ("#1c1c1c", "#0c0c0c", "#000")])
    items = [(dt.date.fromisoformat(d), n) for d, n in days.items()]
    total, active = sum(days.values()), sum(n > 0 for n in days.values())
    best_day, best = max(items, key=lambda x: x[1])
    run = streak = 0
    for _, n in items:
        run = run + 1 if n else 0
        streak = max(streak, run)

    W, H = 1200, 560
    ux, uy, vx, vy = 17.4, 3.1, -13.0, 9.6  # one step along weeks, one step along weekdays
    blocks = []
    for i, (d, n) in enumerate(items):
        w, k = divmod(i, 7)
        lvl = 0 if n == 0 else 1 if n < 3 else 2 if n < 7 else 3 if n < 12 else 4
        h = 4 if n == 0 else 10 + min(n, 40) ** 0.72 * 9.5
        x, y = 158 + w * ux + k * vx, 186 + w * uy + k * vy
        (ax, ay), (bx, by) = (ux * .86, uy * .86), (vx * .84, vy * .84)
        t, f, r = shades[lvl]
        p = lambda dx, dy: f"{x+dx:.1f} {y+dy:.1f}"
        g = (f'<path fill="{f}" d="M{p(bx, by-h)}L{p(ax+bx, ay+by-h)}V{y+ay+by:.1f}L{p(bx, by)}Z"/>'
             f'<path fill="{r}" d="M{p(ax, ay-h)}L{p(ax+bx, ay+by-h)}V{y+ay+by:.1f}L{p(ax, ay)}Z"/>'
             f'<path fill="{t}" d="M{p(0, -h)}L{p(ax, ay-h)}L{p(ax+bx, ay+by-h)}L{p(bx, by-h)}Z"/>')
        blocks.append((k, w, f'<g class="b" style="animation-delay:{w*18+k*12}ms">{g}</g>' if n else g))
    blocks.sort(key=lambda b: (b[0], b[1]))
    stats = [(f"{total:,}", "in the last year"), (str(active), "active days"), (f"{streak} days", "longest streak"), (str(best), f"best day, {best_day.day} {best_day:%b}".lower())]
    s = "".join(f'<g transform="translate({52+i*178} 478)"><text class="n">{a}</text><text class="l" y="26">{b}</text></g>' for i, (a, b) in enumerate(stats))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{total} contributions in the last year">'
            f'<style>text{{font-family:{FONT};fill:{ink}}}.h{{font-size:24px;font-weight:700;letter-spacing:-.5px}}.n{{font-size:38px;font-weight:700;letter-spacing:-1px}}.l{{font-size:15px;fill:{soft}}}'
            f'.b{{animation:up .7s cubic-bezier(.2,.8,.2,1) backwards}}@keyframes up{{from{{opacity:0;transform:translateY(26px)}}}}@media(prefers-reduced-motion:reduce){{.b{{animation:none}}}}</style>'
            f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="24" fill="{bg}" stroke="{line}" stroke-width="2"/>'
            f'<text class="h" x="52" y="66">a year of building</text><text class="l" x="52" y="92">every block is a day. taller means more code.</text>'
            + "".join(b[2] for b in blocks) + s + "</svg>")


if __name__ == "__main__":
    try:
        days = fetch()
        CACHE.write_text(json.dumps(days))
    except Exception as e:  # keep the last good card if GitHub is unreachable
        if not CACHE.exists():
            raise
        print("using saved data:", e, file=sys.stderr)
        days = json.loads(CACHE.read_text())
    for name in ("dark", "light"):
        (ROOT / "assets" / f"activity-{name}.svg").write_text(draw(days, name == "dark"))
