"""Generates the animated SVGs in assets/. Run: python3 scripts/build_svgs.py

Palette: navy ink, pastel blues and pinks.
Everything is plain SVG with SMIL / CSS animation, so it plays inside a GitHub README.
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

NAVY_0 = "#0B1028"
NAVY = "#1B2350"
NAVY_2 = "#2A3470"
PINK = "#EC8DB5"
PINK_L = "#F6BFD5"
BLUE = "#6B95E8"
BLUE_L = "#A9C4F5"
PAPER = "#FBF7F2"
TEAL = "#3FC1B0"
GOLD = "#F2C14E"
MONO = "'JetBrains Mono','Fira Code',ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

random.seed(7)

# 5x7 pixel font, only the glyphs we need
FONT = {
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    " ": ["00000"] * 7,
}

# Mor, the pixel peacock from the portfolio (two leg frames)
MOR = [
    "..........P.P...",
    "...........P....",
    "..........BB....",
    ".........BWNB...",
    ".........BBBY...",
    "..........BB....",
    ".GG......BBB....",
    "GPGG....BBBB....",
    "GGPGGGGBBBBB....",
    ".GGPGGGBBBB.....",
    "..GGGGGBBB......",
]
MOR_LEGS_A = ["........Y..Y....", ".......Y....Y..."]
MOR_LEGS_B = [".........YY.....", ".........YY....."]
MOR_COL = {"P": PINK, "B": "#3E7BE0", "W": PAPER, "N": NAVY_0, "Y": GOLD, "G": TEAL}

TROPHY = [
    "..XXXXXXXX..",
    "XXXXXXXXXXXX",
    "X.XXXXXXXX.X",
    "X.XXXXXXXX.X",
    ".XXXXXXXXXX.",
    "..XXXXXXXX..",
    "...XXXXXX...",
    ".....XX.....",
    ".....XX.....",
    "....XXXX....",
    "..DDDDDDDD..",
    "..DDDDDDDD..",
]


def sprite(rows, colors, px, x0=0, y0=0):
    out = []
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in colors:
                out.append(f'<rect x="{x0 + c * px}" y="{y0 + r * px}" width="{px}" height="{px}" fill="{colors[ch]}"/>')
    return "".join(out)


def pixel_text(text, px, gap=1):
    """Returns (svg rects grouped per row, width, height)."""
    rects = []
    x = 0
    for ch in text:
        g = FONT[ch]
        for r, row in enumerate(g):
            for c, bit in enumerate(row):
                if bit == "1":
                    rects.append((x + c * px, r * px))
        x += (5 + gap) * px
    width = x - gap * px
    return rects, width, 7 * px


def write(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")
    print("wrote", name, len(svg) // 1024, "KB")


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1280, 420
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Trex: GitHub profile">']
    parts.append(f"""<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="{NAVY_0}"/><stop offset=".55" stop-color="{NAVY}"/><stop offset="1" stop-color="#3B2B5E"/>
</linearGradient>
<linearGradient id="ink" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="{PINK_L}"><animate attributeName="stop-color" values="{PINK_L};{BLUE_L};{PINK_L}" dur="6s" repeatCount="indefinite"/></stop>
 <stop offset=".5" stop-color="{PAPER}"/>
 <stop offset="1" stop-color="{BLUE_L}"><animate attributeName="stop-color" values="{BLUE_L};{PINK_L};{BLUE_L}" dur="6s" repeatCount="indefinite"/></stop>
</linearGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="22"/></clipPath>
</defs>
<style>
.tw{{animation:tw 3s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.15}}50%{{opacity:1}}}}
.row{{opacity:0;animation:drop .6s cubic-bezier(.2,.9,.3,1.3) forwards}}
@keyframes drop{{from{{opacity:0;transform:translateY(-24px)}}to{{opacity:1;transform:none}}}}
.sub{{opacity:0;animation:fade 1s ease forwards}}
@keyframes fade{{to{{opacity:1}}}}
.cur{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.legA{{animation:legA .5s steps(1) infinite}}
.legB{{animation:legA .5s steps(1) infinite reverse;animation-delay:.25s}}
@keyframes legA{{0%{{opacity:1}}50%{{opacity:0}}}}
</style>
<g clip-path="url(#r)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>""")
    # stars
    for _ in range(90):
        x, y = random.randrange(0, W, 4), random.randrange(0, int(H * 0.75), 4)
        s = random.choice([2, 2, 3, 4])
        c = random.choice([PAPER, PAPER, BLUE_L, PINK_L])
        parts.append(f'<rect class="tw" x="{x}" y="{y}" width="{s}" height="{s}" fill="{c}" style="animation-delay:{random.uniform(0, 3):.2f}s;animation-duration:{random.uniform(2, 5):.2f}s"/>')
    # shooting star
    parts.append(f'<rect x="0" y="0" width="60" height="2" fill="{PAPER}" opacity="0"><animateMotion dur="9s" repeatCount="indefinite" path="M1100,40 L800,190" keyPoints="0;1;1" keyTimes="0;.08;1" rotate="auto"/><animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.02;.08;1" dur="9s" repeatCount="indefinite"/></rect>')

    # pixel clouds
    def cloud(x, y, px, color, dur, op):
        shape = ["...XXXX.......", ".XXXXXXXX..XX.", "XXXXXXXXXXXXXX", ".XXXXXXXXXXXX."]
        rects = sprite(shape, {"X": color}, px)
        return (f'<g opacity="{op}"><g>{rects}<animateTransform attributeName="transform" type="translate" '
                f'values="{x},{y};{x - W - 200},{y}" dur="{dur}s" repeatCount="indefinite"/></g>'
                f'<g>{rects}<animateTransform attributeName="transform" type="translate" '
                f'values="{x + W + 200},{y};{x},{y}" dur="{dur}s" repeatCount="indefinite"/></g></g>')
    parts.append(cloud(200, 30, 8, BLUE, 70, .35))
    parts.append(cloud(900, 70, 6, BLUE_L, 55, .25))
    parts.append(cloud(600, 330, 10, PINK, 80, .35))
    parts.append(cloud(100, 360, 8, PINK_L, 60, .25))

    # moon
    parts.append(sprite(["..XXXX..", ".XXXXXX.", "XXXXX...", "XXXX....", "XXXX....", "XXXXX...", ".XXXXXX.", "..XXXX.."], {"X": PAPER}, 6, 1150, 40))

    # kicker
    parts.append(f'<text class="sub" x="{W/2}" y="92" text-anchor="middle" font-family="{MONO}" font-size="16" letter-spacing="6" fill="{BLUE_L}">HELLO, WORLD. I\'M</text>')
    # pixel name
    px = 11
    rects, tw, th = pixel_text("TREX", px)
    x0, y0 = (W - tw) / 2, 120
    rows = {}
    for (x, y) in rects:
        rows.setdefault(y, []).append(x)
    parts.append(f'<g transform="translate({x0},{y0 + 5})" opacity=".35">' + "".join(
        f'<rect x="{x}" y="{y}" width="{px}" height="{px}" fill="{PINK}"/>' for x, y in rects) + "</g>")
    parts.append(f'<g transform="translate({x0 - 4},{y0})">')
    for i, (y, xs) in enumerate(sorted(rows.items())):
        parts.append(f'<g class="row" style="animation-delay:{0.1 + i * 0.09:.2f}s">' + "".join(
            f'<rect x="{x}" y="{y}" width="{px - 1}" height="{px - 1}" fill="url(#ink)"/>' for x in xs) + "</g>")
    parts.append("</g>")
    # subtitle + cursor
    sub = "[ your tagline here ]"
    parts.append(f'<text class="sub" style="animation-delay:1s" x="{W/2}" y="252" text-anchor="middle" font-family="{MONO}" font-size="22" fill="{PAPER}">{escape(sub)}<tspan class="cur" fill="{PINK}">_</tspan></text>')
    parts.append(f'<text class="sub" style="animation-delay:1.4s" x="{W/2}" y="288" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{BLUE_L}">[ WHAT YOU STUDY OR DO ]  ·  [ WHAT YOU\'RE LOOKING FOR ]</text>')

    # ground + walking Mor
    parts.append(f'<rect x="0" y="{H - 28}" width="{W}" height="28" fill="{NAVY_0}" opacity=".7"/>')
    for i in range(0, W, 16):
        parts.append(f'<rect x="{i}" y="{H - 28}" width="8" height="3" fill="{NAVY_2}"/>')
    mpx = 4
    body = sprite(MOR, MOR_COL, mpx)
    la = sprite(MOR_LEGS_A, MOR_COL, mpx, 0, len(MOR) * mpx)
    lb = sprite(MOR_LEGS_B, MOR_COL, mpx, 0, len(MOR) * mpx)
    mor_h = (len(MOR) + 2) * mpx
    parts.append(f'<g><g>{body}<g class="legA">{la}</g><g class="legB">{lb}</g>'
                 f'<animateTransform attributeName="transform" type="translate" values="0,0;0,-3;0,0" dur=".5s" repeatCount="indefinite"/></g>'
                 f'<animateTransform attributeName="transform" type="translate" values="-80,{H - 28 - mor_h};{W + 20},{H - 28 - mor_h}" dur="18s" repeatCount="indefinite"/></g>')
    parts.append(f'<text x="{W - 24}" y="{H - 9}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{BLUE_L}" opacity=".7">[ city, country ]</text>')
    parts.append(f'<text x="24" y="{H - 9}" font-family="{MONO}" font-size="11" fill="{PINK_L}" opacity=".7">walking →</text>')
    parts.append("</g></svg>")
    write("hero.svg", "".join(parts))


# ---------------------------------------------------------------- neofetch terminal
def neofetch():
    W, H = 1000, 500
    art = [
        r"    (@)  (@)  (@)",
        r"  (@)  \  |  /  (@)",
        r"(@)---  \ | /  ---(@)",
        r"  (@)    (o>    (@)",
        r"    (@)  /||  (@)",
        r"        /_||",
        r"          ||",
        r"         _/\_",
    ]
    art_cols = [TEAL, BLUE_L, PINK, BLUE_L, TEAL, BLUE, BLUE, GOLD]
    info = [
        ("trex", "@tr3x-19", None),
        ("-----------------", None, None),
        ("Name", "Trex", None),
        ("Studying", "[ school / course / year ]", None),
        ("Location", "[ city, country ]", None),
        ("Role", "[ your role or focus ]", None),
        ("Status", "[ open to ... ]", "ok"),
        ("Languages", "[ add your languages ]", None),
        ("Frameworks", "[ add your frameworks ]", None),
        ("Tools", "[ add your tools ]", None),
        ("Data", "[ add your databases ]", None),
        ("Interests", "[ add your interests ]", None),
    ]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="neofetch-style card about Trex">']
    p.append(f"""<style>
.l{{opacity:0;animation:in .35s ease forwards}}
@keyframes in{{from{{opacity:0;transform:translateX(-8px)}}to{{opacity:1;transform:none}}}}
.cur{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.type{{animation:type 1.1s steps(9) forwards}}
@keyframes type{{from{{width:0}}to{{width:110px}}}}
.pulse{{animation:pulse 1.6s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
text{{font-family:{MONO}}}
</style>
<rect width="{W}" height="{H}" rx="16" fill="{NAVY_0}"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{NAVY_2}"/>
<rect width="{W}" height="38" rx="16" fill="{NAVY}"/><rect y="22" width="{W}" height="16" fill="{NAVY}"/>
<circle cx="24" cy="19" r="6" fill="#FF5F57"/><circle cx="44" cy="19" r="6" fill="#FEBC2E"/><circle cx="64" cy="19" r="6" fill="#28C840"/>
<text x="{W/2}" y="24" text-anchor="middle" font-size="13" fill="{BLUE_L}">trex@github: ~</text>
<text x="28" y="72" font-size="15" fill="{TEAL}">➜ <tspan fill="{BLUE_L}">~</tspan> <tspan fill="{PAPER}">neofetch</tspan></text>
<rect x="118" y="58" width="110" height="20" fill="{NAVY_0}"><animate attributeName="x" from="118" to="228" dur="1s" fill="freeze" calcMode="discrete" values="118;130;142;154;166;178;190;202;214;228"/></rect>""")
    delay = 1.1
    rects, _, _ = pixel_text("TX", 13)
    p.append(f'<defs><linearGradient id="vd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PINK_L}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient></defs>')
    p.append(f'<g class="l" style="animation-delay:{delay:.2f}s"><g transform="translate(54,98)" opacity=".4">' + "".join(f'<rect x="{x}" y="{y}" width="13" height="13" fill="{PINK}"/>' for x, y in rects) + '</g>')
    p.append('<g transform="translate(48,92)">' + "".join(f'<rect x="{x}" y="{y}" width="12" height="12" fill="url(#vd)"/>' for x, y in rects) + '</g></g>')
    for i, line in enumerate(art):
        p.append(f'<text class="l" style="animation-delay:{delay + 0.2 + i*0.06:.2f}s" x="28" y="{232 + i*22}" font-size="16" fill="{art_cols[i]}" xml:space="preserve">{escape(line)}</text>')
    delay += 0.4
    x = 330
    for i, (k, v, flag) in enumerate(info):
        y = 112 + i * 24
        d = f"animation-delay:{delay + i*0.12:.2f}s"
        if i == 0:
            p.append(f'<text class="l" style="{d}" x="{x}" y="{y}" font-size="16" font-weight="700" fill="{PINK}">{k}<tspan fill="{PAPER}">{v}</tspan></text>')
        elif i == 1:
            p.append(f'<text class="l" style="{d}" x="{x}" y="{y}" font-size="16" fill="{NAVY_2}">{k}</text>')
        else:
            col = PINK if i % 2 else BLUE_L
            val = escape(v)
            if flag == "ok":
                val = f'<tspan class="pulse" fill="#4ADE80">● </tspan><tspan fill="#4ADE80" font-weight="700">{val}</tspan>'
            p.append(f'<text class="l" style="{d}" x="{x}" y="{y}" font-size="15" xml:space="preserve"><tspan fill="{col}" font-weight="700">{escape(k)}</tspan><tspan fill="{PAPER}">: {val}</tspan></text>')
    y = 112 + len(info) * 24 + 4
    d = delay + len(info) * 0.12
    for j, c in enumerate([NAVY_0, "#FF5F57", "#28C840", GOLD, BLUE, PINK, TEAL, PAPER]):
        p.append(f'<rect class="l" style="animation-delay:{d + j*0.05:.2f}s" x="{x + j*30}" y="{y - 14}" width="30" height="18" fill="{c}"/>')
    p.append(f'<text class="l" style="animation-delay:{d+0.5:.2f}s" x="28" y="{H-24}" font-size="15" fill="{TEAL}">➜ <tspan fill="{BLUE_L}">~</tspan> <tspan class="cur" fill="{PAPER}">▋</tspan></text>')
    p.append("</svg>")
    write("neofetch.svg", "".join(p))


# ---------------------------------------------------------------- section headers
def headers():
    items = [
        ("whoami", "01", "about me"),
        ("now", "02", "what I'm up to"),
        ("projects", "03", "selected work"),
        ("stack", "04", "what I build with"),
        ("stats", "05", "github, by the numbers"),
        ("contact", "06", "say hello"),
    ]
    for slug, num, label in items:
        W, H = 1000, 64
        cmd = f"cd ./{slug}"
        p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{num} · {label}">']
        p.append(f"""<style>text{{font-family:{MONO}}}
.cur{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
</style>
<rect width="{W}" height="{H}" rx="14" fill="{NAVY_0}" stroke="{NAVY_2}"/>
<clipPath id="hc"><rect width="{W}" height="{H}" rx="14"/></clipPath>
<rect clip-path="url(#hc)" x="0" y="{H-4}" width="0" height="4" fill="{PINK}"><animate attributeName="width" values="0;{W};{W}" keyTimes="0;.5;1" dur="4s" repeatCount="indefinite"/><animate attributeName="fill" values="{PINK};{BLUE};{PINK}" dur="8s" repeatCount="indefinite"/></rect>
<text x="24" y="40" font-size="22" font-weight="800" fill="{PINK}">{num}</text>
<text x="70" y="40" font-size="20" fill="{PAPER}"><tspan fill="{TEAL}">➜ </tspan>{escape(cmd)}<tspan class="cur" fill="{PINK}">_</tspan></text>
<text x="{W-24}" y="40" text-anchor="end" font-size="14" letter-spacing="2" fill="{BLUE_L}">{escape(label.upper())}</text>
</svg>""")
        write(f"h-{slug}.svg", "".join(p))


if __name__ == "__main__":
    hero()
    neofetch()
    headers()
