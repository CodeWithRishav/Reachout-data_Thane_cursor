# Maharashtra Clinics reel (editable project)

HyperFrames composition (HTML + GSAP) for the 49.8 s, 1080x1920, 30 fps reel. Deliverables are in `deliverables/`.

Rebuild:

    python3 work/tts.py "+18%"        # narration per sentence (edge-tts, hi-IN-MadhurNeural)
    python3 timing.py                 # voiceover.wav + timing.json (scene + word times)
    python3 build.py                  # index.html (with subtitles); --clean for no subtitles; --cover for the cover
    python3 build.py && python3 mix.py && python3 srt.py   # SFX cues, music + mix, SRT
    npx hyperframes@0.8.34 render -o renders/subs_silent.mp4 --quality high
    npx hyperframes@0.8.34 render -c index_clean.html -o renders/clean_silent.mp4 --quality high
    ffmpeg -i renders/subs_silent.mp4 -i work/final_audio.wav -c:v copy -c:a aac -b:a 192k -shortest out.mp4

Edit copy, colours and motion in `build.py`; scene timing follows the narration automatically.
