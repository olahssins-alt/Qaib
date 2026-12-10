"""Batch 14 AI-base designs (ElevenLabs recraft base + hand-made type, notes, props):
groundhog shadow inspector, teacher snow day, plant resolution."""
import sys
from pathlib import Path
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import build_batch12  # fonts
import build_batch11 as b
b.OUT = Path(__file__).resolve().parents[2] / "html-designs/batch-14"
from build_batch11 import CREAM, RED, GREEN, GOLD, PINE
from build_x5b import note, arrow
from build_batch12_ai import HALO, flake
INK = "#0e1a2e"

def box(x, y, s, checked=False):
    out = (f'<path d="M{x} {y} L{x+s} {y+2} L{x+s-1} {y+s} L{x+1} {y+s-1} Z" fill="none" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'
           f'<path d="M{x} {y} L{x+s} {y+2} L{x+s-1} {y+s} L{x+1} {y+s-1} Z" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linejoin="round"/>')
    if checked:
        out += f'<path d="M{x+6} {y+s*.5} L{x+s*.4} {y+s-4} L{x+s+14} {y-14}" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    return out

# ---- w3 groundhog ----
HW, HH = 820, 820 * 1821 / 3532
rows = [("SHADOW", "six more weeks", False), ("NO SHADOW", "early spring", False), ("BACK TO BED", "", True)]
check = ""
for i, (a, c, k) in enumerate(rows):
    y = 838 + i * 78
    check += box(214, y - 40, 44, k)
    check += f'<text x="282" y="{y}" font-family="Bowlby" font-size="40" fill="{CREAM if not k else GOLD}" letter-spacing="2">{a}</text>'
    if c:
        check += f'<text x="{282 + len(a) * 34 + 14}" y="{y - 2}" font-family="Brush" font-size="34" fill="{CREAM}" opacity=".75">→ {c}</text>'
s3 = f"""<defs>{HALO}</defs>
<text x="450" y="84" font-family="Rubik" font-size="26" fill="{GOLD}" text-anchor="middle" letter-spacing="7">★ OFFICIAL · FEBRUARY 2 ★</text>
<text x="450" y="196" font-family="Bowlby" font-size="122" fill="{CREAM}" text-anchor="middle" letter-spacing="4">SHADOW</text>
<text x="450" y="290" font-family="FrauncesI" font-size="96" fill="{GOLD}" text-anchor="middle">Inspector</text>
{flake(110, 330, 16)}{flake(800, 300, 13)}{flake(60, 450, 10)}
<image href="../art/hog-14.png" x="40" y="318" width="{HW}" height="{HH:.0f}" filter="url(#halo)"/>
{note(770, 470, "suspicious.", 42, -5)}
{arrow("M790 492 Q842 560 812 660", (812, 660), 100)}
<text x="214" y="772" font-family="Rubik" font-size="22" fill="{CREAM}" letter-spacing="4" opacity=".85">TODAY'S FINDINGS:</text>
{check}"""

# ---- w4 snow day ----
BW, BH = 860, 860 * 1290 / 3728
SNOW = "".join(flake(x, y, s, .85) for x, y, s in ((80, 330, 14), (190, 300, 10), (330, 318, 12), (470, 296, 9), (610, 316, 13), (740, 300, 9), (60, 470, 10), (860, 520, 11), (130, 420, 8), (700, 380, 8)))
s4 = f"""<defs>{HALO}</defs>
<text x="450" y="92" font-family="Rubik" font-size="30" fill="{GOLD}" text-anchor="middle" letter-spacing="8">NOBODY WANTS A</text>
<text x="450" y="236" font-family="Bowlby" font-size="126" fill="{CREAM}" text-anchor="middle" letter-spacing="3">SNOW DAY</text>
{SNOW}<image href="../art/bus-14.png" x="20" y="360" width="{BW}" height="{BH:.0f}" filter="url(#halo)"/>
{note(840, 300, "me.", 50, 6)}
{arrow("M842 322 Q862 392 790 470", (790, 470), 130)}
<text x="450" y="770" font-family="FrauncesI" font-size="68" fill="{GOLD}" text-anchor="middle">more than the teacher.</text>
{note(450, 872, "checked the forecast every 4 minutes", 42, -2)}
<text x="450" y="980" font-family="Rubik" font-size="19" fill="{CREAM}" text-anchor="middle" letter-spacing="2" opacity=".9">PAJAMAS INSIDE OUT · SPOON UNDER THE PILLOW</text>"""

# ---- w5 plant resolution ----
PW, PH = 800, 800 * 2304 / 3865
s5 = f"""<defs>{HALO}</defs>
<text x="450" y="92" font-family="Rubik" font-size="30" fill="{GOLD}" text-anchor="middle" letter-spacing="8">MY 2027 RESOLUTION</text>
<text x="450" y="262" font-family="Bowlby" font-size="104" fill="{CREAM}" text-anchor="middle" letter-spacing="3">BUY FEWER</text>
<path d="M378 222 Q520 208 742 226" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/>
<path d="M378 222 Q520 208 742 226" stroke="{RED}" stroke-width="12" fill="none" stroke-linecap="round"/>
<text x="640" y="172" font-family="Brush" font-size="64" fill="{RED}" stroke="{INK}" stroke-width="9" paint-order="stroke" text-anchor="middle" transform="rotate(-6 640 172)">MORE</text>
<path d="M584 180 L570 200 M698 172 L708 196" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>
<image href="../art/plants-14.png" x="50" y="412" width="{PW}" height="{PH:.0f}" filter="url(#halo)"/>
<text x="450" y="384" font-family="Bowlby" font-size="124" fill="{CREAM}" text-anchor="middle" letter-spacing="5" stroke="{INK}" stroke-width="10" paint-order="stroke">PLANTS</text>
{note(330, 990, "the teacup one doesn't count", 40, -3)}
{arrow("M104 962 Q58 900 84 800", (84, 800), -75)}"""

b.page("w3-shadow-inspector", s3)
b.page("w4-snow-day-teacher", s4)
b.page("w5-buy-more-plants", s5)
