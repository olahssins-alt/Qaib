"""Batch 12 hand-made designs (mint, movie bingo, dad wish list receipt)."""
import sys, math, random
from pathlib import Path
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import build_batch11 as b
b.OUT = Path(__file__).resolve().parents[2] / "html-designs/batch-12"
b.BASE = b.BASE.replace("<style>", "<style>@font-face{font-family:Elite;src:url(../../fonts/special-elite-latin-400-normal.woff)}", 1)
from build_batch11 import CREAM, RED, GREEN, GOLD, PINE
MINT, MINT_D = "#7fd1a0", "#2f8f5b"

def leaf(x, y, ang, L=70, Wd=34, fill=MINT, vein=MINT_D):
    pts = []
    for i in range(0, 41):
        t = i / 40 * math.pi
        r = 1 + (0.09 if i % 4 == 2 else 0)  # serrated edge
        pts.append((L / 2 - L / 2 * math.cos(t), Wd / 2 * math.sin(t) * r * (1 - 0.35 * (i / 40))))
    pts += [(px, -py) for px, py in reversed(pts)]
    d = "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts) + "Z"
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})"><path d="{d}" fill="{fill}" stroke="{PINE}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M4 0 L{L-8} 0 M{L*.3} 0 l10 -8 M{L*.5} 0 l9 -7 M{L*.3} 0 l10 8 M{L*.5} 0 l9 7" stroke="{vein}" stroke-width="3" fill="none" stroke-linecap="round"/></g>')

def mint():
    cx, cy, R = 450, 450, 200
    s = []
    for side in (-1, 1):
        a0 = 100 if side == 1 else 80
        pts = [math.radians(a0 + side * k * 13) for k in range(0, 15)]
        stem = " L".join(f"{cx+R*math.cos(a):.1f} {cy+R*math.sin(a):.1f}" for a in pts)
        s.append(f'<path d="M{stem}" fill="none" stroke="{PINE}" stroke-width="10" stroke-linecap="round"/><path d="M{stem}" fill="none" stroke="{MINT_D}" stroke-width="5" stroke-linecap="round"/>')
        for k, a in enumerate(pts[1:], 1):
            px, py = cx + R * math.cos(a), cy + R * math.sin(a)
            tang = math.degrees(a) + (90 if side == 1 else -90)
            s.append(leaf(px, py, tang + 140 * (1 if side == 1 else -1) * (-1) ** 0 - (0 if side == 1 else 0) + (35 if k % 2 else -35) * side, 58, 30))
    # center sprig
    s.append(f'<path d="M450 600 Q446 470 452 330" stroke="{PINE}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M450 600 Q446 470 452 330" stroke="{MINT_D}" stroke-width="7" fill="none"/>')
    for y, L in ((560, 96), (490, 88), (420, 76), (360, 60)):
        s.append(leaf(450, y, -150, L, L * .5)); s.append(leaf(450, y, -30, L, L * .5))
    s.append(leaf(452, 336, -90, 54, 28, "#9fe0b8"))
    return "".join(s)

s_mint = f"""<text x="450" y="110" font-family="Rubik" font-size="28" fill="{GOLD}" text-anchor="middle" letter-spacing="5">ZONE 3B HAS FALLEN</text>
<text x="450" y="152" font-family="Rubik" font-size="18" fill="{CREAM}" text-anchor="middle" letter-spacing="6" opacity=".75">THE FROST TOOK EVERYTHING · ALMOST</text>
{mint()}
<g font-family="Fraunces" text-anchor="middle"><text x="456" y="806" font-size="150" fill="{PINE}">THE MINT</text>
<text x="450" y="800" font-size="150" fill="{MINT}" stroke="{PINE}" stroke-width="3">THE MINT</text></g>
<text x="450" y="912" font-family="Bowlby" font-size="104" fill="{CREAM}" text-anchor="middle" letter-spacing="8">SURVIVES</text>
<text x="450" y="1010" font-family="DMI" font-size="60" fill="{GOLD}" text-anchor="middle">it always does.</text>"""

# ---------- bingo ----------
cells = ["BIG CITY JOB", "FLANNEL SHIRT", "FAMILY BAKERY", "SNOW ON CUE",
         "THE EX SHOWS UP", "TREE FARM", "COCOA WALK", "FESTIVAL TO SAVE",
         "FREE", "ALMOST KISS", "TINY DOG", "SANTA? MAYBE",
         "SNOWBALL FIGHT", "BUSINESS DEAL", "UGLY SWEATER", "KISS IN SNOW"]
daub = {0, 5, 8, 10, 15, 3, 13}
win = [0, 5, 10, 15]
g, dl, tl = [], [], []
X0, Y0, C = 110, 300, 170
for i, t in enumerate(cells):
    r, c = divmod(i, 4); x, y = X0 + c * C, Y0 + r * C
    g.append(f'<rect x="{x+6}" y="{y+6}" width="{C-12}" height="{C-12}" rx="14" fill="{CREAM}" stroke="{PINE}" stroke-width="5"/>')
    if t == "FREE":
        g.append(f'<path d="M{x+C/2} {y+34} l16 33 l36 5 l-26 25 l6 36 l-32 -17 l-32 17 l6 -36 l-26 -25 l36 -5 Z" fill="{GOLD}" stroke="{PINE}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<text x="{x+C/2}" y="{y+C-22}" font-family="Bowlby" font-size="22" fill="{PINE}" text-anchor="middle">FREE</text>')
        continue
    words = t.split(" ")
    lines = [" ".join(words[:len(words) // 2 + len(words) % 2]), " ".join(words[len(words) // 2 + len(words) % 2:])] if len(words) > 1 else [t]
    lines = [l for l in lines if l]
    for k, l in enumerate(lines):
        yy = y + C / 2 + 10 + (k - (len(lines) - 1) / 2) * 34
        tl.append(f'<text x="{x+C/2}" y="{yy}" font-family="Lilita" font-size="{28 if len(l) < 9 else 25}" fill="{PINE}" text-anchor="middle">{l}</text>')
    if i in daub:
        random.seed(i)
        dl.append(f'<circle cx="{x+C/2+random.randint(-8,8)}" cy="{y+C/2+random.randint(-6,6)}" r="58" fill="{RED}" opacity=".45"/>')
ln = f'<path d="M{X0+30} {Y0+30} L{X0+4*C-30} {Y0+4*C-30}" stroke="{GOLD}" stroke-width="14" stroke-linecap="round" opacity=".75"/>'
s_bingo = f"""<g font-family="Ultra" text-anchor="middle"><text x="456" y="146" font-size="104" fill="{GREEN}">CHRISTMAS</text><text x="450" y="140" font-size="104" fill="{RED}" stroke="{CREAM}" stroke-width="4" paint-order="stroke">CHRISTMAS</text></g>
<text x="450" y="238" font-family="Bowlby" font-size="66" fill="{CREAM}" text-anchor="middle" letter-spacing="6">MOVIE BINGO</text>
<rect x="{X0-14}" y="{Y0-14}" width="{4*C+28}" height="{4*C+28}" rx="26" fill="{GREEN}" stroke="{CREAM}" stroke-width="6"/>
{''.join(g)}{''.join(dl)}{ln}{''.join(tl)}
<text x="450" y="1060" font-family="DMI" font-size="54" fill="{GOLD}" text-anchor="middle">same plot. every year. zero regrets.</text>"""

# ---------- receipt ----------
items = [("GOOD WOOL SOCKS", "1"), ("A NAP, UNINTERRUPTED", "1"), ("THERMOSTAT, LEFT ALONE", "1"),
         ("NOBODY IN MY GARAGE", "1"), ("PEACE AND QUIET", "∞"), ("&quot;NOTHING&quot; (I MEAN IT)", "1")]
rows = []
for k, (t, q) in enumerate(items):
    y = 470 + k * 62
    rows.append(f'<text x="170" y="{y}" font-family="Elite" font-size="34" fill="#2a2a2a">{t}</text>'
                f'<text x="730" y="{y}" font-family="Elite" font-size="34" fill="#2a2a2a" text-anchor="end">{q}</text>'
                f'<line x1="170" y1="{y+16}" x2="730" y2="{y+16}" stroke="#2a2a2a" stroke-width="2" stroke-dasharray="3 7" opacity=".5"/>')
zig = " ".join(f"L{770-i*20} {1000 + (14 if i % 2 else 0)}" for i in range(33))
bars = "".join(f'<rect x="{240+i*11}" y="910" width="{[3,6,2,5,3,7,2,4][i%8]}" height="60" fill="#2a2a2a"/>' for i in range(22))
s_receipt = f"""<g transform="rotate(-3 450 560)">
<path d="M130 70 L770 70 L770 1000 {zig} Z" fill="{CREAM}"/>
<path d="M130 70 L770 70" stroke="#d9cbb0" stroke-width="6"/>
<text x="450" y="160" font-family="Bowlby" font-size="50" fill="{RED}" text-anchor="middle" letter-spacing="1">DAD'S CHRISTMAS</text>
<text x="450" y="236" font-family="Bowlby" font-size="76" fill="{PINE}" text-anchor="middle" letter-spacing="4">WISH LIST</text>
<text x="450" y="290" font-family="Elite" font-size="26" fill="#2a2a2a" text-anchor="middle">ORDER #1225 · NO GIFT RECEIPT NEEDED</text>
<line x1="170" y1="320" x2="730" y2="320" stroke="#2a2a2a" stroke-width="3" stroke-dasharray="10 8"/>
<text x="170" y="380" font-family="Elite" font-size="26" fill="#2a2a2a">ITEM</text><text x="730" y="380" font-family="Elite" font-size="26" fill="#2a2a2a" text-anchor="end">QTY</text>
{''.join(rows)}
<line x1="170" y1="822" x2="730" y2="822" stroke="#2a2a2a" stroke-width="3" stroke-dasharray="10 8"/>
<text x="170" y="876" font-family="Elite" font-size="40" fill="#2a2a2a">TOTAL</text><text x="730" y="876" font-family="Elite" font-size="40" fill="{RED}" text-anchor="end">$0.00</text>
{bars}
<g transform="rotate(-6 630 945)"><rect x="512" y="904" width="236" height="84" rx="12" fill="none" stroke="{RED}" stroke-width="7" opacity=".85"/>
<text x="630" y="960" font-family="Bowlby" font-size="36" fill="{RED}" text-anchor="middle" opacity=".85" letter-spacing="2">APPROVED</text></g>
</g>"""

if __name__ == "__main__":
    want = sys.argv[1:] or ["3", "4", "5"]
    for k, (n, s) in {"3": ("y3-the-mint-survives", s_mint), "4": ("y4-christmas-movie-bingo", s_bingo), "5": ("y5-dad-wish-list-receipt", s_receipt)}.items():
        if k in want: b.page(n, s); print("ok", n)
