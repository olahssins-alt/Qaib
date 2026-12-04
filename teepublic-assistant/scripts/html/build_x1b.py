"""x1b: AI cat base + hand-made additions (hat, medal, whiskers, outline, scoreboard, type)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_batch11 import page, dots, CREAM, RED, GREEN, GOLD, PINE, ORANGE
K = 760 / 600  # thumb (600 wide) -> canvas
def P(x, y): return 70 + x * K, 170 + y * K
hx, hy = P(268, 22)
mx, my = P(256, 205)
l1, r1 = P(206, 150), P(306, 150)
wl = "".join(f'<path d="M{P(232,96)[0]} {P(232,96)[1]+d} q-60 {d*0.4-8} -120 {d*1.2}" />' for d in (-8, 4, 16))
wr = "".join(f'<path d="M{P(282,98)[0]} {P(282,98)[1]+d} q60 {d*0.4-8} 120 {d*1.2}" />' for d in (-8, 4, 16))
svg = f"""<defs>
<filter id="halo" x="-5%" y="-5%" width="110%" height="110%"><feMorphology in="SourceAlpha" operator="dilate" radius="7" result="d"/>
<feFlood flood-color="{CREAM}"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<path id="arcT" d="M110 205 Q450 -20 790 205"/></defs>
<text font-family="Bagel" font-size="96" fill="{GOLD}" stroke="{PINE}" stroke-width="16" paint-order="stroke" stroke-linejoin="round" letter-spacing="4" text-anchor="middle"><textPath href="#arcT" startOffset="50%">UNDEFEATED</textPath></text>
<image href="../art/cat-champ.png" x="70" y="170" width="760" height="{760*2226/2310:.0f}" filter="url(#halo)"/>
<g stroke="{CREAM}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".9">{wl}{wr}</g>
<g transform="translate({hx} {hy}) rotate(14)">
 <path d="M-78 18 Q-40 -120 70 -96 Q120 -84 132 -20 L112 -8 Q98 -60 56 -62 Q10 -50 74 22 Z" fill="{RED}" stroke="{PINE}" stroke-width="6" stroke-linejoin="round"/>
 <path d="M-20 -60 Q20 -90 60 -70" stroke="#a5231b" stroke-width="10" fill="none" stroke-linecap="round"/>
 <rect x="-92" y="4" width="186" height="38" rx="19" fill="{CREAM}" stroke="{PINE}" stroke-width="6"/>
 <circle cx="124" cy="-10" r="26" fill="{CREAM}" stroke="{PINE}" stroke-width="6"/></g>
<path d="M{l1[0]} {l1[1]} L{mx-14} {my-30} M{r1[0]} {r1[1]} L{mx+14} {my-30}" stroke="{RED}" stroke-width="26" stroke-linecap="butt"/>
<path d="M{l1[0]} {l1[1]} L{mx-14} {my-30} M{r1[0]} {r1[1]} L{mx+14} {my-30}" stroke="{GREEN}" stroke-width="8"/>
<circle cx="{mx}" cy="{my+14}" r="50" fill="{GOLD}" stroke="{PINE}" stroke-width="7"/>
<circle cx="{mx}" cy="{my+14}" r="36" fill="none" stroke="#b8801c" stroke-width="4"/>
<text x="{mx}" y="{my+32}" font-family="Alfa" font-size="50" fill="{PINE}" text-anchor="middle">#1</text>
<rect x="150" y="930" width="600" height="150" rx="22" fill="{CREAM}"/>
<rect x="164" y="944" width="572" height="122" rx="14" fill="{PINE}"/>
{dots("CAT", 190, 958, 8, GOLD)}{dots("5", 350, 958, 8, RED)}
{dots("TREE", 472, 958, 8, GOLD)}{dots("0", 678, 958, 8, RED)}
<line x1="450" y1="960" x2="450" y2="1022" stroke="{CREAM}" stroke-width="3" stroke-dasharray="6 6" opacity=".6"/>
<text x="450" y="1046" font-family="Rubik" font-size="15" fill="{CREAM}" text-anchor="middle" letter-spacing="2" opacity=".85">TREE TAKEDOWN CHAMPION · 5 SEASONS</text>
"""
page("x1-cat-undefeated", svg)
