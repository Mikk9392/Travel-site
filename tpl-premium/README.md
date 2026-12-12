# tpl-premium (12 Dec 2026) – Mikkel's approved standard look ("Mercedes, not Citroën")
Sand/beige studio, soft pebbled-leather materials with stitching (pedestals, toys), satin ribbon,
leather price tags with brass eyelet + light cord (no black corners/strings), champagne card,
HDRI light (assets/studio.hdr) + Neutral tonemapping, camera pack (handheld drift, motion blur in
MB_RANGES, light lens CA + vignette, film grain), Liquid Glass chips, centered captions with smooth
brown 3D edge, exploded-view phone hook (HTML/CSS 3D), green stat card, real Mixkit SFX (assets/sfx).
Example: 2026-12-12 "Free AI for students" (Gemini / ChatGPT / Perplexity).
Use: copy this folder to a work dir, symlink node_modules (three@0.170.0), edit vo.py lines -> python3 vo.py
-> python3 place.py -> update CAPS + scene times in index.html -> shot.py test frames (check at full res:
no black edges, everything centred/straight) -> render.py (DPR 2, ~45 min) -> audio.py -> mix -> thumb.py.
Re-encode the final mp4 with -preset slow -crf 21 -tune grain (GitHub limit 100 MB).
