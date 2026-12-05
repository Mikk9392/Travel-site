# Video templates (AI news shorts)
Templates for Mikkel's AI-news Shorts/Reels. Not part of the travel site.
- tpl/studio-beige: NEWEST (5 Dec 2026) beige clay-3D + Liquid Glass design (glass post-pass shader), 2x supersampled render (render.py/shot.py/thumb.py inside), mix: sidechain duck + loudnorm -14 LUFS
- tpl/studio-coding: newest 3-pedestal "which tool should you buy" template (index.html, vo.py, place.py, audio.py, thumb.py)
- tpl/studio-ai3: same format, ChatGPT/Claude/Gemini version
- tpl/space: Nvidia-in-space news template (single object + Earth)
- tpl/tools: render.py (Playwright -> ffmpeg), shot.py (test frames), mont.py (contact sheet), Montserrat font (OFL)
- tpl/setup.sh: installs three.js, Kokoro TTS model, Playwright
Paths in vo.py point to /home/claude/tts/ (setup.sh puts the model in <workdir>/tts). index.html imports ./node_modules/three.
