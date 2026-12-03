"""Batch 10 (3 Dec 2026): five ideas from the past month on Reddit (research/reddit-findings.md).
Styles: clothing care label, school staff ID badge, weather-app forecast, vintage holiday sticker, birthday bunting.
Usage: python scripts/make_batch10.py batch-10
"""
import math, sys
from pathlib import Path
from fontTools.ttLib import TTFont
sys.path.insert(0, str(Path(__file__).parent / "kit"))
from design_kit import font, star, sparkle, svg, render, on_color, W, H
from fx import warp, p, outlined, heart
from motifs import frenchie, cloud, bolt, at
sys.path.insert(0, str(Path(__file__).parent))
from make_batch2 import cat_head

INTER_B = TTFont("/usr/share/fonts/opentype/inter/Inter-Bold.otf")
INTER_SB = TTFont("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf")
INTER_R = TTFont("/usr/share/fonts/opentype/inter/Inter-Regular.otf")
SHRIK, PAC, GRAD, ANTON, CAVEAT, BEBAS, ELITE = (font("shrikhand-latin-400-normal"), font("pacifico-latin-400-normal"), font("graduate-latin-400-normal"),
    font("anton-latin-400-normal"), font("caveat-latin-700-normal"), font("bebas-neue-latin-400-normal"), font("special-elite-latin-400-normal"))
CREAM, INK, RED, GREEN, GOLD = "#F6F1E7", "#26221F", "#D7263D", "#1F8A4C", "#F2B134"

# 1 knitting: clothing care label
def d1():
    o = []
    x0, y0, w, h = 900, 350, 2700, 4800
    o.append(f'<path d="M{x0} {y0} h{w} v{h-250} l-{w/2} 250 l-{w/2} -250 Z" fill="{CREAM}"/>')
    o.append(f'<rect x="{x0+90}" y="{y0+90}" width="{w-180}" height="{h-420}" fill="none" stroke="{INK}" stroke-width="12" stroke-dasharray="40 26"/>')
    o.append(p(warp(2250, y0 + 520, "HANDMADE", 300, 2200, ANTON, track=80), INK))
    o.append(p(warp(2250, y0 + 760, "100% WOOL · 100% LOVE · 300 HOURS", 110, 2300, INTER_SB, track=30), INK))
    o.append(f'<line x1="{x0+250}" y1="{y0+900}" x2="{x0+w-250}" y2="{y0+900}" stroke="{INK}" stroke-width="10"/>')
    # care symbols row
    sy = y0 + 1250; xs = [x0 + 520 + i * 560 for i in range(4)]
    o.append(f'<path d="M{xs[0]-170} {sy-120} l40 220 h260 l40 -220 M{xs[0]-150} {sy-60} q40 -30 80 0 q40 30 80 0 q40 -30 80 0" stroke="{INK}" stroke-width="24" fill="none" stroke-linejoin="round"/>')
    o.append(f'<polygon points="{xs[1]-170},{sy+100} {xs[1]},{sy-140} {xs[1]+170},{sy+100}" fill="none" stroke="{INK}" stroke-width="24" stroke-linejoin="round"/><path d="M{xs[1]-150} {sy-120} L{xs[1]+150} {sy+120} M{xs[1]+150} {sy-120} L{xs[1]-150} {sy+120}" stroke="{INK}" stroke-width="24"/>')
    o.append(f'<path d="M{xs[2]-170} {sy+80} h340 l-40 -160 h-200 q-80 0 -100 160 Z" fill="none" stroke="{INK}" stroke-width="24" stroke-linejoin="round"/><circle cx="{xs[2]+20}" cy="{sy+10}" r="22" fill="{INK}"/>')
    o.append(f'<rect x="{xs[3]-160}" y="{sy-140}" width="320" height="260" rx="20" fill="none" stroke="{INK}" stroke-width="24"/>' + heart(xs[3], sy - 10, 0.75, RED))
    o.append(p(warp(2250, y0 + 1820, "CARE INSTRUCTIONS", 140, 2000, INTER_B, track=60), INK))
    lines = [("Hand wash only.", INK), ("Do not tumble dry.", INK), ("Do not knit for a boyfriend.", RED), ("Risk of breakup: high.", RED)]
    for i, (t, c) in enumerate(lines):
        o.append(p(warp(2250, y0 + 2180 + i * 300, t, 130, 2250, ELITE, track=0), c))
    o.append(p(warp(2250, y0 + 3650, "knit it anyway", 360, 2200, CAVEAT), RED))
    o.append(f'<line x1="{x0+250}" y1="{y0+3850}" x2="{x0+w-250}" y2="{y0+3850}" stroke="{INK}" stroke-width="10"/>')
    o.append(p(warp(2250, y0 + 4150, "BOYFRIEND SWEATER CURSE", 140, 2100, INTER_B, track=50), INK))
    o.append(p(warp(2250, y0 + 4350, "SIZE: ONE BREAKUP FITS ALL", 100, 1900, INTER_SB, track=40), INK))
    return svg(*o)

# 2 teachers: staff ID badge
def d2():
    navy, teal = "#1F3A5F", "#2A9D8F"
    o = [f'<path d="M1900 0 L2100 900 M2600 0 L2400 900" stroke="{teal}" stroke-width="120"/>',
         f'<rect x="2080" y="820" width="340" height="230" rx="40" fill="#B8BEC4"/>']
    x0, y0, w, h = 850, 1000, 2800, 4200
    o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="120" fill="#FFFFFF"/>')
    o.append(f'<path d="M{x0} {y0+120} a120 120 0 0 1 120 -120 h{w-240} a120 120 0 0 1 120 120 v600 h-{w} Z" fill="{navy}"/>')
    o.append(f'<rect x="{2250-220}" y="{y0+90}" width="440" height="80" rx="40" fill="#FFFFFF"/>')
    o.append(p(warp(2250, y0 + 560, "STAFF", 300, 2000, ANTON, track=200), "#FFFFFF"))
    # photo silhouette
    px, py = 2250, y0 + 1500
    o.append(f'<rect x="{px-560}" y="{py-560}" width="1120" height="1240" rx="40" fill="#E6EEF5"/>')
    o.append(f'<circle cx="{px}" cy="{py-90}" r="260" fill="#9FB3C8"/><path d="M{px-470} {py+680} q0 -480 470 -480 q470 0 470 480 Z" fill="#9FB3C8"/>')
    o.append(f'<path d="M{px-150} {py-140} h300" stroke="{INK}" stroke-width="0"/>')
    rows = [("NAME", "Teacher"), ("SUBJECT", "Everything"), ("ALIVE IN 2016", "YES")]
    for i, (k, v) in enumerate(rows):
        y = y0 + 2620 + i * 380
        o.append(p(warp(x0 + 500, y, k, 90, 900, INTER_SB, track=40), "#7A8794"))
        o.append(p(warp(x0 + 1900, y, v, 170 if i < 2 else 220, 1300, INTER_B, track=10), navy if i < 2 else RED))
        o.append(f'<line x1="{x0+150}" y1="{y+110}" x2="{x0+w-150}" y2="{y+110}" stroke="#E1E6EB" stroke-width="10"/>')
    o.append(p(warp(2250, y0 + h - 230, "yes, I was alive in 2016.", 160, 2200, INTER_R), "#7A8794"))
    for k in range(18):
        o.append(f'<rect x="{x0+600+k*90}" y="{y0+h-180}" width="{30 if k%3 else 50}" height="0" fill="{INK}"/>')
    return svg(*o)

# 3 nurses: weather-app holiday census forecast
def d3():
    top, bot = "#2B3A67", "#4F5D95"
    o = [f'<linearGradient id="wg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>']
    x0, y0, w, h = 700, 500, 3100, 4300
    o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="160" fill="url(#wg)"/>')
    o.append(p(warp(2250, y0 + 300, "MY UNIT", 130, 1500, INTER_SB, track=40), "#C9D3EA"))
    o.append(p(warp(2250, y0 + 1060, "100%", 560, 2400, INTER_B), "#FFFFFF"))
    o.append(p(warp(2250, y0 + 1250, "census · holiday season", 130, 2400, INTER_R), "#C9D3EA"))
    o.append(at(2250, y0 + 1750, cloud(1.3, "#AFC0DE") + at(-30, 270, bolt(1.2))))
    # alert banner
    o.append(f'<rect x="{x0+180}" y="{y0+2350}" width="{w-360}" height="420" rx="60" fill="#D7263D"/>')
    o.append(p(warp(2250, y0 + 2530, "ALERT: BRACE YOURSELF", 140, 2400, INTER_B, track=30), "#FFFFFF"))
    o.append(p(warp(2250, y0 + 2690, "Holiday admissions incoming. Hydrate. Pee if possible.", 85, 2500, INTER_R), "#FFE3E3"))
    days = [("Thanksgiving", "STORMY"), ("Dec 24", "STORMY"), ("Dec 25", "CHAOS"), ("Dec 31", "FIREWORKS")]
    for i, (d, c) in enumerate(days):
        y = y0 + 3050 + i * 300
        o.append(p(warp(x0 + 750, y + 60, d, 120, 1100, INTER_SB), "#FFFFFF"))
        o.append(at(2250, y, cloud(0.28, "#AFC0DE") + at(0, 60, bolt(0.3))))
        o.append(p(warp(x0 + w - 650, y + 60, c, 110, 900, INTER_B, track=30), GOLD))
    o.append(p(warp(2250, 5250, "HOLIDAY CENSUS FORECAST", 200, 3600, GRAD, track=50), CREAM))
    return svg(*o)

# 4 cats: cat jumper season (vintage holiday sticker)
def d4():
    o = [f'<circle cx="2250" cy="2700" r="1800" fill="#1F5E47"/>', f'<circle cx="2250" cy="2700" r="1700" fill="none" stroke="{CREAM}" stroke-width="22" stroke-dasharray="50 30"/>']
    # sweater body
    o.append(f'<path d="M1350 4300 L1450 3000 Q1500 2750 1800 2700 L2700 2700 Q3000 2750 3050 3000 L3150 4300 Z" fill="{RED}"/>')
    o.append(f'<path d="M1450 3000 L1050 3700 L1350 3850 L1600 3300 Z M3050 3000 L3450 3700 L3150 3850 L2900 3300 Z" fill="{RED}"/>')
    for y in (3150, 3650):
        o.append("".join(f'<polygon points="{x},{y} {x+60},{y-80} {x+120},{y}" fill="{CREAM}"/>' for x in range(1480, 3000, 130)))
    for i, x in enumerate(range(1650, 2900, 300)):
        o.append(f'<path d="M{x} 3330 l60 70 l-60 70 l-60 -70 Z" fill="{GREEN if i%2 else CREAM}"/>')
    o.append(f'<rect x="1350" y="4150" width="1800" height="150" fill="#A81C2E"/>')
    for x in range(1380, 3150, 70):
        o.append(f'<line x1="{x}" y1="4160" x2="{x}" y2="4290" stroke="#8E1626" stroke-width="18"/>')
    o.append(f'<path d="M1800 2700 Q2250 2900 2700 2700 L2700 2800 Q2250 3000 1800 2800 Z" fill="#A81C2E"/>')
    o.append(at(2250, 2380, cat_head(0, 0, 1.75)))
    o.append(f'<path d="M2050 2420 q200 120 400 0" stroke="#000" stroke-width="0"/>')
    d = warp(2250, 1150, "CAT JUMPER", 600, 3600, SHRIK, yfn=lambda u: -160 * (1 - (2*u - 1)**2), track=10)
    o.append(outlined(d, CREAM, ("#1A1A1A", 60)))
    d2 = warp(2250, 5150, "SEASON", 560, 2800, SHRIK, yfn=lambda u: 130 * (1 - (2*u - 1)**2), track=40)
    o.append(outlined(d2, GOLD, ("#1A1A1A", 60)))
    for x, y in ((700, 1800), (3800, 1800), (650, 3700), (3850, 3700)):
        o.append(sparkle(x, y, 120, CREAM))
    return svg(*o)

# 5 frenchies: we count the half years (birthday bunting)
def d5():
    o = []
    flags = ["#F28CB1", "#4CC9F0", "#F2B134", "#9ED8A5", "#B79CED"]
    pts = [(300 + i * 390, 700 + 140 * math.sin(math.pi * i / 10)) for i in range(11)]
    o.append('<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + f'" stroke="{CREAM}" stroke-width="16" fill="none"/>')
    for i in range(10):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        o.append(f'<polygon points="{x1+20:.0f},{y1:.0f} {x2-20:.0f},{y2:.0f} {(x1+x2)/2:.0f},{(y1+y2)/2+300:.0f}" fill="{flags[i%5]}"/>')
    # senior frenchie with grey muzzle and party hat
    fr = frenchie("fawn", "party", 1.6, tongue=True)
    o.append(at(2250, 2350, fr))
    o.append(f'<ellipse cx="2250" cy="2560" rx="300" ry="170" fill="#BDB6AE" opacity="0.55"/>')
    # cake
    o.append(f'<rect x="1550" y="3350" width="1400" height="650" rx="60" fill="#F7C6D0"/><rect x="1550" y="3350" width="1400" height="160" rx="60" fill="#FFFFFF"/>')
    for x in range(1600, 2950, 120):
        o.append(f'<circle cx="{x}" cy="3520" r="50" fill="#FFFFFF"/>')
    o.append(f'<rect x="1450" y="3980" width="1600" height="80" rx="40" fill="#D9D2C3"/>')
    for x in (2100, 2400):
        o.append(f'<rect x="{x-30}" y="3080" width="60" height="280" rx="20" fill="#4CC9F0"/><path d="M{x} 3060 q-60 -90 0 -170 q60 80 0 170 Z" fill="{GOLD}"/>')
    o.append(p(warp(2250, 3880, "14½", 300, 900, SHRIK), RED))
    o.append(p(warp(2250, 4700, "We Count the", 420, 3200, PAC), CREAM))
    o.append(p(warp(2250, 5250, "HALF YEARS", 480, 3600, ANTON, track=60), GOLD))
    return svg(*o)

DESIGNS = {"r1-boyfriend-sweater-care-label": d1, "r2-alive-in-2016-teacher-badge": d2, "r3-holiday-census-forecast-nurse": d3,
           "r4-cat-jumper-season": d4, "r5-frenchie-we-count-the-half-years": d5}

if __name__ == "__main__":
    out = Path(sys.argv[1])
    for slug, fn in DESIGNS.items():
        dd = out / slug; dd.mkdir(parents=True, exist_ok=True)
        s = fn(); (dd / "design.svg").write_text(s)
        img = render(s); img.save(dd / "design.png"); on_color(img).save(dd / "preview-on-black.png"); print(slug)
