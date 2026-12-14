"""Generates the animated Japanese-theme SVGs in assets/. Run: python scripts/build_svgs.py

Palette (traditional colours):
  aizome  indigo   #1D2B4F      shu  vermilion #C8372D      sakura  #F4C2CB
  washi   paper    #F3ECDD      sumi ink       #1E1B18      kin     gold  #C9A24B
Everything is plain SVG with SMIL / CSS animation, so it plays inside a GitHub README.
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

AI_0 = "#0F1632"
AI = "#1D2B4F"
AI_2 = "#27396A"
AI_L = "#34508C"
AI_XL = "#7C97C9"
SHU = "#C8372D"
SAKURA = "#F4C2CB"
SAKURA_D = "#E58FA3"
WASHI = "#F3ECDD"
WASHI_D = "#E6DAC1"
SUMI = "#1E1B18"
KIN = "#C9A24B"

SERIF = "'Yu Mincho','YuMincho','Hiragino Mincho ProN','Shippori Mincho','Noto Serif JP','Noto Serif CJK JP','MS PMincho','Times New Roman',serif"

random.seed(3)


def write(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")
    print("wrote", name, len(svg) // 1024, "KB")


# ---------------------------------------------------------------- shared pieces
PETAL = "M0,-5 C4,-5 6.5,-1 3.2,3.2 L0,1 L-3.2,3.2 C-6.5,-1 -4,-5 0,-5 Z"


def petals(W, H, n, seed=11, colors=(SAKURA, SAKURA_D, "#FBE3E8")):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        x = rnd.uniform(-20, W)
        drift = rnd.uniform(-160, 90)
        dur = rnd.uniform(9, 17)
        begin = -rnd.uniform(0, dur)
        sc = rnd.uniform(0.7, 1.7)
        spin = rnd.choice([-1, 1]) * rnd.uniform(240, 600)
        col = rnd.choice(colors)
        op = rnd.uniform(0.55, 0.95)
        out.append(
            f'<g opacity="{op:.2f}"><g>'
            f'<path d="{PETAL}" fill="{col}" transform="scale({sc:.2f})">'
            f'<animateTransform attributeName="transform" type="rotate" additive="sum" from="0" to="{spin:.0f}" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></path>'
            f'<animateTransform attributeName="transform" type="translate" values="{x:.0f},-20;{x + drift * .5 + 30:.0f},{H * .5:.0f};{x + drift:.0f},{H + 20}" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
            f"</g></g>"
        )
    return "".join(out)


def seigaiha_defs(pid, fill, ring, ring_op=0.55):
    """A seamless wave pattern (seigaiha): overlapping concentric arcs."""
    circles = ""
    rows = [(-15, (0, 60)), (0, (30,)), (15, (0, 60)), (30, (30,)), (45, (0, 60))]
    for y, xs in rows:
        for x in xs:
            circles += f'<circle cx="{x}" cy="{y}" r="30" fill="{fill}" stroke="{ring}" stroke-opacity="{ring_op}"/>'
            for r in (22, 14, 6):
                circles += f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{ring}" stroke-opacity="{ring_op}"/>'
    return f'<pattern id="{pid}" width="60" height="30" patternUnits="userSpaceOnUse">{circles}</pattern>'


def hanko(x, y, size, char, rot=-5, font=None):
    """A vermilion name seal."""
    font = font or size * 0.62
    return (
        f'<g transform="translate({x},{y}) rotate({rot} {size / 2} {size / 2})">'
        f'<rect width="{size}" height="{size}" rx="{size * .09:.1f}" fill="{SHU}"/>'
        f'<rect x="{size * .07:.1f}" y="{size * .07:.1f}" width="{size * .86:.1f}" height="{size * .86:.1f}" rx="{size * .05:.1f}" fill="none" stroke="{WASHI}" stroke-opacity=".55" stroke-width="1.2"/>'
        f'<text x="{size / 2}" y="{size / 2 + font * .36:.1f}" text-anchor="middle" font-family="{SERIF}" font-size="{font:.1f}" font-weight="700" fill="{WASHI}">{char}</text>'
        f"</g>"
    )


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1280, 420
    rnd = random.Random(5)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Trex: GitHub profile, Mount Fuji at dusk with falling cherry blossoms">']
    p.append(f"""<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#0C1230"/><stop offset=".45" stop-color="{AI}"/><stop offset=".78" stop-color="#6E6F9E"/><stop offset="1" stop-color="#E9B8A3"/>
</linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{SHU}" stop-opacity=".5"/><stop offset="1" stop-color="{SHU}" stop-opacity="0"/></radialGradient>
<radialGradient id="mist" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{WASHI}" stop-opacity=".45"/><stop offset="1" stop-color="{WASHI}" stop-opacity="0"/></radialGradient>
<linearGradient id="fuji" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A3B70"/><stop offset="1" stop-color="#121A3C"/></linearGradient>
{seigaiha_defs("wave", AI, WASHI, .35)}
<style>
text{{font-family:{SERIF}}}
.rise{{opacity:0;animation:rise 1.1s cubic-bezier(.2,.7,.2,1) forwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
.tw{{animation:tw 3.5s ease-in-out infinite}}@keyframes tw{{50%{{opacity:.25}}}}
.sun{{animation:sun 7s ease-in-out infinite;transform-origin:880px 262px}}@keyframes sun{{50%{{transform:scale(1.04)}}}}
</style></defs>""")
    p.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    # stars
    for _ in range(48):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 210)
        r = rnd.choice([0.8, 1, 1.3])
        p.append(f'<circle class="tw" style="animation-delay:{rnd.uniform(0, 3.5):.1f}s" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{WASHI}" opacity=".8"/>')
    # moon (crescent) top-left of fuji
    p.append(f'<g opacity=".9"><circle cx="1130" cy="70" r="20" fill="{WASHI}"/><circle cx="1139" cy="64" r="18" fill="#10183A"/></g>')
    # sun + glow
    p.append(f'<circle cx="880" cy="262" r="210" fill="url(#glow)"/>')
    p.append(f'<g class="sun"><circle cx="880" cy="262" r="112" fill="{SHU}" opacity=".92"/></g>')
    # drifting kasumi (mist bands)
    for i, (y, w, dur, op) in enumerate([(130, 380, 60, .05), (190, 520, 80, .06), (240, 340, 70, .08)]):
        p.append(
            f'<g opacity="{op}"><rect x="-600" y="{y}" width="{w}" height="14" rx="7" fill="{WASHI}">'
            f'<animate attributeName="x" values="-{w};{W + 40}" dur="{dur}s" begin="-{i * 17}s" repeatCount="indefinite"/></rect></g>'
        )
    # far mountains
    p.append(f'<path d="M0,330 C80,290 150,300 230,318 C300,270 380,262 450,300 C520,326 560,300 620,312 L620,380 L0,380 Z" fill="{AI_2}" opacity=".7"/>')
    p.append(f'<path d="M1060,330 C1120,296 1190,286 1280,310 L1280,380 L1060,380 Z" fill="{AI_2}" opacity=".7"/>')
    # Fuji
    p.append(f'<path d="M610,350 C700,342 790,232 846,176 L914,176 C972,232 1062,342 1150,350 Z" fill="url(#fuji)"/>')
    p.append(f'<path d="M838,184 L852,176 L908,176 L922,184 L912,196 L902,187 L890,201 L878,189 L866,200 L856,190 Z" fill="{WASHI}"/>')
    p.append(f'<path d="M846,176 C810,224 740,316 700,346 C740,332 800,250 850,196 Z" fill="#0C1230" opacity=".28"/>')
    # mist at fuji base
    p.append(f'<ellipse cx="880" cy="352" rx="400" ry="34" fill="url(#mist)"/>')
    # near hills
    p.append(f'<path d="M0,372 C120,334 220,340 320,356 C420,336 520,344 620,366 L620,400 L0,400 Z" fill="#101838"/>')
    p.append(f'<path d="M700,372 C820,346 960,350 1060,364 C1140,346 1220,350 1280,362 L1280,400 L700,400 Z" fill="#101838"/>')
    # pine silhouettes + torii on the right hill
    def pine(x, y, s):
        tiers = "".join(f'<path d="M{-14 * (1 - i * .18) * s:.1f},{-i * 14 * s:.1f} L0,{-(i * 14 + 20) * s:.1f} L{14 * (1 - i * .18) * s:.1f},{-i * 14 * s:.1f} Z" fill="#0A1030"/>' for i in range(4))
        return f'<g transform="translate({x},{y})"><rect x="-2" y="0" width="4" height="{10 * s:.0f}" fill="#0A1030"/>{tiers}</g>'
    p.append(pine(1190, 372, 1.1) + pine(1222, 376, 0.8) + pine(1160, 378, 0.65) + pine(64, 372, 1.0) + pine(34, 378, 0.7))
    # torii
    tx, ty = 1060, 372
    p.append(
        f'<g transform="translate({tx},{ty})" fill="{SHU}">'
        f'<rect x="-34" y="-58" width="7" height="58"/><rect x="27" y="-58" width="7" height="58"/>'
        f'<path d="M-46,-62 C-24,-56 24,-56 46,-62 L50,-70 C26,-62 -26,-62 -50,-70 Z"/>'
        f'<rect x="-36" y="-50" width="72" height="5"/><rect x="-3" y="-60" width="6" height="10"/></g>'
    )
    # text
    p.append(f'<text class="rise" style="animation-delay:.1s" x="64" y="84" font-size="16" letter-spacing="7" fill="{SAKURA}">こんにちは  ·  HELLO, I\'M</text>')
    p.append(f'<text class="rise" style="animation-delay:.3s" x="58" y="210" font-size="128" font-weight="700" letter-spacing="16" fill="{WASHI}">TREX</text>')
    p.append(f'<g class="rise" style="animation-delay:.6s">{hanko(548, 96, 66, "竜", -6)}</g>')
    p.append(f'<text class="rise" style="animation-delay:.8s" x="66" y="258" font-size="30" letter-spacing="14" fill="{SAKURA}">トレックス</text>')
    p.append(f'<line class="rise" style="animation-delay:1s" x1="66" y1="282" x2="330" y2="282" stroke="{KIN}" stroke-width="1.5"/>')
    p.append(f'<text class="rise" style="animation-delay:1.1s" x="66" y="318" font-size="22" fill="{WASHI}">[ your tagline here ]</text>')
    p.append(f'<text class="rise" style="animation-delay:1.3s" x="66" y="346" font-size="14" letter-spacing="3" fill="#C4D2EE">[ WHAT YOU DO ]  ·  [ WHAT YOU\'RE LOOKING FOR ]</text>')
    # vertical script at right edge
    p.append(f'<text x="1252" y="40" font-size="15" letter-spacing="8" fill="{WASHI}" opacity=".8" style="writing-mode:vertical-rl">こんにちは世界</text>')
    # petals
    p.append(petals(W, H, 26))
    # sea of waves
    p.append(f'<g><rect x="0" y="384" width="{W + 60}" height="40" fill="url(#wave)"><animateTransform attributeName="transform" type="translate" from="0,0" to="-60,0" dur="9s" repeatCount="indefinite"/></rect></g>')
    p.append(f'<text x="{W - 28}" y="{H - 8}" text-anchor="end" font-size="11" letter-spacing="2" fill="{WASHI}" opacity=".85">[ city, country ]</text>')
    p.append("</svg>")
    write("hero.svg", "".join(p))


# ---------------------------------------------------------------- meishi (name card)
def meishi():
    W, H = 1000, 440
    rows = [
        ("名前", "Name", "Trex"),
        ("学び", "Studying", "[ school / course / year ]"),
        ("所在地", "Location", "[ city, country ]"),
        ("役割", "Role", "[ your role or focus ]"),
        ("状況", "Status", "[ open to ... ]"),
        ("言語", "Languages", "[ add your languages ]"),
        ("枠組み", "Frameworks", "[ add your frameworks ]"),
        ("道具", "Tools", "[ add your tools ]"),
        ("資料", "Data", "[ add your databases ]"),
        ("関心", "Interests", "[ add your interests ]"),
    ]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Name card for Trex">']
    p.append(f"""<defs>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F8F2E4"/><stop offset="1" stop-color="{WASHI_D}"/></linearGradient>
{seigaiha_defs("wv", WASHI_D, AI_L, .22)}
<style>
text{{font-family:{SERIF}}}
.r{{opacity:0;animation:r .6s ease forwards}}@keyframes r{{from{{opacity:0;transform:translateX(10px)}}to{{opacity:1;transform:none}}}}
</style></defs>""")
    p.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="url(#paper)" stroke="{AI}" stroke-width="2"/>')
    p.append(f'<rect x="12" y="12" width="{W - 24}" height="{H - 24}" rx="6" fill="none" stroke="{AI}" stroke-opacity=".35"/>')
    # wave strip along the bottom of the card
    p.append(f'<clipPath id="cc"><rect x="13" y="{H - 52}" width="{W - 26}" height="39" rx="5"/></clipPath><rect clip-path="url(#cc)" x="13" y="{H - 52}" width="{W - 26}" height="39" fill="url(#wv)"/>')
    # left: vertical name
    p.append(f'<rect x="64" y="40" width="1.5" height="{H - 130}" fill="{AI}" opacity=".25"/>')
    p.append(f'<text x="170" y="58" font-size="42" font-weight="700" letter-spacing="6" fill="{AI}" style="writing-mode:vertical-rl">トレックス</text>')
    p.append(f'<text x="110" y="62" font-size="15" letter-spacing="6" fill="{SHU}" style="writing-mode:vertical-rl">名刺 · GITHUB</text>')
    p.append(hanko(130, 326, 56, "竜", -7))
    # right: fields
    x0 = 300
    for i, (jp, en, val) in enumerate(rows):
        y = 70 + i * 34
        ph = val.startswith("[")
        p.append(f'<g class="r" style="animation-delay:{.15 + i * .09:.2f}s">')
        p.append(f'<text x="{x0}" y="{y}" font-size="17" font-weight="700" fill="{SHU}">{jp}</text>')
        p.append(f'<text x="{x0 + 84}" y="{y}" font-size="12" letter-spacing="2" fill="{AI_L}">{en.upper()}</text>')
        fill = AI_L if ph else SUMI
        weight = "400" if ph else "700"
        p.append(f'<text x="{x0 + 214}" y="{y}" font-size="19" font-weight="{weight}" fill="{fill}" fill-opacity="{.75 if ph else 1}">{escape(val)}</text>')
        p.append(f'<line x1="{x0}" y1="{y + 11}" x2="{W - 56}" y2="{y + 11}" stroke="{AI}" stroke-opacity=".18" stroke-dasharray="2 4"/></g>')
    # corner sakura
    p.append(f'<g opacity=".85"><path d="{PETAL}" fill="{SAKURA_D}" transform="translate({W - 40},34) scale(2.4) rotate(18)"/><path d="{PETAL}" fill="{SAKURA}" transform="translate({W - 66},48) scale(1.7) rotate(-22)"/></g>')
    p.append("</svg>")
    write("meishi.svg", "".join(p))


# ---------------------------------------------------------------- section headers
def headers():
    items = [
        ("whoami", "一", "About me", "自己紹介"),
        ("now", "二", "What I'm up to", "近況"),
        ("projects", "三", "Selected work", "作品"),
        ("stack", "四", "What I build with", "技術"),
        ("stats", "五", "GitHub, by the numbers", "統計"),
        ("contact", "六", "Say hello", "連絡"),
    ]
    for slug, num, label, jp in items:
        W, H = 1000, 78
        p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{num} · {escape(label)}">']
        p.append(f"""<defs><linearGradient id="hp" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F8F2E4"/><stop offset="1" stop-color="{WASHI_D}"/></linearGradient>
<style>text{{font-family:{SERIF}}}</style></defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="8" fill="url(#hp)" stroke="{AI}" stroke-width="1.5"/>
<rect x="7" y="7" width="{W - 14}" height="{H - 14}" rx="5" fill="none" stroke="{AI}" stroke-opacity=".3"/>""")
        p.append(hanko(26, 11, 56, num, -4, font=34))
        p.append(f'<text x="104" y="38" font-size="25" font-weight="700" fill="{SUMI}">{escape(label)}</text>')
        p.append(f'<text x="106" y="60" font-size="13" letter-spacing="4" fill="{AI_L}">{slug.upper()}</text>')
        # brush rule that draws itself
        p.append(f'<path d="M520,40 C600,34 700,46 800,40 S900,38 930,40" fill="none" stroke="{AI}" stroke-width="2" stroke-linecap="round" stroke-opacity=".55" stroke-dasharray="430" stroke-dashoffset="430"><animate attributeName="stroke-dashoffset" values="430;0;0" keyTimes="0;.35;1" dur="5s" repeatCount="indefinite"/></path>')
        p.append(f'<g><path d="{PETAL}" fill="{SAKURA_D}" transform="translate(944,40) scale(2.2)"><animateTransform attributeName="transform" type="rotate" additive="sum" values="-20;20;-20" dur="4s" repeatCount="indefinite"/></path></g>')
        p.append(f'<text x="{W - 24}" y="66" text-anchor="end" font-size="14" letter-spacing="6" fill="{SHU}" opacity=".9">{jp}</text>')
        p.append("</svg>")
        write(f"h-{slug}.svg", "".join(p))


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1000, 170
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thank you for visiting">']
    p.append(f"""<defs><linearGradient id="fs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AI_0}"/><stop offset="1" stop-color="{AI_2}"/></linearGradient>
{seigaiha_defs("fw", AI, WASHI, .3)}<style>text{{font-family:{SERIF}}}</style></defs>
<rect width="{W}" height="{H}" rx="10" fill="url(#fs)"/>""")
    p.append(f'<clipPath id="fc"><rect width="{W}" height="{H}" rx="10"/></clipPath>')
    p.append(f'<g clip-path="url(#fc)"><rect x="0" y="{H - 62}" width="{W + 60}" height="70" fill="url(#fw)"><animateTransform attributeName="transform" type="translate" from="0,0" to="-60,0" dur="9s" repeatCount="indefinite"/></rect>')
    p.append(petals(W, H, 12, seed=4) + "</g>")
    p.append(f'<text x="{W / 2}" y="62" text-anchor="middle" font-size="34" font-weight="700" letter-spacing="10" fill="{WASHI}">ありがとう</text>')
    p.append(f'<text x="{W / 2}" y="94" text-anchor="middle" font-size="14" letter-spacing="5" fill="{SAKURA}">THANKS FOR STOPPING BY</text>')
    p.append("</svg>")
    write("footer.svg", "".join(p))


if __name__ == "__main__":
    hero()
    meishi()
    headers()
    footer()
