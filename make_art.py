"""Draws the animated SVGs used by the profile README. All artwork is original.

Run: python3 make_art.py   (writes ./assets/*.svg)
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)
INK = "#1b1035"
BIG = "font-family=\"'Arial Black','Segoe UI Black',Impact,'DejaVu Sans',sans-serif\" font-weight=\"900\""
TXT = "font-family=\"'Trebuchet MS','Segoe UI',Verdana,'DejaVu Sans',sans-serif\" font-weight=\"700\""
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
rnd = random.Random(7)


def save(name, w, h, title, css, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f"<title>{title}</title><style>{css}{CALM}</style>{body}</svg>\n"
    )


def rays(cx, cy, r, n, fill, op):
    d = ""
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + 0.5) / n
        d += f"M{cx} {cy}L{cx+r*math.cos(a):.0f} {cy+r*math.sin(a):.0f}L{cx+r*math.cos(b):.0f} {cy+r*math.sin(b):.0f}Z"
    return f'<path d="{d}" fill="{fill}" opacity="{op}"/>'


def hero():
    """Original chibi coder, drawn around (0,0) = chin."""
    o = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    return f"""
<g class="bob">
 <path d="M-78 120C-80 40-46 8 0 8S80 40 78 120Z" fill="#ff7a2f" {o}/>
 <path d="M30 12C62 26 78 60 78 120H48C54 70 48 40 30 12Z" fill="#d9531e"/>
 <path d="M-34 14Q0 46 34 14L26 4H-26Z" fill="#ffa35c" {o}/>
 <path d="M-14 34v24M14 34v24" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
 <path d="M-88 -92L-122 -118L-90 -126L-116 -164L-72 -154L-78 -198L-38 -170L-16 -214L10 -172L48 -204L50 -160L98 -172L80 -132L120 -122L88 -92L96 -50L70 -60H-70L-94 -46Z" fill="#20305e" {o}/>
 <ellipse cx="-73" cy="-62" rx="12" ry="16" fill="#ffd2b0" {o}/><ellipse cx="73" cy="-62" rx="12" ry="16" fill="#ffd2b0" {o}/>
 <path d="M-70 -100Q-74 -30 -38 -6Q0 16 38 -6Q74 -30 70 -100Q0 -140 -70 -100Z" fill="#ffdcc0" {o}/>
 <path d="M70 -100Q74 -30 38 -6Q20 5 4 6Q50 -20 50 -100Z" fill="#f5bd9a" opacity=".6"/>
 <g class="blink"><ellipse cx="-32" cy="-58" rx="14" ry="19" fill="{INK}"/><ellipse cx="32" cy="-58" rx="14" ry="19" fill="{INK}"/>
  <ellipse cx="-31" cy="-50" rx="9" ry="9" fill="#3fc9d6"/><ellipse cx="33" cy="-50" rx="9" ry="9" fill="#3fc9d6"/>
  <circle cx="-37" cy="-66" r="5.500" fill="#fff"/><circle cx="27" cy="-66" r="5.500" fill="#fff"/></g>
 <g fill="#bdf6ff" fill-opacity=".18" stroke="{INK}" stroke-width="5"><circle cx="-32" cy="-57" r="27"/><circle cx="32" cy="-57" r="27"/></g>
 <path d="M-5 -58Q0 -62 5 -58" fill="none" {o}/>
 <g class="glint"><path d="M-50 -44L-30 -80L-18 -76L-40 -36ZM14 -44L34 -80L46 -76L24 -36Z" fill="#fff" opacity=".9"/></g>
 <path d="M-50 -92L-18 -86M50 -100L18 -88" {o}/>
 <path d="M-12 -14Q6 -8 18 -20" fill="none" {o}/>
 <path d="M-54 -26l8 -6M-44 -24l8 -6M40 -24l8 -6M50 -26l8 -6" stroke="#ff7f8e" stroke-width="3.500" stroke-linecap="round"/>
 <path d="M-74 -92L-62 -140L-40 -98L-22 -146L0 -100L24 -146L40 -98L64 -140L74 -92Q40 -118 0 -116Q-40 -118 -74 -92Z" fill="#20305e" {o}/>
 <path d="M-62 -128L-56 -112M-20 -134L-14 -116M24 -134L26 -116" stroke="#4d6bb5" stroke-width="6" stroke-linecap="round"/>
 <path class="sweat" d="M84 -110q-10 16 0 22q10 -6 0 -22Z" fill="#8fe6ff" {o}/>
</g>
<path d="M-94 58H94L106 128H-106Z" fill="#3b3560" {o}/>
<path d="M-94 58H94L96 70H-96Z" fill="#5a5290"/>
<path class="glow" d="M0 78l7 14 15 2-11 10 3 15-14-7-14 7 3-15-11-10 15-2Z" fill="#ffd84a"/>
<g class="tap"><ellipse cx="-88" cy="116" rx="20" ry="14" fill="#ffdcc0" {o}/></g>
<g class="tap b"><ellipse cx="88" cy="116" rx="20" ry="14" fill="#ffdcc0" {o}/></g>"""


def banner():
    lines = [
        ("It works on my machine.", "So we're shipping my machine."),
        ("The model is 99% confident.", "It is also 100% wrong."),
        ("I put guardrails on the AI.", "Nobody put any on me."),
        ("One more episode,", "then I'll fix the bug. Promise."),
    ]
    css = """
.spin{animation:s 90s linear infinite;transform-origin:640px 210px}@keyframes s{to{transform:rotate(360deg)}}
.bob{animation:b 2.4s ease-in-out infinite}@keyframes b{50%{transform:translateY(-5px)}}
.blink{animation:k 4.5s infinite;transform-origin:0 -56px}@keyframes k{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.08)}}
.glint{opacity:0;animation:g 6s infinite}@keyframes g{0%,68%,82%,100%{opacity:0}72%,78%{opacity:1}}
.sweat{animation:w 3s ease-in infinite}@keyframes w{0%,40%{opacity:0;transform:translateY(-8px)}55%{opacity:1}100%{opacity:0;transform:translateY(36px)}}
.tap{animation:t .32s ease-in-out infinite alternate}.tap.b{animation-delay:.16s}@keyframes t{to{transform:translateY(-7px)}}
.glow{animation:o 1.6s ease-in-out infinite alternate}@keyframes o{from{opacity:.55}}
.line{opacity:0;animation:l 16s infinite}@keyframes l{0%,1%{opacity:0}3%,23%{opacity:1}25%,100%{opacity:0}}
.petal{animation:p linear infinite}@keyframes p{from{transform:translate(60px,-40px) rotate(0)}to{transform:translate(-190px,400px) rotate(540deg)}}
.win{animation:n 5s steps(1) infinite}@keyframes n{50%{opacity:.15}}
.cloud{animation:c 26s ease-in-out infinite alternate}@keyframes c{to{transform:translateX(46px)}}
@media (prefers-reduced-motion:reduce){.line.first{opacity:1}}"""
    city, x = "", 0
    while x < 840:
        w, h = rnd.randint(34, 66), rnd.randint(30, 92)
        city += f'<rect x="{x}" y="{340-h}" width="{w}" height="{h}" fill="#2b1a55"/>'
        for wx in range(x + 8, x + w - 8, 13):
            for wy in range(340 - h + 9, 332, 15):
                if rnd.random() < 0.42:
                    c = ' class="win" style="animation-delay:-%.1fs"' % (rnd.random() * 5) if rnd.random() < 0.3 else ""
                    city += f'<rect{c} x="{wx}" y="{wy}" width="6" height="7" fill="#ffd36b"/>'
        x += w
    petals = "".join(
        f'<g transform="translate({rnd.randint(60,880)} 0)"><path class="petal" style="animation-duration:{rnd.uniform(7,13):.1f}s;'
        f'animation-delay:-{rnd.uniform(0,13):.1f}s" d="M0 0Q9 -9 15 1Q9 10 0 0Z" fill="#ffc3dc"/></g>'
        for _ in range(16)
    )
    bubble = "".join(
        f'<g class="line{" first" if i == 0 else ""}" style="animation-delay:{i*4}s" {TXT} font-size="19" fill="{INK}" text-anchor="middle">'
        f'<text x="222" y="234">{a}</text><text x="222" y="260">{b}</text></g>'
        for i, (a, b) in enumerate(lines)
    )
    body = f"""<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#3a1c71"/><stop offset=".5" stop-color="#d1437b"/><stop offset="1" stop-color="#ff9a4d"/></linearGradient>
<pattern id="dots" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.700" fill="#fff"/></pattern>
<clipPath id="f"><rect width="840" height="340" rx="18"/></clipPath></defs>
<g clip-path="url(#f)"><rect width="840" height="340" fill="url(#sky)"/>
<g class="spin">{rays(640,210,760,22,"#ffe08a",".20")}</g>
<circle cx="640" cy="190" r="142" fill="#ffdf6b"/><circle cx="640" cy="190" r="142" fill="url(#dots)" opacity=".3"/>
<g class="cloud" fill="#fff" opacity=".85"><path d="M430 74q4 -24 28 -20q12 -22 36 -10q24 -4 24 18q18 2 16 12H430Z"/></g>
{city}{petals}
<g transform="translate(640 226) scale(.92)">{hero()}</g>
<g transform="rotate(-3 200 100)"><g {BIG} font-size="58" stroke-linejoin="round">
<text x="36" y="86" textLength="300" lengthAdjust="spacingAndGlyphs" fill="{INK}" stroke="{INK}" stroke-width="16">ROUNAK</text>
<text x="36" y="86" textLength="300" lengthAdjust="spacingAndGlyphs" fill="#ffe14d">ROUNAK</text>
<text x="36" y="142" textLength="350" lengthAdjust="spacingAndGlyphs" fill="{INK}" stroke="{INK}" stroke-width="16">AGARWAL</text>
<text x="36" y="142" textLength="350" lengthAdjust="spacingAndGlyphs" fill="#fff">AGARWAL</text></g></g>
<path d="M52 198H392Q416 198 416 222V230L468 214L416 252V256Q416 280 392 280H52Q28 280 28 256V222Q28 198 52 198Z" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
{bubble}
<rect x="2.500" y="2.500" width="835" height="335" rx="16" fill="none" stroke="{INK}" stroke-width="5"/></g>"""
    save("banner.svg", 840, 340, "Rounak Agarwal, as an anime title card", css, body)


ICONS = {
    "trophy": '<path d="M-18 -24H18V-8Q18 12 0 14Q-18 12 -18 -8Z" fill="#ffd84a"/><path d="M-18 -18H-30Q-30 0 -15 2M18 -18H30Q30 0 15 2" fill="none"/><path d="M0 14V22M-14 25H14" fill="none"/><path d="M-9 -16V-6" stroke="#fff"/>',
    "bus": '<rect x="-34" y="-22" width="68" height="38" rx="8" fill="#ffd84a"/><path d="M-26 -14H-8V0H-26ZM-2 -14H14V0H-2ZM20 -14H33V0H20Z" fill="#bdf6ff"/><circle cx="-18" cy="17" r="8" fill="#fff"/><circle cx="18" cy="17" r="8" fill="#fff"/>',
    "swords": '<path d="M-26 -24L-16 -24L18 12L10 20L-26 -14Z" fill="#fff"/><path d="M26 -24L16 -24L-18 12L-10 20L26 -14Z" fill="#dff8ff"/><path d="M6 24L24 6M-6 24L-24 6M16 16L26 26M-16 16L-26 26" fill="none"/>',
    "scroll": '<path d="M-22 -22H22V20H-22Z" fill="#fff3d0"/><path d="M-30 -26H30V-16H-30ZM-30 16H30V26H-30Z" fill="#ff7a2f"/><path d="M-12 -6H12M-12 4H6" fill="none"/>',
    "bolt": '<path d="M6 -30L-20 4H-3L-8 30L20 -8H3Z" fill="#ffe14d"/>',
}


def episode(n, slug, title, sub, icon, c1, c2):
    css = """
.sp{animation:m 1.1s linear infinite}@keyframes m{from{transform:translateX(260px)}to{transform:translateX(-520px)}}
.ic{animation:j .9s cubic-bezier(.3,0,.4,1) infinite alternate}@keyframes j{from{transform:translateY(4px) rotate(-5deg)}to{transform:translateY(-5px) rotate(5deg)}}
.sh{animation:h 5s ease-in-out infinite}@keyframes h{0%,60%{transform:translateX(-220px)}100%{transform:translateX(1000px)}}"""
    sp = "".join(
        f'<path class="sp" style="animation-duration:{rnd.uniform(.9,2.1):.2f}s;animation-delay:-{rnd.random()*2:.2f}s" d="M{rnd.randint(420,860)} {y}h{rnd.randint(60,170)}" stroke="#fff" stroke-width="{rnd.choice([2,3,4])}" opacity=".45"/>'
        for y in range(12, 82, 7)
    )
    body = f"""<defs><linearGradient id="g"><stop stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<clipPath id="c"><path d="M22 6H836L818 86H4Z"/></clipPath><clipPath id="r"><path d="M610 0H840V92H590Z"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="840" height="92" fill="url(#g)"/><g clip-path="url(#r)">{sp}</g><path class="sh" d="M0 0H60L30 92H-30Z" fill="#fff" opacity=".25"/>
<path d="M0 0H150L126 92H0Z" fill="{INK}"/></g>
<path d="M22 6H836L818 86H4Z" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
<text x="74" y="36" {TXT} font-size="15" fill="#fff" text-anchor="middle" letter-spacing="3">EPISODE</text>
<text x="70" y="73" {BIG} font-size="36" fill="#ffe14d" text-anchor="middle">{n:02d}</text>
<g {BIG} font-size="27"><text x="158" y="45" fill="{INK}" stroke="{INK}" stroke-width="8" stroke-linejoin="round">{title}</text><text x="158" y="45" fill="#fff">{title}</text></g>
<text x="154" y="71" {TXT} font-size="17" fill="{INK}">{sub}</text>
<g transform="translate(768 46)"><circle r="37" fill="#fff" opacity=".35"/><g class="ic" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">{ICONS[icon]}</g></g>"""
    save(f"ep{n}-{slug}.svg", 840, 92, f"Episode {n}: {title}. {sub}", css, body)


def power():
    rows = [
        ("CODEFORCES", "1615 peak, Expert", 0.72, "#ff5d8f"),
        ("LEETCODE", "1897, Knight, top 5%", 0.88, "#ff9a3d"),
        ("CODECHEF", "1660 peak, 3 stars", 0.74, "#3fc9d6"),
        ("SARCASM", "it's over the chart", 1.0, "#b07cff"),
        ("SLEEP", "stat not found", 0.05, "#7be06f"),
    ]
    css = """
.bar{animation:f 7s cubic-bezier(.2,.8,.2,1) infinite;transform-box:fill-box;transform-origin:0 50%}@keyframes f{0%{transform:scaleX(0)}22%,100%{transform:scaleX(1)}}
.au{animation:u 1.1s ease-in-out infinite alternate;transform-origin:120px 150px}@keyframes u{from{transform:scale(.95)}to{transform:scale(1.07)}}
.bob{animation:b 1.2s ease-in-out infinite}@keyframes b{50%{transform:translateY(-4px)}}
.blink,.glow{opacity:1}.glint{animation:g 3.5s infinite}@keyframes g{0%,55%,100%{opacity:0}60%,90%{opacity:1}}.sweat{opacity:0}"""
    bars = ""
    for i, (name, val, frac, col) in enumerate(rows):
        y = 44 + i * 46
        bars += f"""<text x="262" y="{y}" {BIG} font-size="16" fill="#fff">{name}</text><text x="806" y="{y}" {TXT} font-size="16" fill="#ffe9a8" text-anchor="end">{val}</text>
<rect x="260" y="{y+7}" width="548" height="17" rx="8.500" fill="#120a28" stroke="#6a55a8" stroke-width="2"/>
<rect class="bar" style="animation-delay:{i*.15:.2f}s" x="263" y="{y+10}" width="{542*frac:.0f}" height="11" rx="5.500" fill="{col}"/>"""
    aura = "M120 6L142 52L176 22L178 72L222 62L200 108L238 130L204 160L226 204L184 208L188 262H52L56 208L14 204L36 160L2 130L40 108L18 62L62 72L64 22L98 52Z"
    body = f"""<clipPath id="p"><rect width="840" height="280" rx="18"/></clipPath><g clip-path="url(#p)"><rect width="840" height="280" fill="#251548"/>
<g opacity=".5">{rays(120,150,300,18,"#4b2d8c","1")}</g><g class="au"><path d="{aura}" fill="#ffe14d"/><path d="{aura}" fill="#fff" opacity=".55" transform="translate(24 32) scale(.8)"/></g>
<g transform="translate(120 188) scale(.72)">{hero()}</g>{bars}</g>
<rect x="2.500" y="2.500" width="835" height="275" rx="16" fill="none" stroke="{INK}" stroke-width="5"/>"""
    save("power-level.svg", 840, 280, "Power levels: Codeforces 1615 peak, LeetCode 1897, CodeChef 1660 peak. Sarcasm: maxed. Sleep: not found.", css, body)


def footer():
    css = """
.walk{animation:x 15s linear infinite}@keyframes x{from{transform:translateX(-90px)}to{transform:translateX(900px)}}
.hop{animation:y .4s ease-in-out infinite alternate}@keyframes y{to{transform:translateY(-4px)}}
.a{animation:q .4s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 0}.b{animation-direction:alternate-reverse}@keyframes q{from{transform:rotate(-24deg)}to{transform:rotate(24deg)}}
.tail{animation:r .8s ease-in-out infinite alternate;transform-origin:-30px -4px}@keyframes r{to{transform:rotate(18deg)}}
.st{animation:e 2.6s ease-in-out infinite alternate}@keyframes e{to{opacity:.2}}"""
    stars = "".join(
        f'<circle class="st" style="animation-delay:-{rnd.random()*3:.1f}s" cx="{rnd.choice([rnd.randint(16,215), rnd.randint(625,824)])}" cy="{rnd.randint(10,78)}" r="{rnd.choice([1.5,2,2.5])}" fill="#fff"/>'
        for _ in range(34)
    )
    o = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
    cat = f"""<g class="walk"><g transform="translate(0 109) scale(.58)"><g class="hop">
<path class="tail" d="M-30 -4Q-54 -10 -48 -36" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path class="tail" d="M-30 -4Q-54 -10 -48 -36" fill="none" stroke="#ff9a3d" stroke-width="6" stroke-linecap="round"/>
<g fill="#ff9a3d" {o}><rect class="a" x="-26" y="4" width="10" height="19" rx="5"/><rect class="a b" x="-12" y="4" width="10" height="19" rx="5"/><rect class="a b" x="8" y="4" width="10" height="19" rx="5"/><rect class="a" x="20" y="4" width="10" height="19" rx="5"/>
<rect x="-34" y="-20" width="66" height="32" rx="15"/><path d="M12 -34L16 -56L30 -44H44L58 -56L62 -34Q64 -8 37 -8Q10 -8 12 -34Z"/></g>
<path d="M-18 -18v9M-8 -18v9M2 -18v9" stroke="#d9641e" stroke-width="4" stroke-linecap="round"/>
<path d="M22 -31H34M42 -31H54" {o}/><path d="M34 -20Q38 -16 42 -20" fill="none" {o}/></g></g></g>"""
    body = f"""<clipPath id="k"><rect width="840" height="140" rx="18"/></clipPath><g clip-path="url(#k)"><rect width="840" height="140" fill="#251548"/>{stars}
<rect y="122" width="840" height="18" fill="#d1437b"/><rect y="122" width="840" height="4" fill="{INK}"/>
<text x="420" y="46" {BIG} font-size="28" fill="#ffe14d" text-anchor="middle">TO BE CONTINUED...</text>
<text x="420" y="70" {TXT} font-size="16" fill="#fff" text-anchor="middle">as soon as the tests pass. So, next season.</text>{cat}</g>
<rect x="2.500" y="2.500" width="835" height="135" rx="16" fill="none" stroke="{INK}" stroke-width="5"/>"""
    save("footer.svg", 840, 140, "To be continued, as soon as the tests pass", css, body)


banner()
episode(1, "awards", "THE MAIN CHARACTER ARC", "Awards. I'm being very humble about them.", "trophy", "#ffb52e", "#ff6b3d")
episode(2, "freshbus", "THE BUS ARC", "FreshBus internship. Yes, actual buses.", "bus", "#4fd6c8", "#3f8cff")
episode(3, "hackathons", "THE TOURNAMENT ARC", "Hackathons. Sleep is a side quest.", "swords", "#ff7eb0", "#a55cff")
episode(4, "tech", "SPECIAL ATTACKS", "Tech stack. I shout the names while typing.", "scroll", "#9be564", "#2fc6a0")
episode(5, "power", "POWER LEVEL CHECK", "Competitive programming, my cardio.", "bolt", "#c39bff", "#ff6fae")
power()
footer()
print(*sorted(f"{p.name} {p.stat().st_size//1024}KB" for p in OUT.glob("*.svg")), sep="\n")
