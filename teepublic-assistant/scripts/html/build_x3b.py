"""x3b: hand-drawn stethoscope wreath + ECG Christmas lights (no AI)."""
import sys, math
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_batch11 import page, BULBS, CREAM, RED, GREEN, GOLD, PINE
cx, cy, r = 450, 206, 96
STEEL, STEEL_D = "#b9c2c0", "#6f7b78"
leaves, berries = [], []
for k in range(14):
    a = math.radians(k * 360 / 14 + 8)
    if 60 < (k * 360 / 14 + 8) % 360 < 120: continue  # keep bottom clear for the chest piece
    x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    ang = math.degrees(a) + 90 + (25 if k % 2 else -25)
    leaves.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})"><path d="M0 0 Q4 -14 14 -10 Q18 -22 30 -14 Q38 -24 50 -12 Q56 0 50 12 Q38 24 30 14 Q18 22 14 10 Q4 14 0 0 Z" fill="{GREEN}" stroke="{PINE}" stroke-width="4" stroke-linejoin="round"/><path d="M4 0 L46 0" stroke="{PINE}" stroke-width="3"/></g>')
    if k % 2 == 0:
        for dx, dy in ((0, 0), (11, 7), (-3, 12)):
            berries.append(f'<circle cx="{x+dx-4:.1f}" cy="{y+dy-6:.1f}" r="8" fill="{RED}" stroke="{PINE}" stroke-width="3"/><circle cx="{x+dx-6:.1f}" cy="{y+dy-8:.1f}" r="2.5" fill="#fff" opacity=".7"/>')
orn = "".join(f'<g transform="translate({cx+(r+4)*math.cos(math.radians(d)):.1f} {cy+(r+4)*math.sin(math.radians(d)):.1f})"><circle r="15" fill="{c}" stroke="{PINE}" stroke-width="4"/><rect x="-5" y="-21" width="10" height="7" fill="{GOLD}" stroke="{PINE}" stroke-width="2"/><circle cx="-5" cy="-5" r="4" fill="#fff" opacity=".6"/></g>'
              for d, c in ((200, GOLD), (330, RED), (150, CREAM), (20, GOLD)))
wreath = f"""
<path d="M{cx-34} {cy-r+6} C{cx-60} {cy-r-40} {cx-90} {cy-r-50} {cx-96} {cy-r-70}" fill="none" stroke="{PINE}" stroke-width="18" stroke-linecap="round"/>
<path d="M{cx+34} {cy-r+6} C{cx+60} {cy-r-40} {cx+90} {cy-r-50} {cx+96} {cy-r-70}" fill="none" stroke="{PINE}" stroke-width="18" stroke-linecap="round"/>
<path d="M{cx-34} {cy-r+6} C{cx-60} {cy-r-40} {cx-90} {cy-r-50} {cx-96} {cy-r-70}" fill="none" stroke="{STEEL}" stroke-width="9" stroke-linecap="round"/>
<path d="M{cx+34} {cy-r+6} C{cx+60} {cy-r-40} {cx+90} {cy-r-50} {cx+96} {cy-r-70}" fill="none" stroke="{STEEL}" stroke-width="9" stroke-linecap="round"/>
<ellipse cx="{cx-98}" cy="{cy-r-78}" rx="11" ry="14" fill="{CREAM}" stroke="{PINE}" stroke-width="4"/><ellipse cx="{cx+98}" cy="{cy-r-78}" rx="11" ry="14" fill="{CREAM}" stroke="{PINE}" stroke-width="4"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{PINE}" stroke-width="30"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GREEN}" stroke-width="20"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#1f6b43" stroke-width="20" stroke-dasharray="3 9"/>
{''.join(leaves)}{''.join(berries)}{orn}
<path d="M{cx} {cy+r} L{cx} {cy+r+30}" stroke="{PINE}" stroke-width="18" stroke-linecap="round"/><path d="M{cx} {cy+r} L{cx} {cy+r+30}" stroke="{STEEL}" stroke-width="9"/>
<circle cx="{cx}" cy="{cy+r+52}" r="28" fill="{STEEL}" stroke="{PINE}" stroke-width="6"/><circle cx="{cx}" cy="{cy+r+52}" r="17" fill="{CREAM}" stroke="{STEEL_D}" stroke-width="4"/>
<circle cx="{cx-8}" cy="{cy+r+44}" r="5" fill="#fff" opacity=".8"/>
<g transform="translate({cx} {cy-r})">
 <path d="M0 0 C-30 -34 -64 -20 -58 6 C-52 30 -20 16 0 0 Z M0 0 C30 -34 64 -20 58 6 C52 30 20 16 0 0 Z" fill="{RED}" stroke="{PINE}" stroke-width="5" stroke-linejoin="round"/>
 <path d="M-6 4 L-26 52 L-12 46 L-4 60 L2 8 M6 4 L26 52 L12 46 L4 60 L-2 8" fill="{RED}" stroke="{PINE}" stroke-width="5" stroke-linejoin="round"/>
 <rect x="-12" y="-12" width="24" height="24" rx="7" fill="#b72a20" stroke="{PINE}" stroke-width="5"/></g>"""
title = f"""<g font-family="Ultra" font-size="128" text-anchor="middle">
 <text x="458" y="513" fill="{GREEN}">HOLIDAY</text><text x="452" y="507" fill="{RED}">HOLIDAY</text><text x="450" y="503" fill="{CREAM}">HOLIDAY</text></g>
<g font-family="Ultra" font-size="112" text-anchor="middle" letter-spacing="10">
 <text x="458" y="633" fill="{GREEN}">SHIFT</text><text x="452" y="627" fill="{RED}">SHIFT</text><text x="450" y="623" fill="{CREAM}">SHIFT</text></g>"""
ECG = "M40 700 L300 700 Q322 670 344 700 L380 700 L400 724 L440 560 L478 812 L506 700 L560 700 Q596 650 632 700 L860 700"
svg = f"""<defs><filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="9"/></filter></defs>
{wreath}{title}
<g transform="translate(0 120) scale(1 .78) translate(0 197)"><path d="{ECG}" fill="none" stroke="#3b5d45" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/></g>
"""
# keep bulbs unsquashed: re-place each bulb by the same vertical map y' = 120 + .78*(y+197)
import re
def remap(m):
    x, y = float(m.group(1)), float(m.group(2)); return f'translate({x} {120 + .78 * (y + 197):.1f})'
parts = BULBS.split('</g><g ')
kept, last = [], None
for i, part in enumerate(parts):
    m = re.search(r'translate\(([\d.]+) ([\d.]+)\)', part)
    x, y = float(m.group(1)), 120 + .78 * (float(m.group(2)) + 197)
    if last and math.dist(last, (x, y)) < 46: continue
    last = (x, y); kept.append(re.sub(r'translate\(([\d.]+) ([\d.]+)\)', remap, part))
bulbs = ''.join(('' if k == 0 else '<g ') + q + ('' if q.endswith('</g>') else '</g>') for k, q in enumerate(kept))
svg += bulbs + f"""
<text x="450" y="985" font-family="Lilita" font-size="58" fill="{CREAM}" text-anchor="middle" letter-spacing="1">WE WORK THE HOLIDAYS</text>
<text x="450" y="1060" font-family="DMI" font-size="62" fill="{GOLD}" text-anchor="middle">so you can have them</text>"""
page("x3-holiday-shift-lights", svg)
