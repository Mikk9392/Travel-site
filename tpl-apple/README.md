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
