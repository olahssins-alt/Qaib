"""Batch 11: five hand-built Christmas designs (pure SVG/CSS, no AI art).
Usage: python scripts/html/build_batch11.py  -> html-designs/batch-11/*.html + *.png"""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "html-designs/batch-11"
src = (ROOT / "scripts/html/build_batch10.py").read_text()
ns = {}
exec(src[src.index("FONTS = "):src.index("def page(")], ns)
EXTRA = "".join(f"@font-face{{font-family:{n};src:url(../../fonts/{f}.woff)}}" for n, f in [
    ("Ultra", "ultra-latin-400-normal"), ("Rubik", "rubik-mono-one-latin-400-normal"), ("Bowlby", "bowlby-one-sc-latin-400-normal"),
    ("Chewy", "chewy-latin-400-normal"), ("DMI", "dm-serif-display-latin-400-italic"), ("Brush", "caveat-brush-latin-400-normal"), ("Shrik", "shrikhand-latin-400-normal")])
BASE = ns["BASE"].replace("<style>", "<style>" + EXTRA, 1)
CREAM, RED, GREEN, GOLD, PINE, ORANGE = "#f6ead2", "#d8352a", "#2e8b57", "#f2b33d", "#123b2c", "#ec8a2f"

def page(name, svg):
    html = BASE.replace("%BODY%", f'<svg width="900" height="1100" viewBox="0 0 900 1100" xmlns="http://www.w3.org/2000/svg">{svg}</svg>')
    (OUT / f"{name}.html").write_text(html)
    subprocess.run([sys.executable, str(ROOT / "scripts/html/render.py"), str(OUT / f"{name}.html"), str(OUT / f"{name}.png")], check=True)

# ---------- 1. Scoreboard: CAT 5 TREE 0 ----------
G = {"C": "01110 10001 10000 10000 10000 10001 01110", "A": "01110 10001 10001 11111 10001 10001 10001",
     "T": "11111 00100 00100 00100 00100 00100 00100", "R": "11110 10001 10001 11110 10100 10010 10001",
     "E": "11111 10000 10000 11110 10000 10000 11111", "5": "11111 10000 11110 00001 00001 10001 01110",
     "0": "01110 10001 10011 10101 11001 10001 01110"}
def dots(text, x, y, c, on, off="#0b2a1f"):
    s = []
    for k, ch in enumerate(text):
        for r, row in enumerate(G[ch].split()):
            for q, b in enumerate(row):
                cx, cy = x + k * 6 * c + q * c + c / 2, y + r * c + c / 2
                s.append(f'<circle cx="{cx}" cy="{cy}" r="{c*0.4}" fill="{on if b=="1" else off}"/>')
                if b == "1": s.append(f'<circle cx="{cx-c*.12}" cy="{cy-c*.12}" r="{c*0.12}" fill="#fff" opacity=".55"/>')
    return "".join(s)
cat = f"""<g transform="translate(700 372) scale(.75) translate(-650 -340)">
 <path d="M700 318 C760 330 770 380 742 420 C725 446 745 470 770 462" fill="none" stroke="{ORANGE}" stroke-width="22" stroke-linecap="round"/>
 <path d="M716 402 l22 8 M728 382 l24 4 M740 440 l20 -6" stroke="#b85d17" stroke-width="7" stroke-linecap="round"/>
 <ellipse cx="650" cy="282" rx="66" ry="56" fill="{ORANGE}"/>
 <path d="M600 260 q20 -6 30 8 M596 290 q24 -8 36 6 M690 250 q-18 -4 -26 10 M700 282 q-22 -6 -32 8" stroke="#b85d17" stroke-width="8" fill="none" stroke-linecap="round"/>
 <circle cx="652" cy="205" r="44" fill="{ORANGE}"/>
 <path d="M614 186 L606 136 L642 166 Z M690 186 L700 136 L664 166 Z" fill="{ORANGE}"/>
 <path d="M616 178 L611 148 L634 167 Z M688 178 L694 148 L671 167 Z" fill="#f4b59a"/>
 <path d="M636 172 l4 -14 M652 168 l0 -16 M668 172 l-4 -14" stroke="#b85d17" stroke-width="6" stroke-linecap="round"/>
 <path d="M620 160 Q660 92 724 126 L716 150 Q666 136 630 176 Z" fill="{RED}"/>
 <rect x="612" y="160" width="86" height="20" rx="10" transform="rotate(-14 655 170)" fill="{CREAM}"/>
 <circle cx="728" cy="128" r="15" fill="{CREAM}"/>
 <ellipse cx="636" cy="207" rx="7" ry="9" fill="#21302a"/><ellipse cx="668" cy="207" rx="7" ry="9" fill="#21302a"/>
 <circle cx="638" cy="204" r="2.5" fill="#fff"/><circle cx="670" cy="204" r="2.5" fill="#fff"/>
 <path d="M646 222 l6 6 l6 -6 Z" fill="#c4545a"/>
 <path d="M652 228 q-8 10 -16 4 M652 228 q8 10 16 4" stroke="#21302a" stroke-width="3" fill="none" stroke-linecap="round"/>
 <path d="M606 218 l-34 -6 M606 228 l-34 4 M698 218 l34 -6 M698 228 l34 4" stroke="{CREAM}" stroke-width="2.5" stroke-linecap="round"/>
 <ellipse cx="612" cy="332" rx="22" ry="12" fill="{ORANGE}"/><ellipse cx="672" cy="334" rx="22" ry="12" fill="{ORANGE}"/>
</g>"""
tree = """<g transform="translate(250 330) rotate(-78)">
 <rect x="-8" y="0" width="16" height="26" fill="#7a4a24"/>
 <path d="M0 -120 L44 -40 L24 -40 L56 10 L-56 10 L-24 -40 L-44 -40 Z" fill="#2e8b57"/>
 <circle cx="-18" cy="-20" r="7" fill="#f2b33d"/><circle cx="20" cy="-6" r="7" fill="#d8352a"/><circle cx="4" cy="-62" r="6" fill="#f6ead2"/>
 <path d="M0 -132 l5 10 l11 1 l-8 7 l3 11 l-11 -6 l-11 6 l3 -11 l-8 -7 l11 -1 Z" fill="#f2b33d"/></g>
 <circle cx="330" cy="318" r="9" fill="#d8352a"/><path d="M342 322 l10 -4 M338 330 l8 6" stroke="#d8352a" stroke-width="4" stroke-linecap="round"/>"""
s1 = f"""<defs><path id="arc1" d="M120 210 Q450 -40 780 210"/></defs>
<text font-family="Alfa" font-size="58" fill="{CREAM}" stroke="{PINE}" stroke-width="10" paint-order="stroke" letter-spacing="3" text-anchor="middle"><textPath href="#arc1" startOffset="50%">CHRISTMAS CLASSIC</textPath></text>
<g transform="translate(0 40)">{tree}
<rect x="80" y="330" width="740" height="520" rx="34" fill="{CREAM}"/>
<rect x="98" y="348" width="704" height="484" rx="22" fill="{PINE}"/>
<rect x="98" y="348" width="704" height="484" rx="22" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="2 18" stroke-linecap="round"/>
{dots("CAT", 140, 400, 20, GOLD)}
{dots("5", 640, 392, 22, RED)}
<line x1="130" y1="572" x2="770" y2="572" stroke="{CREAM}" stroke-width="4" stroke-dasharray="14 12" opacity=".7"/>
{dots("TREE", 140, 600, 20, GOLD)}
{dots("0", 640, 592, 22, RED)}
<rect x="98" y="760" width="704" height="72" fill="#0b2a1f"/>
<text x="450" y="808" font-family="Rubik" font-size="24" fill="{CREAM}" text-anchor="middle" letter-spacing="2">LIVING ROOM ARENA · SEASON 5</text></g>
{cat}
<g transform="translate(0 40)"><path d="M70 890 L830 890 L800 935 L830 980 L70 980 L100 935 Z" fill="{RED}"/>
<text x="450" y="955" font-family="Alfa" font-size="40" fill="{CREAM}" text-anchor="middle" letter-spacing="1">THE CAT REMAINS UNDEFEATED</text></g>
"""

# ---------- 2. Teacher spirit week ----------
items = ["Ugly Sweater Day", "Pajama Day", "Jingle Bell Day", "Red &amp; Green Day", "Tacky Tie Day"]
rows = []
for i, t in enumerate(items):
    y = 400 + i * 84
    rows.append(f'<rect x="150" y="{y-42}" width="52" height="52" rx="8" fill="none" stroke="{CREAM}" stroke-width="6"/>'
                f'<path d="M156 {y-18} L176 {y+4} L222 {y-66}" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<text x="240" y="{y}" font-family="Lilita" font-size="56" fill="{CREAM}" letter-spacing="1">{t}</text>')
s2 = f"""<defs><pattern id="cane" width="44" height="44" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">
<rect width="44" height="44" fill="{CREAM}"/><rect width="22" height="44" fill="{RED}"/></pattern></defs>
<text x="450" y="150" font-family="Bagel" font-size="128" fill="url(#cane)" stroke="{GREEN}" stroke-width="22" paint-order="stroke" stroke-linejoin="round" text-anchor="middle">HOLIDAY</text>
<text x="450" y="268" font-family="Bagel" font-size="104" fill="url(#cane)" stroke="{GREEN}" stroke-width="20" paint-order="stroke" stroke-linejoin="round" text-anchor="middle">SPIRIT WEEK</text>
{''.join(rows)}
<text x="450" y="890" font-family="FrauncesI" font-size="96" fill="{GOLD}" text-anchor="middle">Same shirt.</text>
<text x="450" y="975" font-family="Bowlby" font-size="58" fill="{CREAM}" text-anchor="middle" letter-spacing="3">EVERY. SINGLE. DAY.</text>
<text x="640" y="1040" font-family="Marker" font-size="38" fill="{RED}" text-anchor="middle" transform="rotate(-4 640 1040)">— your teacher</text>
"""

import math
def _ecg_pts():
    P=[(40,700),(300,700)]
    for k in range(1,11):
        t=k/10; P.append(((1-t)**2*300+2*t*(1-t)*322+t*t*344,(1-t)**2*700+2*t*(1-t)*670+t*t*700))
    P+= [(380,700),(400,724),(440,560),(478,812),(506,700),(560,700)]
    for k in range(1,11):
        t=k/10; P.append(((1-t)**2*560+2*t*(1-t)*596+t*t*632,(1-t)**2*700+2*t*(1-t)*650+t*t*700))
    P.append((860,700)); return P
def _bulbs():
    P=_ecg_pts(); seg=[]; tot=0
    for a,b in zip(P,P[1:]):
        l=math.dist(a,b); seg.append((tot,a,b,l)); tot+=l
    C=["#d8352a","#f2b33d","#2e8b57","#3fa9f5","#ff7ab6"]; out=[]; n=0; d=40
    while d<tot-20:
        for s0,a,b,l in seg:
            if s0<=d<=s0+l:
                f=(d-s0)/l; x=a[0]+(b[0]-a[0])*f; y=a[1]+(b[1]-a[1])*f
                ang=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); c=C[n%5]; n+=1
                out.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})"><ellipse cx="0" cy="30" rx="18" ry="24" fill="{c}" filter="url(#glow)" opacity=".75"/>'
                           f'<rect x="-8" y="4" width="16" height="12" rx="2" fill="#7d8a80"/><ellipse cx="0" cy="30" rx="12" ry="18" fill="{c}"/>'
                           f'<ellipse cx="-4" cy="24" rx="3.5" ry="7" fill="#fff" opacity=".6"/></g>'); break
        d+=58
    return "".join(out)
BULBS=_bulbs()
# ---------- 3. Holiday shift: ECG of Christmas lights ----------
s3 = f"""<defs><filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="9"/></filter></defs>
<text x="450" y="200" font-family="Rubik" font-size="30" fill="{GOLD}" text-anchor="middle" letter-spacing="8">NIGHTS · WEEKENDS · DEC 25</text>
<g font-family="Ultra" font-size="150" text-anchor="middle">
 <text x="458" y="368" fill="{GREEN}">HOLIDAY</text><text x="452" y="362" fill="{RED}">HOLIDAY</text>
 <text x="450" y="358" fill="{CREAM}">HOLIDAY</text></g>
<g font-family="Ultra" font-size="132" text-anchor="middle" letter-spacing="10">
 <text x="458" y="508" fill="{GREEN}">SHIFT</text><text x="452" y="502" fill="{RED}">SHIFT</text>
 <text x="450" y="498" fill="{CREAM}">SHIFT</text></g>
<path id="ecg" d="M40 700 L300 700 Q322 670 344 700 L380 700 L400 724 L440 560 L478 812 L506 700 L560 700 Q596 650 632 700 L860 700"
 fill="none" stroke="#3b5d45" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M40 700 L300 700 Q322 670 344 700 L380 700 L400 724 L440 560 L478 812 L506 700 L560 700 Q596 650 632 700 L860 700"
 fill="none" stroke="{CREAM}" stroke-width="3" stroke-linejoin="round" opacity=".5"/>
<text x="450" y="930" font-family="Lilita" font-size="62" fill="{CREAM}" text-anchor="middle" letter-spacing="1">WE WORK THE HOLIDAYS</text>
<text x="450" y="1010" font-family="DMI" font-size="66" fill="{GOLD}" text-anchor="middle">so you can have them</text>
{BULBS}"""

# ---------- 4. Groovy HO HO HO ----------
def groovy(t, x, y, size, rot):
    layers = [(70, GREEN), (52, GOLD), (34, ORANGE), (16, RED)]
    s = "".join(f'<text x="{x}" y="{y}" stroke="{c}" stroke-width="{w}" fill="{c}" stroke-linejoin="round">{t}</text>' for w, c in layers)
    return f'<g transform="rotate({rot} {x} {y})" font-family="Bagel" font-size="{size}" text-anchor="middle">{s}<text x="{x}" y="{y}" fill="{CREAM}">{t}</text></g>'
rays = "".join(f'<path d="M450 520 L{450+700*__import__("math").cos(a)} {520+700*__import__("math").sin(a)} L{450+700*__import__("math").cos(a+0.13)} {520+700*__import__("math").sin(a+0.13)} Z" fill="{RED if i%2 else GOLD}"/>'
               for i, a in enumerate([-3.14 + k * 0.262 for k in range(13)]))
s4 = f"""<defs><clipPath id="sun"><circle cx="450" cy="520" r="400"/></clipPath>
<radialGradient id="fade" cx="50%" cy="50%" r="50%"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="fm"><circle cx="450" cy="520" r="400" fill="url(#fade)"/></mask></defs>
<g clip-path="url(#sun)" mask="url(#fm)" opacity=".55">{rays}</g>
{groovy("HO", 330, 380, 300, -7)}
{groovy("HO", 470, 620, 300, 0)}
{groovy("HO", 600, 860, 300, 7)}
<text x="450" y="1010" font-family="Pac" font-size="74" fill="{CREAM}" stroke="{PINE}" stroke-width="14" paint-order="stroke" text-anchor="middle" transform="rotate(-4 450 1000)">merry &amp; groovy</text>
"""

# ---------- 5. Knitter gift progress report ----------
def bar(y, label, pct, note):
    w = 400 * pct
    return (f'<text x="96" y="{y+40}" font-family="Lilita" font-size="48" fill="{CREAM}">{label}</text>'
            f'<rect x="370" y="{y}" width="400" height="56" rx="28" fill="#0e2a20" stroke="{CREAM}" stroke-width="6"/>'
            f'<clipPath id="c{y}"><rect x="373" y="{y+3}" width="394" height="50" rx="25"/></clipPath>'
            f'<rect x="370" y="{y}" width="{w}" height="56" fill="url(#knitred)" clip-path="url(#c{y})"/>'
            f'<text x="{780}" y="{y+40}" font-family="Rubik" font-size="26" fill="{GOLD}" text-anchor="end" opacity="0">.</text>'
            f'<text x="{370+max(w,0)+(14 if pct<0.6 else -16)}" y="{y+39}" font-family="Rubik" font-size="24" fill="{GOLD if pct<0.6 else CREAM}" text-anchor="{"start" if pct<0.6 else "end"}">{note}</text>')
s5 = f"""<defs><pattern id="knitred" width="20" height="22" patternUnits="userSpaceOnUse">
<rect width="20" height="22" fill="{RED}"/><path d="M2 1 Q5 15 10 21 M18 1 Q15 15 10 21" stroke="#8f1f18" stroke-width="3" fill="none"/></pattern>
<clipPath id="ball"><circle cx="450" cy="170" r="108"/></clipPath></defs>
<line x1="300" y1="300" x2="560" y2="40" stroke="{GOLD}" stroke-width="14" stroke-linecap="round"/><circle cx="566" cy="34" r="16" fill="{CREAM}"/>
<line x1="600" y1="300" x2="340" y2="40" stroke="{GOLD}" stroke-width="14" stroke-linecap="round"/><circle cx="334" cy="34" r="16" fill="{CREAM}"/>
<circle cx="450" cy="170" r="108" fill="{RED}"/>
<g clip-path="url(#ball)" fill="none" stroke="#8f1f18" stroke-width="7">
 <path d="M330 120 Q450 60 570 130 M330 160 Q450 100 570 170 M330 200 Q450 140 570 210"/>
 <path d="M380 60 Q470 170 400 290 M420 60 Q520 170 450 290 M470 60 Q560 180 510 290"/></g>
<circle cx="450" cy="170" r="108" fill="none" stroke="{CREAM}" stroke-width="5"/>
<path d="M548 220 Q640 300 700 250 Q760 200 800 290" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>
<text x="450" y="390" font-family="Alfa" font-size="56" fill="{CREAM}" text-anchor="middle" letter-spacing="1">GIFT PROGRESS REPORT</text>
<text x="450" y="446" font-family="DMI" font-size="44" fill="{GOLD}" text-anchor="middle">a handmade Christmas, started too late</text>
{bar(500, "SWEATER", 0.88, "88%")}
{bar(590, "SLEEVES", 0.5, "1 of 2")}
{bar(680, "PATIENCE", 0.14, "14%")}
{bar(770, "SLEEP", 0.03, "LOW")}
<text x="450" y="960" font-family="Pac" font-size="86" fill="{CREAM}" text-anchor="middle" transform="rotate(-3 450 950)">please act surprised</text>
"""

if __name__ == "__main__":
    want = sys.argv[1:] or ["1", "2", "3", "4", "5"]
    for k, (n, s) in {"1": ("x1-cat-undefeated", s1), "2": ("x2-spirit-week-same-shirt", s2), "3": ("x3-holiday-shift-lights", s3),
                      "4": ("x4-groovy-ho-ho-ho", s4), "5": ("x5-gift-progress-report", s5)}.items():
        if k in want: page(n, s); print("ok", n)
