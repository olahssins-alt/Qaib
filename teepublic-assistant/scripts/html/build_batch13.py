"""Batch 13 (January) hand-made designs: 100 tally marks, gym regular patch, zero proof matchbook."""
import sys, math, random
from pathlib import Path
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import build_batch12  # fonts (Elite) + helpers
import build_batch11 as b
b.OUT = Path(__file__).resolve().parents[2] / "html-designs/batch-13"
from build_batch11 import CREAM, RED, GREEN, GOLD, PINE
NAVY = "#1d3557"

# ---------- z1: 100 tally marks ----------
random.seed(7)
def jit(v, a=3): return v + random.uniform(-a, a)
tl = []
for g in range(20):
    r, c = divmod(g, 5)
    x0, y0 = 128 + c * 132, 300 + r * 122
    col = RED if g == 19 else CREAM
    for k in range(4):
        x = x0 + k * 22
        tl.append(f'<path d="M{jit(x)} {jit(y0)} L{jit(x+2)} {jit(y0+92)}" stroke="{col}" stroke-width="{random.uniform(7,9):.1f}" stroke-linecap="round"/>')
    tl.append(f'<path d="M{jit(x0-14)} {jit(y0+70)} L{jit(x0+76)} {jit(y0+18)}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>')
star = '<path d="M770 760 l9 18 l20 3 l-15 14 l4 20 l-18 -10 l-18 10 l4 -20 l-15 -14 l20 -3 Z" fill="#f2b33d"/>'
s1 = f"""<text x="450" y="120" font-family="Bowlby" font-size="96" fill="{CREAM}" text-anchor="middle" letter-spacing="4">100 DAYS</text>
<text x="450" y="200" font-family="Rubik" font-size="34" fill="{GOLD}" text-anchor="middle" letter-spacing="8">OF SCHOOL</text>
<rect x="96" y="262" width="708" height="530" rx="18" fill="none" stroke="{CREAM}" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round" opacity=".6"/>
<g filter="url(#chalk)">{''.join(tl)}</g>{star}
<text x="450" y="890" font-family="FrauncesI" font-size="58" fill="{GOLD}" text-anchor="middle">I counted every single one.</text>
<text x="450" y="975" font-family="Brush" font-size="48" fill="{CREAM}" text-anchor="middle" transform="rotate(-3 450 975)">— your teacher, still standing</text>
<defs><filter id="chalk"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter></defs>"""

# ---------- z4: gym regular varsity patch ----------
def bar(cx, cy):
    return (f'<rect x="{cx-150}" y="{cy-7}" width="300" height="14" rx="7" fill="{CREAM}" stroke="{PINE}" stroke-width="4"/>'
            + "".join(f'<rect x="{cx+s*d-11}" y="{cy-h/2}" width="22" height="{h}" rx="6" fill="{c}" stroke="{PINE}" stroke-width="4"/>'
                      for s in (-1, 1) for d, h, c in ((104, 86, RED), (130, 64, GOLD))))
s4 = f"""<defs><path id="arcG" d="M214 520 A236 236 0 0 1 686 520"/><path id="arcB" d="M154 520 A296 296 0 0 0 746 520"/></defs>
<circle cx="450" cy="520" r="340" fill="{CREAM}"/>
<circle cx="450" cy="520" r="318" fill="{RED}"/>
<circle cx="450" cy="520" r="306" fill="none" stroke="{CREAM}" stroke-width="5" stroke-dasharray="10 10"/>
<circle cx="450" cy="520" r="212" fill="{NAVY}" stroke="{CREAM}" stroke-width="10"/>
<text font-family="Alfa" font-size="64" fill="{CREAM}" letter-spacing="5" text-anchor="middle"><textPath href="#arcG" startOffset="50%">GYM REGULAR</textPath></text>
<text font-family="Rubik" font-size="28" fill="{GOLD}" letter-spacing="5" text-anchor="middle"><textPath href="#arcB" startOffset="50%">★ NO RESOLUTION NEEDED ★</textPath></text>
<text x="450" y="452" font-family="Rubik" font-size="30" fill="{CREAM}" text-anchor="middle" letter-spacing="6">EST.</text>
<text x="450" y="520" font-family="Bowlby" font-size="56" fill="{GOLD}" text-anchor="middle" letter-spacing="2">BEFORE</text>
<text x="450" y="582" font-family="Bowlby" font-size="56" fill="{GOLD}" text-anchor="middle" letter-spacing="2">JANUARY</text>
{bar(450, 662)}
<path d="M110 900 L790 900 L760 950 L790 1000 L110 1000 L140 950 Z" fill="{GOLD}" stroke="{PINE}" stroke-width="6" stroke-linejoin="round"/>
<text x="450" y="968" font-family="Alfa" font-size="40" fill="{PINE}" text-anchor="middle" letter-spacing="1">STILL HERE IN FEBRUARY</text>"""

# ---------- z5: zero proof matchbook ----------
matches = "".join(f'<rect x="{196+i*36}" y="{140+(i%3)*8}" width="18" height="190" rx="4" fill="#e9d3a8" stroke="{PINE}" stroke-width="3"/>'
                  f'<ellipse cx="{205+i*36}" cy="{138+(i%3)*8}" rx="15" ry="20" fill="{RED}" stroke="{PINE}" stroke-width="3"/>' for i in range(14))
glass = f"""<g transform="translate(450 690) scale(.82)">
 <path d="M-110 -120 L110 -120 L14 -10 L14 110 L70 130 L-70 130 L-14 110 L-14 -10 Z" fill="none" stroke="{PINE}" stroke-width="9" stroke-linejoin="round"/>
 <path d="M-86 -96 L86 -96 L10 -18 L-10 -18 Z" fill="#f08a7a" opacity=".9"/>
 <circle cx="86" cy="-118" r="44" fill="{GOLD}" stroke="{PINE}" stroke-width="7"/><circle cx="86" cy="-118" r="32" fill="#ffd56b"/>
 {''.join(f'<path d="M86 -118 L{86+30*math.cos(math.radians(a)):.1f} {-118+30*math.sin(math.radians(a)):.1f}" stroke="{GOLD}" stroke-width="4"/>' for a in range(0,360,45))}
 <path d="M-40 -150 L-10 -60" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>
 <circle cx="-70" cy="-60" r="5" fill="#fff" opacity=".8"/><circle cx="-40" cy="-40" r="4" fill="#fff" opacity=".8"/><circle cx="40" cy="-70" r="5" fill="#fff" opacity=".8"/></g>"""
s5 = f"""<g transform="rotate(-4 450 560)">
{matches}
<rect x="160" y="300" width="580" height="700" rx="22" fill="{CREAM}" stroke="{PINE}" stroke-width="8"/>
<rect x="160" y="300" width="580" height="120" rx="22" fill="{NAVY}"/><rect x="160" y="380" width="580" height="40" fill="{NAVY}"/>
<text x="450" y="382" font-family="Rubik" font-size="40" fill="{CREAM}" text-anchor="middle" letter-spacing="8">ZERO PROOF</text>
<text x="450" y="500" font-family="Pac" font-size="86" fill="{RED}" text-anchor="middle">Social Club</text>
{glass}
<text x="450" y="830" font-family="Bowlby" font-size="28" fill="{NAVY}" text-anchor="middle" letter-spacing="2">MOCKTAILS · NO HANGOVERS</text>
<text x="450" y="880" font-family="Elite" font-size="28" fill="{PINE}" text-anchor="middle">members only · est. january</text>
<rect x="160" y="912" width="580" height="88" fill="#5b3a29"/><rect x="160" y="912" width="580" height="88" fill="url(#strike)"/>
<rect x="160" y="300" width="580" height="700" rx="22" fill="none" stroke="{PINE}" stroke-width="8"/>
</g><defs><pattern id="strike" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1.6" fill="#8a6447"/></pattern></defs>"""

if __name__ == "__main__":
    want = sys.argv[1:] or ["1", "4", "5"]
    for k, (n, s) in {"1": ("z1-100-days-tally", s1), "4": ("z4-gym-regular-before-january", s4), "5": ("z5-zero-proof-social-club", s5)}.items():
        if k in want: b.page(n, s); print("ok", n)
