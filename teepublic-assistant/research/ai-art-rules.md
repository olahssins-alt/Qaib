# AI art rules: domain love, not AI slop
The user allows AI images only when the design shows care and real love for the niche.

1. **Insider idea first.** Each design starts from a real Reddit/Pinterest signal. AI draws the scene; the joke and the concept are ours.
2. **Domain details must be correct.** Real knit stitches and needles, real nursing gear (badge reel, clogs, stethoscope), correct cat breed and markings. A knitter, nurse or teacher should spot the detail and smile.
3. **AI never writes text.** All lettering is hand-set in HTML/SVG with our own fonts, composed around the illustration.
4. **One style, printed look.** Prompt for flat vintage screen-print or ink illustration: 4–6 colors, no glossy 3D, no plastic shine, no random background clutter.
5. **Post-process every image.**
   - Cut it out.
   - Reduce the palette to the design colors.
   - Add grain, halftone or a misregistration offset.
   - Crop to one clear subject.
6. **Reject on sight:** wrong hands or paws, extra limbs, melted faces, fake text, generic "cute" with no niche detail.
7. **Mix.** In a batch of 5, about 2–3 use AI illustrations; the rest are pure typography or hand-drawn SVG.

## Workflow: AI base, then edit and add (first applied to x1, batch 11)
1. Generate one flat vintage illustration (recraft-v4.1, about 2.4¢) and download the master.
2. Run `cutout.py`, then remove small fragments (connected components under 8000 px).
3. In HTML/SVG, add our own layers:
   - A cream sticker outline (feMorphology), so the art shows on dark shirts.
   - Cream redrawn details (whiskers, for example).
   - Hand-drawn props: Santa hat, medal, ribbon.
   - The typography and a niche element (a dot-matrix scoreboard, for example).
4. Run the page grain over everything, so AI and hand-drawn layers share one texture.
