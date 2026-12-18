# tpl-cinematic – Mikkel's standard from 18 Dec 2026 ("Den nye video er lige som den skal være!!")
Example: 2026-12-18-lyria-cinematic-redesign.mp4 (Lyria 4). Two videos a day are made with this (15:00 and 20:00 Vietnam).

## What makes it work (copy this recipe for every new story)
1. ONE real-feeling place, filmed by ONE continuous camera: a daylight studio/desk room (scene.js buildSet): herringbone parquet, warm plaster wall,
   low warm sun through a side window (mullion + plant shadows on the wall), walnut desk, oak slat panel, CC0 furniture/plants, HDRI reflections,
   AgX tonemapping, GTAO, real depth of field. Same look as Mikkel's two references (laptop/phone on a dark walnut desk, warm window light).
2. ONE physical/visual element connects every scene and transforms (in Lyria: a thread of sound: mic → threads → guitar strings → piano stems →
   speakers → phone). Pick the element that fits the story (light, paper, a message bubble trail, a cable, a waveform, a price tag thread …).
   Transformations take 1.2–2.5 s, objects reveal in 0.8–1.4 s, camera moves 2–4 s, important compositions hold 2–4 s. Let things settle.
3. Real objects, not UI cards: phone/laptop with a live screen (canvas texture drawn like a real app; names + colours only, no logos), instruments,
   speakers etc. Download extra CC0 models/textures from Poly Haven (api.polyhaven.com/files/<id> → gltf 1k; send a User-Agent header).
   Build anything missing procedurally with PBR (RoundedBoxGeometry, LatheGeometry, Extrude), never flat cards. Liquid-glass only as a small
   physical object in the scene when it carries information (e.g. the "Track length 5:00" glass card standing on the desk).
4. Typography: big serif captions (Playfair Display, uppercase, keyword in italic warm tone), whole sentence stays while its words reveal with the
   voice; eyebrow line ("01 — HUM IT"). Ink switches dark (#241d17) on light backgrounds, warm white on dark (film.js ui(), list D of time ranges).
   Spatial typography: a word/brand as lettering on the wall that receives the window shadows.
5. Calm pacing: voice lines with 0.7 s pauses (vo.py), ~30–36 s total. Ending: hero product shot that settles, glass "Comment 1, 2 or 3" pill,
   fade to dark with @ainewsyoumissed (like the references).
6. Sound: audio.py – warm piano/pad chords, soft pulse when the story "builds", object sounds in sync (plucks, piano notes, ticks, chimes, whooshes on
   camera moves). Mix with the standard sidechain/loudnorm chain.

## Files
scene.js  set + objects (buildSet) and kit: makeLaptop(), makePhone(), loadPH(id,pos,rotY,scale)
film.js   THE STORY: LINES (captions = narration), camera keyframes K [t,pos,target,focus,aperture,fov] on a Catmull-Rom path,
          connecting element (strands*), object animations, phone screen drawing, caption/CTA/fade UI. Rewrite per story.
main.js   renderer + passes; window.renderAt(t). index.html = fonts/UI layers.
vo.py     voice first (Kokoro am_michael, speed 1.25, gaps) → vo.wav + timing.json (dur used by render.py)
shot.py   test frames: python3 shot.py 0.5 3.2 …  (≈3 s/frame at DPR 1)
render.py full render (DPR 1.5, ≈6 s/frame on 2 CPUs ≈ 100 min for 34 s). Partial re-render: START=a END=b python3 render.py → patch.mp4;
          python3 splice.py a  → replaces that part of video_noaudio.mp4 (use this for QA fixes instead of a 2nd full render).
qa.py     python3 qa.py final.mp4 0.0 0.6 … → qa/sheetN.jpg (look at every sheet)
thumb.py  cover: rendered hero frame + serif question title. Then the Instagram-safe final mux (see daily task prompt).
Assets: assets/ (Poly Haven CC0: herringbone_parquet, grey_plaster_02, grey_oak_veneer_01, black_walnut_veneer_01, jersey_melange,
european_walnut_veneer_04, art_studio.hdr, lythwood_lounge.hdr, potted_plant_02, mid_century_lounge_chair, desk_lamp_arm_01, side_table_01).
Fonts: Playfair Display + Inter (OFL). Needs node_modules three@0.170.0 (setup.sh) and Kokoro (setup.sh).
