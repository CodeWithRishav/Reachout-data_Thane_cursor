import asyncio, edge_tts, json, sys
from script import SENT
RATE = sys.argv[1] if len(sys.argv) > 1 else "+0%"
VOICE = "hi-IN-MadhurNeural"
async def one(i, t):
    c = edge_tts.Communicate(t, VOICE, rate=RATE, boundary="WordBoundary")
    ev = []
    with open(f"work/vo/s{i}.mp3", "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary": ev.append({"t": ch["offset"]/1e7, "d": ch["duration"]/1e7, "w": ch["text"]})
    json.dump(ev, open(f"work/vo/s{i}.json", "w"), ensure_ascii=False)
    return len(ev)
async def main():
    for i, (_, r, d) in enumerate(SENT):
        for attempt in range(6):
            try:
                n = await one(i, d); break
            except Exception as e:
                print('retry', i, type(e).__name__); await asyncio.sleep(3 + attempt * 3)
        print(i, n, len(r.split()), '' if n == len(r.split()) else '<<< MISMATCH')
asyncio.run(main())
