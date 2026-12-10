"""Batch 14 hand-made: Senioritis Rx bottle (Class of 2027), classroom conversation hearts (teacher valentine)."""
import sys, math, random
from pathlib import Path
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import build_batch12  # fonts
import build_batch11 as b
b.OUT = Path(__file__).resolve().parents[2] / "html-designs/batch-14"
from build_batch11 import CREAM, RED, GREEN, GOLD, PINE
NAVY, AMBER = "#1d3557", "#e8892b"

# ---------- Rx bottle ----------
rx = f"""<text x="450" y="98" font-family="Rubik" font-size="30" fill="{GOLD}" text-anchor="middle" letter-spacing="8">CLASS OF 2027</text>
<text x="450" y="200" font-family="Bowlby" font-size="104" fill="{CREAM}" text-anchor="middle" letter-spacing="3">SENIORITIS</text>
<g transform="rotate(-5 450 620)">
 <rect x="260" y="250" width="380" height="96" rx="14" fill="{CREAM}" stroke="{PINE}" stroke-width="8"/>
 {''.join(f'<line x1="{278+i*22}" y1="262" x2="{278+i*22}" y2="334" stroke="#cfc3a8" stroke-width="6"/>' for i in range(16))}
 <rect x="236" y="340" width="428" height="30" rx="8" fill="#d9cdb2" stroke="{PINE}" stroke-width="6"/>
 <path d="M246 366 L654 366 L640 940 Q640 980 600 980 L300 980 Q260 980 260 940 Z" fill="{AMBER}" stroke="{PINE}" stroke-width="8" opacity=".96"/>
 <path d="M290 400 L300 930" stroke="#ffd29a" stroke-width="18" stroke-linecap="round" opacity=".7"/>
 <rect x="282" y="470" width="340" height="400" rx="10" fill="#fdf8ee" stroke="{PINE}" stroke-width="5"/>
 <rect x="282" y="470" width="340" height="62" rx="10" fill="{NAVY}"/><rect x="282" y="510" width="340" height="22" fill="{NAVY}"/>
 <text x="452" y="514" font-family="Rubik" font-size="17" fill="{CREAM}" text-anchor="middle" letter-spacing="1">HIGH SCHOOL PHARMACY</text>
 <text x="300" y="578" font-family="Elite" font-size="22" fill="#222">PATIENT: CLASS OF 2027</text>
 <text x="300" y="612" font-family="Elite" font-size="22" fill="#222">DX: SENIORITIS (ACUTE)</text>
 <line x1="300" y1="630" x2="604" y2="630" stroke="#222" stroke-width="2" stroke-dasharray="4 5"/>
 <text x="300" y="676" font-family="Bowlby" font-size="31" fill="{RED}">Rx GRADUATION</text>
 <text x="300" y="714" font-family="Elite" font-size="22" fill="#222">TAKE ONCE, IN MAY.</text>
 <text x="300" y="746" font-family="Elite" font-size="22" fill="#222">DO NOT OPERATE HOMEWORK.</text>
 <text x="300" y="778" font-family="Elite" font-size="22" fill="#222">MAY CAUSE NAPPING.</text>
 <text x="300" y="830" font-family="Elite" font-size="24" fill="#222">REFILLS: 0</text>
 <rect x="470" y="800" width="134" height="46" rx="6" fill="{GOLD}"/>
 <text x="537" y="832" font-family="Rubik" font-size="20" fill="{PINE}" text-anchor="middle">NO CURE</text>
</g>
<text x="450" y="1062" font-family="Rubik" font-size="22" fill="{CREAM}" text-anchor="middle" letter-spacing="4" opacity=".9">SECOND SEMESTER · SYMPTOMS SEVERE</text>"""

# ---------- conversation hearts ----------
HEART = "M0 30 C-6 -6 -60 -8 -60 30 C-60 64 -18 86 0 108 C18 86 60 64 60 30 C60 -8 6 -6 0 30 Z"
words = [("NO NAME?", ""), ("TURN IT", "IN"), ("INDOOR", "RECESS"), ("EYES ON", "ME"), ("BE MINE", "ON TIME"),
         ("HALL", "PASS"), ("U R", "TARDY"), ("QUIET", "COYOTE"), ("WASH", "HANDS")]
cols = ["#f7b2c4", "#c9b6f2", "#a8e6c8", "#ffe08a", "#fdf3e6", "#ffc59e", "#b9e3f7", "#f7b2c4", "#c9b6f2"]
random.seed(4)
hs = []
for i, ((a, c2), col) in enumerate(zip(words, cols)):
    r, c = divmod(i, 3)
    x, y = 210 + c * 240, 300 + r * 210
    rot = random.uniform(-14, 14)
    s = 1.55
    t = (f'<text x="0" y="{36 if c2 else 50}" font-family="Bowlby" font-size="{19 if max(len(a),len(c2))>6 else 22}" fill="#d64570" text-anchor="middle" opacity=".9">{a}</text>'
         + (f'<text x="0" y="62" font-family="Bowlby" font-size="{19 if len(c2)>6 else 22}" fill="#d64570" text-anchor="middle" opacity=".9">{c2}</text>' if c2 else ""))
    hs.append(f'<g transform="translate({x} {y}) rotate({rot:.1f}) scale({s})"><path d="{HEART}" transform="translate(4 6)" fill="#000" opacity=".25"/>'
              f'<path d="{HEART}" fill="{col}" stroke="{PINE}" stroke-width="3.5"/><path d="M-40 18 Q-36 2 -20 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>{t}</g>')
hearts = f"""<text x="450" y="150" font-family="Pac" font-size="104" fill="{CREAM}" text-anchor="middle" stroke="{PINE}" stroke-width="12" paint-order="stroke">Sweet Talk</text>
<text x="450" y="222" font-family="Rubik" font-size="28" fill="#f7b2c4" text-anchor="middle" letter-spacing="8">CLASSROOM EDITION</text>
{''.join(hs)}
<text x="450" y="1000" font-family="DMI" font-size="56" fill="{GOLD}" text-anchor="middle">love, your teacher</text>"""

if __name__ == "__main__":
    want = sys.argv[1:] or ["rx", "hearts"]
    if "rx" in want: b.page("w1-senioritis-rx-2027", rx)
    if "hearts" in want: b.page("w2-classroom-conversation-hearts", hearts)
