# tpl-cinematic (18 Dec 2026) – cinematic product-film redesign of the Lyria 4 video
One continuous camera through a daylight recording studio; sound is the connecting element
(hum from a condenser mic → threads of sound → guitar strings → piano stems → phone app → product shot → fade to dark).
- Set: scene.js (CC0 Poly Haven textures/HDRI/models in assets/: herringbone parquet, plaster, oak, walnut, jersey; art_studio HDRI;
  potted plant, lounge chair, desk lamp) + procedural PBR instruments (perforated condenser mic, guitar with real strings,
  61-key keyboard with moving keys, studio monitors with moving cones, phone with live app screen).
- Light: low warm sun through a side window (mullion/leaf shadows on the plaster wall), window RectAreaLight, HDRI reflections, AgX tonemapping, GTAO, real depth of field (BokehPass).
- Story/timeline: film.js (camera keyframes K with Catmull-Rom path, strands, phone screen, captions). Captions = narration, serif (Playfair Display), ink switches dark/light by background.
- Render: render.py (DPR 1.5, ~6 s/frame on 2 CPUs ≈ 100 min for 34.6 s). audio.py = piano/pad/Karplus-Strong guitar + synced SFX.
