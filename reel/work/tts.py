import asyncio, edge_tts, json, sys
RATE = sys.argv[1] if len(sys.argv)>1 else "+0%"
VOICE = sys.argv[2] if len(sys.argv)>2 else "hi-IN-MadhurNeural"
S = [
"जब तक आप सोच रहे हैं, आपके आस-पास के clinics अपनी online presence improve कर रहे हैं.",
"Maharashtra के नए Clinical Establishments Bill में, healthcare rates को clearly display करने के provisions हैं.",
"Marathi, Hindi और English में, rates और services की information accessible रखना, patients के लिए helpful हो सकता है.",
"आज patients, appointment लेने से पहले, Google पर clinics compare कर सकते हैं.",
"अगर doctor details, services या fees, online clear नहीं हैं, तो patient किसी दूसरे clinic को choose कर सकता है.",
"एक professional website पर, doctor profiles, services, rates और appointment booking, सब एक जगह दिखा सकते हैं.",
"अपने clinic, hospital या lab की website बनवानी है? अभी DM करें, या bio link से contact करें.",
]
async def one(i, t):
    c = edge_tts.Communicate(t, VOICE, rate=RATE, boundary="WordBoundary")
    ev=[]
    with open(f"work/vo/s{i+1}.mp3","wb") as f:
        async for ch in c.stream():
            if ch["type"]=="audio": f.write(ch["data"])
            elif ch["type"]=="WordBoundary": ev.append({"t":ch["offset"]/1e7,"d":ch["duration"]/1e7,"w":ch["text"]})
    json.dump(ev, open(f"work/vo/s{i+1}.json","w"), ensure_ascii=False)
async def main():
    for i,t in enumerate(S): await one(i,t)
asyncio.run(main())
