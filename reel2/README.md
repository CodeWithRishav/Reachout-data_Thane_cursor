# Clinical Establishments Act reel (editable project)

HyperFrames composition (HTML + GSAP) for the 92.6 s, 1080x1920, 30 fps reel. Deliverables are in `deliverables/`.

Rebuild:

    python3 tts.py "+3%"              # narration per sentence (edge-tts, hi-IN-MadhurNeural), from script.py
    python3 timing.py                 # voiceover_raw.wav + timing.json (scene + word times)
    python3 build.py                  # index.html (with subtitles); --clean for index_clean.html; --cover for cover/index.html
    python3 mix.py && python3 srt.py  # music + SFX mix, SRT
    npx hyperframes@0.8.34 render -o work/r/main.mp4 --quality high
    npx hyperframes@0.8.34 render -c index_clean.html -o work/r/clean.mp4 --quality high
    ffmpeg -i work/r/main.mp4 -i work/final_audio.wav -c:v copy -c:a aac -b:a 192k -shortest out.mp4

Scene lengths and animation cues follow the narration word times. Law facts: passed 16/17 Dec 2026; replaces the 1949 Nursing Homes Act on commencement (date not yet notified).
