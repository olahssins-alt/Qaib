"""Batch 13 AI-base designs: Fire Goat 2027 + hibernating bear, with hand-made additions."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import build_batch13  # output dir batch-13 + fonts
import build_batch11 as b
from build_batch11 import CREAM, RED, GOLD, PINE
from build_batch12_ai import HALO, flake
TEAL = "#2c7a7b"

def flame(x, y, s, c=GOLD):
    return f'<path d="M{x} {y} q{-s*.5} {-s*.5} 0 {-s} q{s*.1} {s*.35} {s*.32} {s*.42} q{s*.12} {-s*.32} {s*.02} {-s*.62} q{s*.6} {s*.45} {s*.12} {s*1.2} Z" fill="{c}" stroke="{PINE}" stroke-width="4" stroke-linejoin="round"/>'

GW, GH = 820, 820 * 2116 / 2865
s2 = f"""<defs>{HALO}</defs>
<text x="450" y="92" font-family="Rubik" font-size="32" fill="{GOLD}" text-anchor="middle" letter-spacing="10">YEAR OF THE</text>
<g font-family="Fraunces" font-size="134" text-anchor="middle"><text x="458" y="222" fill="{RED}">FIRE GOAT</text><text x="450" y="214" fill="{CREAM}">FIRE GOAT</text></g>
<image href="../art/goat-13.png" x="40" y="250" width="{GW}" height="{GH:.0f}" filter="url(#halo)"/>
{flame(110, 760, 54)}{flame(160, 790, 38, RED)}{flame(770, 790, 46)}{flame(820, 760, 34, RED)}
<g transform="rotate(-4 450 960)"><rect x="350" y="872" width="200" height="176" rx="18" fill="{RED}" stroke="{CREAM}" stroke-width="8"/>
<rect x="366" y="888" width="168" height="144" rx="10" fill="none" stroke="{CREAM}" stroke-width="3"/>
<text x="450" y="984" font-family="Alfa" font-size="56" fill="{CREAM}" text-anchor="middle">2027</text></g>
<text x="210" y="980" font-family="Rubik" font-size="22" fill="{GOLD}" text-anchor="middle" letter-spacing="4">LUNAR</text>
<text x="210" y="1012" font-family="Rubik" font-size="22" fill="{GOLD}" text-anchor="middle" letter-spacing="4">NEW YEAR</text>
<text x="690" y="980" font-family="Rubik" font-size="22" fill="{GOLD}" text-anchor="middle" letter-spacing="4">FEB 6</text>
<text x="690" y="1012" font-family="Rubik" font-size="22" fill="{GOLD}" text-anchor="middle" letter-spacing="4">2027</text>"""

BW, BH = 860, 860 * 2005 / 3523
by = 300
sign = f"""<path d="M360 {by+40} L300 {by+120} M540 {by+40} L600 {by+120}" stroke="{CREAM}" stroke-width="5"/>
<circle cx="360" cy="{by+40}" r="8" fill="{GOLD}" stroke="{PINE}" stroke-width="3"/><circle cx="540" cy="{by+40}" r="8" fill="{GOLD}" stroke="{PINE}" stroke-width="3"/>
<g transform="rotate(-3 450 {by+150})"><rect x="250" y="{by+110}" width="400" height="84" rx="10" fill="#9a6a43" stroke="{PINE}" stroke-width="6"/>
<path d="M262 {by+138} L638 {by+134} M262 {by+168} L638 {by+170}" stroke="#7a4f2f" stroke-width="3"/>
<text x="450" y="{by+166}" font-family="Bowlby" font-size="34" fill="{CREAM}" text-anchor="middle" letter-spacing="2">DO NOT DISTURB</text></g>"""
flakes = "".join(flake(x, y, s, .85) for x, y, s in ((90, 230, 16), (820, 250, 18), (160, 300, 10), (740, 190, 11), (70, 120, 10), (840, 110, 12)))
s3 = f"""<defs>{HALO}</defs>
<text x="450" y="96" font-family="Rubik" font-size="30" fill="{GOLD}" text-anchor="middle" letter-spacing="8">AUTO-REPLY:</text>
<text x="450" y="196" font-family="Bowlby" font-size="90" fill="{CREAM}" text-anchor="middle" letter-spacing="4">OUT OF OFFICE</text>
{flakes}
<image href="../art/bear-13.png" x="20" y="{by}" width="{BW}" height="{BH:.0f}" filter="url(#halo)"/>
{sign}
<text x="450" y="930" font-family="Pac" font-size="96" fill="{CREAM}" text-anchor="middle" transform="rotate(-3 450 920)">back in spring</text>
<text x="450" y="1030" font-family="Rubik" font-size="21" fill="{GOLD}" text-anchor="middle" letter-spacing="3">REPLIES MAY BE DELAYED UNTIL MARCH</text>"""

b.page("z2-fire-goat-2027", s2)
b.page("z3-out-of-office-hibernating", s3)
