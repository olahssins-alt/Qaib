"""Batch 14 redo of w1/w2 (AI base from Canva + hand-made type, notes, arrows):
sleepy graduate sloth (Class of 2027 senioritis), cupid teacher (teacher valentine)."""
import sys
from pathlib import Path
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import build_batch12  # fonts
import build_batch11 as b
_OUT = Path(__file__).resolve().parents[2] / "html-designs/batch-14"
from build_batch11 import CREAM, RED, GREEN, GOLD, PINE
from build_x5b import note, arrow
from build_batch12_ai import HALO, sparkle
b.OUT = _OUT  # set after imports: helper modules render their own pages on import
PINK = "#f4a6b8"

# ---- w1 sloth senioritis ----
SW, SH = 422, 422 * 3567 / 2351
s1 = f"""<defs>{HALO}</defs>
<text x="450" y="86" font-family="Rubik" font-size="30" fill="{GOLD}" text-anchor="middle" letter-spacing="8">CLASS OF 2027</text>
<text x="450" y="198" font-family="Bowlby" font-size="104" fill="{CREAM}" text-anchor="middle" letter-spacing="3">SENIORITIS</text>
<image href="../art/sloth-14.png" x="239" y="252" width="{SW}" height="{SH:.0f}" filter="url(#halo)"/>
<g font-family="Brush" fill="{CREAM}" opacity=".9"><text x="214" y="352" font-size="34" transform="rotate(-12 214 352)">z</text><text x="176" y="316" font-size="46" transform="rotate(-12 176 316)">z</text><text x="126" y="276" font-size="60" transform="rotate(-12 126 276)">Z</text></g>
{note(770, 392, "graduation:", 38, -4)}{note(770, 434, "5 months away", 38, -4)}
{arrow("M736 456 Q700 470 668 450", (668, 450), 200)}
{note(130, 640, "do not", 40, -6)}{note(130, 682, "wake.", 40, -6)}
{arrow("M150 704 Q190 760 254 744", (254, 744), -10)}
<text x="450" y="972" font-family="FrauncesI" font-size="80" fill="{GOLD}" text-anchor="middle">no known cure</text>
{note(450, 1046, "(except May)", 46, -3)}"""

# ---- w2 cupid teacher ----
CW, CH = 540, 540 * 2841 / 2586
s2 = f"""<defs>{HALO}</defs>
<text x="450" y="82" font-family="Rubik" font-size="24" fill="{PINK}" text-anchor="middle" letter-spacing="6">HAPPY VALENTINE'S DAY, CLASS</text>
<text x="450" y="186" font-family="FrauncesI" font-size="104" fill="{CREAM}" text-anchor="middle">I love you all.</text>
{sparkle(120, 300, 16)}{sparkle(790, 460, 12, PINK)}{sparkle(90, 700, 10, GOLD)}
<image href="../art/cupid-14.png" x="170" y="236" width="{CW}" height="{CH:.0f}" filter="url(#halo)"/>
{note(800, 270, "#2 only.", 42, 6)}
{arrow("M792 292 Q790 340 738 368", (738, 368), 150)}
<text x="450" y="948" font-family="Bowlby" font-size="88" fill="{PINK}" text-anchor="middle" letter-spacing="2" stroke="#0e1a2e" stroke-width="10" paint-order="stroke">NOW SIT DOWN.</text>
{note(450, 1040, "love, your teacher", 46, -3)}"""

b.page("w1-senioritis-rx-2027", s1)
b.page("w2-classroom-conversation-hearts", s2)
