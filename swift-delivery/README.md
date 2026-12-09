# Swift: delivery landing page (polished)

`index.html` is the polished page; `original.html` is the file as received. `_build/` rebuilds it:
`python3 _build/build.py original.html index.html _build/polish.css _build/polish.js`.

## What changed
- **Centred, fluid canvas:** the fixed 1440px export wrapper is gone; content sits in a centred 1240px column at any width.
- **Phone and tablet layouts:** grids collapse (services 4 to 2 to 1, pricing, reviews/FAQ, coverage), hero scene stacks, nav simplifies; no horizontal scroll at 390px.
- **Motion and 3D (off under reduced motion):** headline words flip up in 3D with the "speed" chip landing as a stamp; the hero world tilts and lands flat as you scroll; a courier dot drives the dashed route; service cards flip up on entry; magnetic primary buttons; a route-style scroll progress line in the sticky nav.
- **Cleaner content:** removed eyebrow labels, the "New" pill (folded into the intro line), the invented logo strip, step numbers (step icons instead), stray 1px dividers and a decorative gradient; trimmed fonts from 11 families to Space Grotesk + Geist.
- **Accessibility:** ink text on orange buttons (white was 3.3:1), body copy 16px, nothing under 13px, darker muted text, broken images hide instead of breaking layout.

## Sample content to confirm before launch
Stats (12M+ parcels, 4.9 from 82k reviews, 99.98% on-time), testimonials, prices and city list are sample copy from the original file. Images are AI-generated (hosted on storage.googleapis.com).
