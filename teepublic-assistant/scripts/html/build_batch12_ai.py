"""Batch 12 AI-base designs: book tree + winter garden, with hand-made additions."""
import sys, math
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import build_batch12  # sets output dir + fonts
import build_batch11 as b
from build_batch11 import CREAM, RED, GREEN, GOLD, PINE
from build_x5b import note, arrow
HALO = f"""<filter id="halo" x="-5%" y="-5%" width="110%" height="110%"><feMorphology in="SourceAlpha" operator="dilate" radius="6" result="d"/>
<feFlood flood-color="{CREAM}"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""
def sparkle(x, y, s, c=CREAM):
    return f'<path d="M{x} {y-s} Q{x+s*.18} {y-s*.18} {x+s} {y} Q{x+s*.18} {y+s*.18} {x} {y+s} Q{x-s*.18} {y+s*.18} {x-s} {y} Q{x-s*.18} {y-s*.18} {x} {y-s} Z" fill="{c}"/>'
def flake(x, y, s, op=.9):
    arms = "".join(f'<g transform="rotate({k*60} {x} {y})"><path d="M{x} {y} L{x} {y-s} M{x} {y-s*.6} l{-s*.25} {-s*.25} M{x} {y-s*.6} l{s*.25} {-s*.25}"/></g>' for k in range(6))
    return f'<g stroke="{CREAM}" stroke-width="{max(2.5, s/7):.1f}" stroke-linecap="round" fill="none" opacity="{op}">{arms}</g>'

# ---- y1 book tree ----
BW, BH = 468, 468 * 2242 / 1380
bx, by = 216, 222
s1 = f"""<defs>{HALO}</defs>
<text x="450" y="86" font-family="Bowlby" font-size="52" fill="{GOLD}" text-anchor="middle" letter-spacing="14">DECK THE</text>
<text x="450" y="198" font-family="FrauncesI" font-size="132" fill="{CREAM}" text-anchor="middle">Shelves</text>
<image href="../art/books-12.png" x="{bx}" y="{by}" width="{BW}" height="{BH:.0f}" filter="url(#halo)"/>
{sparkle(410, 240, 18)}{sparkle(500, 226, 12)}{sparkle(380, 300, 9, GOLD)}{sparkle(530, 290, 10, GOLD)}
<path d="M660 700 Q700 712 730 742" stroke="{CREAM}" stroke-width="3" fill="none"/>
<g transform="rotate(14 770 790)"><path d="M720 742 L820 742 L840 772 L840 850 L700 850 L700 772 Z" fill="{RED}" stroke="{CREAM}" stroke-width="5" stroke-linejoin="round"/>
<circle cx="770" cy="764" r="8" fill="none" stroke="{CREAM}" stroke-width="4"/>
<text x="770" y="826" font-family="Brush" font-size="40" fill="{CREAM}" text-anchor="middle">TBR: 47</text></g>
{note(128, 560, "currently", 36, -6)}{note(128, 600, "reading:", 36, -6)}{note(128, 648, "all of them", 38, -6)}
{arrow("M120 676 Q120 820 262 900", (262, 900), 30)}
<text x="450" y="1062" font-family="Rubik" font-size="21" fill="{CREAM}" text-anchor="middle" letter-spacing="3">MY TO-BE-READ PILE, FESTIVELY ARRANGED</text>"""

# ---- y2 winter garden ----
GW, GH = 820, 820 * 1816 / 2562
gx, gy = 40, 250
flakes = "".join(flake(x, y, s) for x, y, s in ((90, 150, 18), (180, 215, 11), (300, 165, 14), (560, 150, 10), (820, 120, 16), (860, 260, 10), (60, 300, 9), (740, 230, 12)))
s2 = f"""<defs>{HALO}</defs>
<text x="450" y="92" font-family="Rubik" font-size="28" fill="{GOLD}" text-anchor="middle" letter-spacing="6">THE GARDEN IS RESTING</text>
{flakes}
<image href="../art/garden-12.png" x="{gx}" y="{gy}" width="{GW}" height="{GH:.0f}" filter="url(#halo)"/>
{note(560, 214, "next year: MORE tomatoes", 38, -3)}
{arrow("M480 232 Q440 262 448 318", (448, 318), 95)}
<text x="450" y="962" font-family="Bowlby" font-size="118" fill="{CREAM}" text-anchor="middle" letter-spacing="6">DORMANT,</text>
<text x="450" y="1062" font-family="FrauncesI" font-size="96" fill="{GOLD}" text-anchor="middle">not done.</text>"""

b.page("y1-deck-the-shelves", s1)
b.page("y2-dormant-not-done", s2)
