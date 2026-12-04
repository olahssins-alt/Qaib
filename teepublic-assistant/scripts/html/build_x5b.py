"""x5b: AI sweater base + hand-made knitter annotations, knit progress bar and type."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_batch11 import page, CREAM, RED, GOLD, PINE
K, X0, Y0 = 780 / 700, 60, 205
def P(x, y): return X0 + x * K, Y0 + y * K
W, H = 780, 780 * 2044 / 2907
nx, ny = P(640, 45); bx, by = P(240, 245); mx, my = P(560, 400)
def note(x, y, t, size=40, rot=-4, anchor="middle"):
    return (f'<text x="{x}" y="{y}" font-family="Brush" font-size="{size}" fill="{GOLD}" stroke="#0e1a2e" stroke-width="8" paint-order="stroke" '
            f'text-anchor="{anchor}" transform="rotate({rot} {x} {y})">{t}</text>')
def arrow(d, tip, ang):
    return (f'<path d="{d}" fill="none" stroke="#0e1a2e" stroke-width="10" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{CREAM}" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 0"/>'
            f'<g transform="translate({tip[0]} {tip[1]}) rotate({ang})"><path d="M0 0 L-18 -9 M0 0 L-18 9" stroke="#0e1a2e" stroke-width="10" stroke-linecap="round"/><path d="M0 0 L-18 -9 M0 0 L-18 9" stroke="{CREAM}" stroke-width="4" stroke-linecap="round"/></g>')
pct = 0.88
svg = f"""<defs>
<filter id="halo" x="-5%" y="-5%" width="110%" height="110%"><feMorphology in="SourceAlpha" operator="dilate" radius="6" result="d"/>
<feFlood flood-color="{CREAM}"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="knitred" width="20" height="22" patternUnits="userSpaceOnUse"><rect width="20" height="22" fill="{RED}"/><path d="M2 1 Q5 15 10 21 M18 1 Q15 15 10 21" stroke="#8f1f18" stroke-width="3" fill="none"/></pattern>
<clipPath id="barc"><rect x="273" y="883" width="554" height="50" rx="25"/></clipPath></defs>
<text x="450" y="92" font-family="Alfa" font-size="62" fill="{CREAM}" text-anchor="middle" letter-spacing="1">GIFT PROGRESS REPORT</text>
<text x="450" y="146" font-family="DMI" font-size="40" fill="{GOLD}" text-anchor="middle">a handmade Christmas, started too late</text>
<image href="../art/knit-sweater.png" x="{X0}" y="{Y0}" width="{W}" height="{H:.0f}" filter="url(#halo)"/>
{note(560, 208, "sleeve #2: still on the needles", 36, -3)}
{arrow(f"M690 216 Q{nx-10} {ny-60} {nx-14} {ny-12}", (nx-14, ny-12), 80)}
{note(150, 830, "3 snowflakes (planned: 7)", 38, -5, "start")}
{arrow("M200 798 Q215 640 312 486", (312, 486), -58)}
{note(770, 846, "coffee #6", 40, 4)}
{arrow(f"M770 812 Q{mx+80} {my+120} {mx+42} {my+50}", (mx+42, my+50), -130)}
<text x="80" y="922" font-family="Lilita" font-size="42" fill="{CREAM}">STATUS</text>
<rect x="270" y="880" width="560" height="56" rx="28" fill="#0e2a20" stroke="{CREAM}" stroke-width="6"/>
<rect x="270" y="880" width="{560*pct:.0f}" height="56" fill="url(#knitred)" clip-path="url(#barc)"/>
<text x="{270+560*pct-16:.0f}" y="918" font-family="Rubik" font-size="24" fill="{CREAM}" text-anchor="end">88%</text>
<text x="450" y="1030" font-family="Pac" font-size="74" fill="{CREAM}" text-anchor="middle" transform="rotate(-3 450 1020)">please act surprised</text>
"""
svg = svg  # fonts: Brush declared below
page("x5-gift-progress-report", svg)
