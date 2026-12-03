"""Batch 10 rebuilt with the HTML/Chromium renderer: real fonts, gradients, soft 3D lighting, knit texture, grain.
Usage: python scripts/html/build_batch10.py   (writes html-designs/batch-10/*.html and renders PNGs)
"""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "kit")); sys.path.insert(0, str(ROOT / "scripts"))
from motifs import frenchie, cloud, bolt
from make_batch2 import cat_head

OUT = ROOT / "html-designs" / "batch-10"
FONTS = "".join(f"@font-face{{font-family:{n};src:url(../../fonts/{f}.woff)}}" for n, f in [
    ("Bagel", "bagel-fat-one-latin-400-normal"), ("Fraunces", "fraunces-latin-900-normal"), ("FrauncesI", "fraunces-latin-900-italic"),
    ("Marker", "permanent-marker-latin-400-normal"), ("Grad", "graduate-latin-400-normal"), ("Pac", "pacifico-latin-400-normal"),
    ("Alfa", "alfa-slab-one-latin-400-normal"), ("Lilita", "lilita-one-latin-400-normal")])
BASE = f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0;width:900px;height:1100px;background:transparent;overflow:hidden}}
.page{{position:absolute;inset:0;filter:url(#grain)}}
.abs{{position:absolute;left:0;right:0;text-align:center}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="2" seed="7" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.6 2.35" result="m"/>
  <feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
 <filter id="soft3d" x="-10%" y="-10%" width="120%" height="120%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="6" result="b"/>
  <feSpecularLighting in="b" surfaceScale="4" specularConstant=".55" specularExponent="18" lighting-color="#ffffff" result="s">
   <fePointLight x="-300" y="-400" z="500"/></feSpecularLighting>
  <feComposite in="s" in2="SourceAlpha" operator="in" result="s2"/>
  <feGaussianBlur in="SourceAlpha" stdDeviation="10" result="b2"/><feOffset in="b2" dx="6" dy="10" result="o"/>
  <feComposite in="SourceAlpha" in2="o" operator="arithmetic" k2="1" k3="-1" result="shade"/>
  <feFlood flood-color="#000" flood-opacity=".28"/><feComposite in2="shade" operator="in" result="sh"/>
  <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="sh"/><feMergeNode in="s2"/></feMerge></filter>
 <pattern id="knit" width="16" height="16" patternUnits="userSpaceOnUse">
  <path d="M1 2 Q4 12 8 14 M15 2 Q12 12 8 14" stroke="#000" stroke-opacity=".22" stroke-width="2.2" fill="none"/></pattern>
</defs></svg>
<div class="page">%BODY%</div></body></html>"""

def page(name, body):
    (OUT / f"{name}.html").write_text(BASE.replace("%BODY%", body))

def retro(text, size, color, font="Bagel", top=0, extra=""):
    sh = "3px 3px 0 #23170f,7px 7px 0 #C8553D,10px 10px 0 #23170f,14px 14px 0 #3C8D8A,17px 17px 0 #23170f"
    return (f'<div class="abs" style="top:{top}px;font-family:{font};font-size:{size}px;color:{color};line-height:1;'
            f'-webkit-text-stroke:5px #23170f;paint-order:stroke fill;text-shadow:{sh};{extra}">{text}</div>')

def svgbox(x, y, w, h, vb, inner, filt="soft3d"):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px" viewBox="{vb}"><g filter="url(#{filt})">{inner}</g></svg>'

# 2 teacher: 2016
page("r2-alive-in-2016", f"""
<div class="abs" style="top:150px;font-family:Grad;font-size:44px;letter-spacing:8px;color:#F4EAD8">YES, I WAS ALIVE IN</div>
<svg style="position:absolute;left:60px;top:250px;width:780px;height:470px" viewBox="0 0 780 470">
 {''.join(f'<rect x="0" y="{120+i*58}" width="780" height="34" rx="17" fill="{c}"/>' for i,c in enumerate(["#F2B134","#E9803A","#C8553D","#3C8D8A"]))}
</svg>
{retro("2016", 330, "#F4EAD8", top=230)}
<div class="abs" style="top:690px;font-family:Marker;font-size:76px;color:#F2B134;transform:rotate(-4deg)">— your teacher</div>
<div class="abs" style="top:830px;font-family:Grad;font-size:30px;letter-spacing:5px;color:#F4EAD8;opacity:.9">IT WAS NOT THAT LONG AGO.</div>
<div class="abs" style="top:885px;font-family:Grad;font-size:30px;letter-spacing:5px;color:#F4EAD8;opacity:.9">PLEASE STOP ASKING.</div>
""")

# 3 nurse: holiday census forecast (weather card)
cl = cloud(1.0, "url(#cg)") + f'<g transform="translate(-20 230)">{bolt(1.0, "url(#bg)")}</g>'
page("r3-holiday-census-forecast", f"""
<svg style="position:absolute;left:90px;top:70px;width:720px;height:880px" viewBox="0 0 720 880">
 <defs><linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E3D73"/><stop offset="1" stop-color="#5A4C8F"/></linearGradient>
 <linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3F6FB"/><stop offset="1" stop-color="#A9B7D6"/></linearGradient>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE57A"/><stop offset="1" stop-color="#F29E1F"/></linearGradient></defs>
 <rect width="720" height="880" rx="56" fill="url(#card)"/>
 <rect x="16" y="16" width="688" height="848" rx="44" fill="none" stroke="#FFFFFF" stroke-opacity=".12" stroke-width="3"/>
 <g filter="url(#soft3d)" transform="translate(360 395) scale(.30)">{cl}</g>
 {''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".7"/>' for x,y,r in [(120,180,6),(600,150,5),(560,340,7),(150,380,5),(640,250,4)])}
 <rect x="40" y="520" width="640" height="120" rx="26" fill="#E5384B"/>
 <rect x="40" y="680" width="640" height="2" fill="#fff" opacity=".2"/>
</svg>
<div class="abs" style="top:105px;font-family:Grad;font-size:30px;letter-spacing:8px;color:#C9D3EA">MY UNIT</div>
<div class="abs" style="top:140px;font-family:Fraunces;font-size:170px;color:#fff;line-height:1">100%</div>
<div class="abs" style="top:318px;font-family:Grad;font-size:26px;letter-spacing:4px;color:#C9D3EA">CENSUS · HOLIDAY SEASON</div>
<div class="abs" style="top:610px;font-family:Lilita;font-size:52px;letter-spacing:3px;color:#fff">⚠ BRACE YOURSELF</div>
<div class="abs" style="top:670px;font-family:Grad;font-size:16px;letter-spacing:1px;color:#FFE1E4">HOLIDAY ADMISSIONS INCOMING. HYDRATE. PEE IF POSSIBLE.</div>
{''.join(f'<div style="position:absolute;left:150px;top:{775+i*42}px;width:600px;display:flex;justify-content:space-between;font-family:Grad;font-size:27px;color:#fff"><span>{d}</span><span style="color:#F2B134">{c}</span></div>' for i,(d,c) in enumerate([("THANKSGIVING","STORMY"),("DEC 24","STORMY"),("DEC 25","CHAOS"),("DEC 31","FIREWORKS")]))}
<div class="abs" style="top:1015px;font-family:Grad;font-size:34px;letter-spacing:7px;color:#F4EAD8">HOLIDAY CENSUS FORECAST</div>
""")

# 4 cat jumper season
sweater = ('<path d="M150 560 L180 330 Q190 280 260 270 L540 270 Q610 280 620 330 L650 560 Z" fill="#C92A3B"/>'
           '<path d="M180 330 L70 500 L150 540 L215 420 Z M620 330 L730 500 L650 540 L585 420 Z" fill="#C92A3B"/>'
           '<rect x="150" y="520" width="500" height="50" fill="#A51E2E"/>'
           + "".join(f'<polygon points="{x},{y} {x+18},{y-24} {x+36},{y}" fill="#F4EAD8"/>' for y in (360, 470) for x in range(185, 610, 38))
           + "".join(f'<path d="M{x} 400 l20 22 l-20 22 l-20 -22 Z" fill="{"#2E8B57" if i%2 else "#F4EAD8"}"/>' for i, x in enumerate(range(240, 580, 70)))
           + '<path d="M150 270 L650 270 L650 580 L150 580 Z" fill="url(#knit)"/>'
           '<path d="M70 330 L730 330 L730 560 L70 560 Z" fill="url(#knit)" clip-path="none" opacity="0"/>')
page("r4-cat-jumper-season", f"""
<svg style="position:absolute;left:50px;top:170px;width:800px;height:800px" viewBox="0 0 800 800">
 <circle cx="400" cy="400" r="370" fill="#1F5E47"/><circle cx="400" cy="400" r="350" fill="none" stroke="#F4EAD8" stroke-width="5" stroke-dasharray="14 10"/>
 {''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F4EAD8" opacity=".85"/>' for x,y,r in [(150,200,8),(650,190,10),(120,420,6),(690,430,7),(230,110,5),(580,640,6)])}
 <g filter="url(#soft3d)" transform="translate(110 200) scale(.72)">{sweater}</g>
 <g filter="url(#soft3d)" transform="translate(400 320) scale(.52)">{cat_head(0, 0, 1.0)}</g>
</svg>
{retro("CAT JUMPER", 118, "#F4EAD8", top=55)}
{retro("SEASON", 140, "#F2B134", top=930)}
""")

# 5 frenchie half years
fr = frenchie("fawn", "party", 1.0, tongue=True) + '<ellipse cx="0" cy="130" rx="190" ry="105" fill="#C9C0B6" opacity=".45"/>'
cake = ('<rect x="-300" y="0" width="600" height="260" rx="30" fill="#F7C6D0"/><path d="M-300 30 h600 v40 ' + " ".join(f"q-30 50 -60 0" for _ in range(10)) + ' v-70 Z" fill="#FFFFFF"/>'
        '<rect x="-340" y="250" width="680" height="34" rx="17" fill="#D9D2C3"/>'
        + "".join(f'<rect x="{x-12}" y="-120" width="24" height="120" rx="8" fill="#4CC9F0"/><path d="M{x} -128 q-26 -38 0 -72 q26 34 0 72 Z" fill="#F2B134"/>' for x in (-60, 60)))
flags = "".join(f'<polygon points="{40+i*82},20 {112+i*82},{20+8*((i%2))} {76+i*82},120" fill="{c}"/>' for i, c in enumerate(["#F28CB1", "#4CC9F0", "#F2B134", "#9ED8A5", "#B79CED"] * 2))
page("r5-we-count-the-half-years", f"""
<svg style="position:absolute;left:0;top:10px;width:900px;height:150px" viewBox="0 0 900 150"><path d="M20 20 Q450 60 880 20" stroke="#F4EAD8" stroke-width="4" fill="none"/><g filter="url(#soft3d)">{flags}</g></svg>
<svg style="position:absolute;left:150px;top:80px;width:600px;height:560px" viewBox="-300 -400 600 560"><g filter="url(#soft3d)" transform="scale(.62)">{fr}</g></svg>
<svg style="position:absolute;left:225px;top:625px;width:450px;height:240px" viewBox="-360 -210 720 500"><g filter="url(#soft3d)">{cake}</g>
 <text x="0" y="190" text-anchor="middle" font-family="Bagel" font-size="130" fill="#C92A3B">14½</text></svg>
<div class="abs" style="top:860px;font-family:FrauncesI;font-size:80px;color:#F4EAD8">we count the</div>
{retro("HALF YEARS", 128, "#F2B134", top=950)}
""")

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for h in sorted(OUT.glob("*.html")):
        subprocess.run([sys.executable, "-I", str(ROOT / "scripts/html/render.py"), str(h), str(h.with_suffix(".png"))], check=True, capture_output=True)
        print(h.stem)
