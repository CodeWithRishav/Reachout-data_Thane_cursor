import asyncio, edge_tts
async def main():
    c = edge_tts.Communicate("जब तक आप सोच रहे हैं, आपके आस-पास के clinics अपनी online presence improve कर रहे हैं.", "hi-IN-MadhurNeural", rate="-3%", boundary="WordBoundary")
    ev=[]
    with open("work/vo/test.mp3","wb") as f:
        async for ch in c.stream():
            if ch["type"]=="audio": f.write(ch["data"])
            elif ch["type"] in ("WordBoundary","SentenceBoundary"): ev.append(ch)
    print(ev[:5], len(ev))
asyncio.run(main())
