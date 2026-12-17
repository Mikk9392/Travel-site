# tpl-apple (17 Dec 2026) – Mikkel's new standard: "Apple videos"
Replaces tpl-premium (sand/leather) from 17 Dec 2026. Example: 2026-12-17 Lyria 4 scene restyled.

## Look (Apple product film)
- Background #f5f5f7 → white radial; neutral white light (HDRI + white key), soft neutral shadows (opacity ~.13), no beige/brown, grain .035, light neutral vignette.
- 3D objects: glossy white polymer/ceramic (MeshPhysical roughness .38, clearcoat .9), anodized/silver aluminum (metalness .9, roughness .26),
  Apple system colors for accents: blue #0071e3/#0a84ff, green #34c759/#30d158, orange #ff9f0a, pink #ff375f, purple #bf5af2, yellow #ffd60a. No leather, no stitches.
- Type: Inter Display Black (SF-like, OFL licence) for captions, ink #1d1d1f, letter-spacing -4px, NO 3D text edge;
  keyword = blue→purple gradient text (.k). Body/UI: Inter Variable 500-700, gray #86868b / #6e6e73.
- UI: white cards radius 44-56, shadow 0 24px 60px rgba(0,0,0,.10); primary buttons Apple blue; CTA dark #1d1d1f pill with blue numbers.
- Stat card (green ring, Apple-Fitness feel) stays as before.

## Motion = Apple springs + the 10 micro-interactions (motion.js, window.AM)
All driven by renderAt(t) (deterministic). AM.spring(t,response,damping) for every pop/slide (response .35-.5 s, damping .72-.85) instead of back/bounce easing.
Components (AM.toggle/hold/magnet/pill/skeleton/progress/menu/search/tilt/heart(parent,{x,y,w,h})), call .at(localT) per frame:
1 Toggle squash – knob stretches while sliding, lands round. 2 Hold to confirm – fill grows while held, drains back on early release.
3 Magnetic button – leans to cursor, label leans further. 4 Tap pill glide – leading edge first, trailing edge catches up.
5 Skeleton handoff – the shimmer reveals the content (no hard swap). 6 Button to progress – button morphs into bar and back ("Done ✓").
7 Origin-aware menu – grows from the pressed button. 8 Search expand – icon unrolls into the field, text types.
9 Velocity tilt – bubble swings with drag speed. 10 Liquid heart – fills like liquid, sloshes, settles.
Use 3-5 of them per video on the app/phone screens (hook exploded view, feature scenes, CTA), always matching the story
(e.g. hold-to-confirm for "cancel/delete", button-to-progress for "generating", search expand for "ask/search", pill glide for plans/tabs,
heart for "like/save", skeleton handoff for "AI result appears", origin menu for "settings/options", velocity tilt for sliders/limits).
Same principles for 3D moves: things grow from where they come from (origin-aware), leading edge first, squash on fast moves, settle with a spring.
demo.html (+ renderd.py demo.html 28 out.mp4) shows all 10.

## Pipeline (same as tpl-premium)
vo.py → place.py → CAPS/scene times → shot.py + mont.py (check) → render.py (DPR 2, ~25-30 min) → audio.py → mix → thumb.py.
Final mux in ONE pass, Instagram-safe: constant 30 fps, H.264 High level 4.1, AAC 48 kHz, audio trimmed to video length, -movflags +faststart
(the 16 Dec Instagram failure "could not process the media" was fixed this way).

## Apple product-film motion system (Mikkel's spec, 17 Dec 2026) – index.html v2 implements all of it
motion.js exports AM.MS (the spec: spring stiffness 260 / damping 28 / mass 1; easings standard [.22,1,.36,1],
cinematic [.65,0,.35,1], reveal [.16,1,.3,1]; durations micro .18, press .25, shapeMorph .45, textReveal .65,
sceneTransition 1.2, cinematicReveal 1.8; button .96 → .94 → 1, radius 999; glass opacity .12, blur 28, saturation 1.6,
border .28, highlight .35; type letter-spacing -.045em, line-height 1.05, reveal offset 24 px, stagger .06 s;
depth fg 1.0 / mid .55 / bg .2) plus AM.springP (physical spring), AM.bez/AM.E (cubic-bezier), AM.press (button press),
AM.checkSVG/checkAt (animated checkmark), AM.icon (monochrome SF-style SVG icons).
What the example video does with it:
- ONE continuous camera path (CK keyframes, cinematic easing between shots, standard easing on long drifts) – no hard cuts, no white flashes.
  Hook → 3D is a match/dolly transition (phone zooms + blurs away while the 3D scene sharpens from blur).
- Parallax: far gradient backdrop plane (bg), objects (mid), soft foreground bokeh sprites (fg); captions drift slightly with the camera.
- Spatial typography: big 3D title planes behind the hero object (the mic partly covers "LYRIA 4").
- Captions: word-by-word mask reveal + blur 8→0 + 24 px rise, 0.06 s stagger (reveal easing).
- Dynamic-Island glass panel (#isl) that morphs circle ↔ capsule ↔ card with the spring (shapeMorph) and hosts the interactions:
  slider with velocity-tilt tooltip + counter, segmented control with pill glide, origin-aware menu from a circular icon button,
  toggles with squash, button press → progress bar → checkmark, liquid heart, animated checkmarks. Glass = refraction pass + tint .12 + blur 28 + saturate 1.6 + border/highlight.
- Contextual glass tooltip anchored to a 3D object (#tip, "18+ only"), glass circular number buttons with a highlight that glides 1→2→3 in the CTA.
- Object morphing: the swapped instrument bar shrinks into the floor while the new one grows from the same spot.
- Every interaction has a sound: click on presses/toggles, soft tick on each island morph, chime on checkmarks.
