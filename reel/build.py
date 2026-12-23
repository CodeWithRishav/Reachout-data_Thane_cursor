#!/usr/bin/env python3
"""Maharashtra Clinics reel: writes index.html (HyperFrames composition: HTML + one paused GSAP timeline).

python3 build.py            index.html with synchronized subtitles
python3 build.py --clean    index_clean.html without subtitles
python3 build.py --safe     adds a red Instagram safe-zone guide (snapshots only)
python3 build.py --cover    cover.html (1080x1920 still, not a video)

Scene boundaries and word times come from timing.json (written by timing.py from the real voiceover).
"""
import json
import os
import sys

CLEAN = '--clean' in sys.argv
SAFE = '--safe' in sys.argv
COVER = '--cover' in sys.argv

TM = json.load(open('timing.json', encoding='utf-8'))
DUR = TM['total']
SC = {s['n']: (s['a'], s['b']) for s in TM['scenes']}
SENT = {s['i']: s for s in TM['sentences']}

IVORY, LIGHT, CARD, INK = '#ECE8DF', '#F3F0E8', '#FAF9F5', '#101410'
GREEN, CHAR, DCARD, GOLD, RED, SUBBG, WHITE = '#145B43', '#11191C', '#20292D', '#B99A68', '#A34237', '#252625', '#F8F7F2'

TW = []


def js(d):
    return json.dumps(d, ensure_ascii=False)


def q(sel):
    return json.dumps(sel)


def SETUP(sel, **v):
    TW.append(f"gsap.set({q(sel)},{js(v)});")


def FT(sel, frm, to, at, dur=.5, ease='power3.out', stagger=None):
    t = dict(to)
    t.update(duration=dur, ease=ease, immediateRender=False)
    if stagger:
        t['stagger'] = stagger
    TW.append(f"gsap.set({q(sel)},{js(frm)});")
    TW.append(f"tl.fromTo({q(sel)},{js(frm)},{js(t)},{at:.3f});")


def TO(sel, to, at, dur=.4, ease='power2.inOut'):
    t = dict(to)
    t.update(duration=dur, ease=ease)
    TW.append(f"tl.to({q(sel)},{js(t)},{at:.3f});")


def SET(sel, v, at):
    TW.append(f"tl.set({q(sel)},{js(v)},{at:.3f});")


def rise(sel, at, dur=.5, y=34, blur=6):
    FT(sel, {'opacity': 0, 'y': y, 'filter': f'blur({blur}px)'}, {'opacity': 1, 'y': 0, 'filter': 'blur(0px)'}, at, dur)


# --------------------------------------------------------------------------------------------- HTML helpers
def chrome(n, label, dark=False):
    return (f'<div class="chrome{" dk" if dark else ""}"><span class="mono dim">MH — 2026</span>'
            f'<span class="mono lab" id="lb{n}">{label}</span><span class="mono dim">0{n} / 07</span></div>'
            f'<div class="prog{" dk" if dark else ""}"><u></u><i id="pf{n}"></i></div>')


def scene(n, inner, dark=False, extra_bg=''):
    return (f'<div class="scene{" dark" if dark else ""}" id="sc{n}"><div class="bg"></div>'
            f'<div class="grid"></div><div class="shade"></div><div class="grain"></div>{extra_bg}'
            f'{chrome(n, LABELS[n], dark)}{inner}</div>')


LABELS = {1: 'MAHARASHTRA · CLINIC CHECK', 2: 'MAHARASHTRA · HEALTHCARE POLICY', 3: 'ILLUSTRATIVE RATE CARD',
          4: 'PATIENT SEARCH · TODAY', 5: 'THE INFORMATION GAP', 6: 'THE WEBSITE SOLUTION', 7: 'READY TO GO ONLINE?'}

CHECK = ('<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M6 12.5l4 4 8-9" fill="none" stroke="#fff" '
         'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ARROW = '<span class="arr">→</span>'


def head(n, l1, l2, top=330, cls1='sans', cls2='serif g', size=92, dark=False):
    c1 = 'w' if dark else ''
    return (f'<div class="head" id="h{n}" style="top:{top}px;font-size:{size}px">'
            f'<div class="ln {cls1} {c1}"><span>{l1}</span></div><div class="ln {cls2}"><span>{l2}</span></div></div>')


# ============================================================================================ SCENES
def pin(pid, x, y, name, sub, kind='on'):
    col = '#145B43' if kind == 'on' else '#9a9d96'
    svg = (f'<svg viewBox="0 0 40 52" width="46" height="60"><path d="M20 2C10 2 2 10 2 20c0 14 18 30 18 30s18-16 18-30C38 10 30 2 20 2z" '
           f'fill="{col}"/><circle cx="20" cy="20" r="7.5" fill="#FAF9F5"/></svg>')
    return (f'<div class="pin {kind}" id="{pid}" style="left:{x}px;top:{y}px"><i class="ripple"></i><i class="ring"></i>{svg}'
            f'<div class="ptag"><b>{name}</b><span>{sub}</span></div></div>')


S1 = head(1, 'Nearby clinics', 'already went online.', size=96) + '''
<div class="map" id="map">
  <svg class="roads" viewBox="0 0 960 650" preserveAspectRatio="none">
    <rect x="620" y="330" width="250" height="90" rx="14" fill="rgba(20,91,67,.12)"/>
    <path d="M-20 520 C160 470 300 560 520 520 S820 440 980 470" stroke="rgba(110,150,150,.20)" stroke-width="46" fill="none"/>
    <g fill="none" stroke="#FAF9F5" stroke-linecap="round">
      <path d="M-20 215 C200 195 320 255 520 235 S820 175 980 205" stroke-width="20"/>
      <path d="M170 -20 C195 160 140 320 205 670" stroke-width="20"/>
      <path d="M650 -20 L700 670" stroke-width="16"/>
      <path d="M-20 400 L980 350" stroke-width="12"/>
      <path d="M420 -20 L440 670" stroke-width="9"/><path d="M-20 90 L980 62" stroke-width="9"/>
      <path d="M860 -20 L880 670" stroke-width="9"/><path d="M-20 300 L980 280" stroke-width="7"/>
    </g>
  </svg>
  <div class="maplab mono"><i></i>NEARBY · ONLINE <span class="cnt"><u id="c0">00</u><u id="c1">01</u><u id="c2">02</u><u id="c3">03</u></span></div>
''' + pin('pinA', 110, 120, 'Medilife Clinic', 'Website · Online') \
    + pin('pinB', 560, 105, 'Sahyadri Care Clinic', 'Website · Online') \
    + pin('pinC', 640, 262, 'Lotus Family Clinic', 'Website · Online') \
    + pin('pinY', 250, 262, 'Your Clinic', 'Consultation fees unavailable<br>No website listed', 'off') + '''
  <div class="sheet" id="sheet">
    <div class="lav g">SC</div>
    <div class="lbody"><div class="lname">Sahyadri Care Clinic</div>
      <div class="lsub"><i class="dot"></i>Doctor profiles available</div>
      <div class="lsub"><i class="dot"></i>Services and fees listed</div></div>
    <div class="lbtn" id="s1btn">Book Appointment ''' + ARROW + '''</div>
  </div>
</div>'''

S2 = head(2, 'Clinical Establishments', 'Bill, 2026.', size=70, top=322) + '''
<div class="mark26" id="mark26">2026</div>
<div class="led" id="led">
  <div class="ledtop"><span class="mono">MAHARASHTRA</span><span class="mono">POLICY BRIEF · 2026</span></div>
  <div class="rule" id="lr0"></div>
  <div class="ledsub" id="ledsub">Proposed rate transparency provisions</div>
  <div class="spine" id="spine"></div>
  <div class="lrow" id="lrow1"><i class="node"><em class="ck">''' + CHECK + '''</em></i><b class="mono">01</b><span>Private Hospitals</span></div>
  <div class="rule thin" id="lr1"></div>
  <div class="lrow" id="lrow2"><i class="node"><em class="ck">''' + CHECK + '''</em></i><b class="mono">02</b><span>Clinics &amp; Nursing Homes</span></div>
  <div class="rule thin" id="lr2"></div>
  <div class="lrow" id="lrow3"><i class="node"><em class="ck">''' + CHECK + '''</em></i><b class="mono">03</b><span>Diagnostic Laboratories</span></div>
  <div class="rule" id="lr3"></div>
  <div class="ledfoot" id="ledfoot"><span class="status mono"><i></i>LEGISLATIVE UPDATE</span><span class="mono dim">PROPOSED PROVISIONS</span></div>
</div>'''


def tpanel(i, glyph, lang, labels, prices, fam=''):
    return (f'<div class="tp" id="tp{i}"><i class="glyph dv">{glyph}</i><div class="tlang {fam}">{lang}</div>'
            f'<div class="tlab {fam}">{labels[0]}</div><b class="price big">{prices[0]}</b><div class="tsep"></div>'
            f'<div class="tlab {fam}">{labels[1]}</div><b class="price big">{prices[1]}</b></div>')


S3 = head(3, 'Displayed clearly in', 'three languages.', size=84, top=322) + '''
<div class="tri">''' + tpanel(1, 'म', 'मराठी', ('रुग्ण तपासणी शुल्क', 'रक्त तपासणी (CBC)'), ('₹500', '₹450'), 'dv') \
    + tpanel(2, 'हि', 'हिन्दी', ('परामर्श शुल्क', 'रक्त जाँच (CBC)'), ('₹500', '₹450'), 'dv') \
    + tpanel(3, 'En', 'English', ('Consultation Fee', 'Blood Test (CBC)'), ('₹500', '₹450')) + '''
</div><div class="mono foot" id="s3foot">SAMPLE PRICES · FICTIONAL · FOR DEMONSTRATION</div>'''

S4 = head(4, '<span><span class="w">The</span> <span class="serifgold">bigger loss?</span></span>', '', size=96, top=330, cls1='sans w', cls2='hide') + '''
<div class="search" id="search"><svg viewBox="0 0 24 24" width="34" height="34"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="#B99A68" stroke-width="2.4"/><path d="M15.5 15.5L21 21" stroke="#B99A68" stroke-width="2.4" stroke-linecap="round"/></svg>
  <span class="typed" id="typed">''' + ''.join(f'<s id="ty{k}">{c if c != " " else "&nbsp;"}</s>' for k, c in enumerate('clinic near me')) + '''</span><i class="caret" id="caret"></i></div>
<div class="tbl" id="tbl">
  <div class="hlcol" id="hlcol"></div>
  <div class="trow thead" id="th"><span class="mono tiny">COMPARE</span><b class="tha">Sahyadri Care</b><b class="thb">Your Clinic</b></div>
  <div class="trow" id="tr1"><span>Clinic information</span><em class="ck">''' + CHECK + '''</em><i class="dash">—</i></div>
  <div class="trow" id="tr2"><span>Doctor details</span><em class="ck">''' + CHECK + '''</em><i class="dash">—</i></div>
  <div class="trow" id="tr3"><span>Consultation fees</span><em class="ck">''' + CHECK + '''</em><i class="dash">—</i></div>
  <div class="trow" id="tr4"><span>Appointment options</span><em class="ck">''' + CHECK + '''</em><i class="dash">—</i></div>
  <div class="tnote" id="tnote">Details unavailable</div>
</div>'''

S5 = head(5, 'Missing details?', 'Missed opportunities.', size=84, top=322, cls1='sans w', cls2='serif gold') + '''
<div class="pg" id="pg">
  <div class="layer miss" id="lmiss">
    <div class="pgtop"><span class="mono tiny">CLINIC PROFILE · PUBLIC VIEW</span><span class="chip red mono"><i></i>INCOMPLETE</span></div>
    <div class="prow" id="pm1"><i class="rdot"></i><div class="dt"><span class="mono tiny">01</span>Doctor details</div><b class="dna">Not available</b></div>
    <div class="prow" id="pm2"><i class="rdot"></i><div class="dt"><span class="mono tiny">02</span>Consultation fees</div><b class="dna">Unclear</b></div>
    <div class="prow" id="pm3"><i class="rdot"></i><div class="dt"><span class="mono tiny">03</span>Appointment booking</div><b class="dna">Not available</b></div>
  </div>
  <div class="layer ok" id="lok">
    <div class="pgtop"><span class="mono tiny">CLINIC PROFILE · PUBLIC VIEW</span><span class="chip cream mono"><i></i>READY TO CONNECT</span></div>
    <div class="prow"><em class="ck w">''' + CHECK + '''</em><div class="dt"><span class="mono tiny">01</span>Doctor profiles</div></div>
    <div class="prow"><em class="ck w">''' + CHECK + '''</em><div class="dt"><span class="mono tiny">02</span>Clear service information</div></div>
    <div class="prow"><em class="ck w">''' + CHECK + '''</em><div class="dt"><span class="mono tiny">03</span>Easy appointment requests</div></div>
  </div>
  <div class="sl" id="slider"><i></i></div>
</div>'''

PHONE = '''
<div class="stage3d" id="stage6"><div class="phone" id="phone"><div class="screen">
  <div class="island"></div>
  <div class="sbar"><b>9:41</b><span>5G ▪▪▪</span></div>
  <div class="shead"><i class="logo">S</i><b>Sahyadri Care Clinic</b></div>
  <div class="snav"><span class="nv on">Home</span><span class="nv">Services</span><span class="nv">Doctors</span>
    <div class="lang"><i class="lpill" id="lpill"></i><span id="lg0" class="dv">मराठी</span><span id="lg1" class="dv">हिन्दी</span><span id="lg2">EN</span></div></div>
  <div class="vp"><div class="page" id="page">
    <div class="hero pi"><span class="mono tiny">DOCTOR-LED CARE</span><div class="serif">Doctor-led care</div><div class="hs">Fees, timings and appointments in one place</div></div>
    <div class="docp pi"><i class="dav">AD</i><div><b>Dr. Anjali Deshmukh</b><span>General Physician · Sample profile</span></div></div>
    <div class="tiles">
      <div class="tile pi"><b class="mono">01</b>Doctor Profiles</div>
      <div class="tile pi"><b class="mono">02</b>Consultation Fees</div>
      <div class="tile pi"><b class="mono">03</b>Clinic Services</div>
      <div class="tile pi"><b class="mono">04</b>Location &amp; Timings</div></div>
    <div class="rates pi"><div class="rtop mono tiny">SAMPLE RATES</div>
      <div class="rr"><span><u id="r0en">OPD Consultation</u><u id="r0mr" class="dv">ओपीडी सल्लामसलत</u><u id="r0hi" class="dv">ओपीडी परामर्श</u></span><b>₹500</b></div>
      <div class="rr"><span><u id="r1en">CBC Test</u><u id="r1mr" class="dv">सीबीसी चाचणी</u><u id="r1hi" class="dv">सीबीसी जाँच</u></span><b>₹450</b></div></div>
    <div class="loc pi"><span class="mono tiny">LOCATION &amp; TIMINGS</span><b>Pune, Maharashtra</b><em>Mon–Sat · 9:00 AM – 7:00 PM</em></div>
  </div></div>
  <div class="pfoot"><div class="bookbtn" id="bookbtn">Book Appointment ''' + ARROW + '''</div></div>
</div></div></div>
<div class="flab l" id="fl0"><span class="mono">01</span>Trilingual Information<i class="conn"></i></div>
<div class="flab r" id="fl1"><span class="mono">02</span>Easy Rate Updates<i class="conn"></i></div>
<div class="flab l" id="fl2"><span class="mono">03</span>Mobile Booking<i class="conn"></i></div>'''

S6 = head(6, 'Clean, fast,', 'and easy to use.', size=80, top=300) + PHONE

S7 = '''<div class="rad"></div>
<div class="cta">
  <div class="head" id="h7" style="position:relative;top:0;font-size:112px"><div class="ln sans w"><span>Build your</span></div><div class="ln serif gold"><span>clinic website.</span></div></div>
  <div class="support" id="support">For clinics, hospitals &amp; diagnostic labs</div>
  <div class="ctabtn" id="ctabtn">Contact me ''' + ARROW + '''</div>
  <div class="dm" id="dm"><i class="dmav">a</i><span>Message anlytic.in</span><b class="send" id="send"><i class="sring"></i><svg viewBox="0 0 24 24" width="26" height="26"><path d="M4 12l16-8-6 16-3-7z" fill="#11191C"/></svg></b></div>
  <div class="rule2 dkr" id="r7a"></div>
  <div class="brand" id="brand"><span class="wm">anlytic<em>.</em>in</span><span class="mono">+91 7240710723</span></div>
  <div class="mono bottomlab" id="bottomlab">SEND A DM · LINK IN BIO</div>
</div>'''

# ============================================================================================ SUBTITLES
SUBS = {
    1: [(0, 5, 'Jab tak aap soch rahe hain…'), (6, 9, 'aapke aas-paas ke clinics'), (10, 16, 'apni [[online presence]] improve kar rahe hain.')],
    2: [(0, 6, 'Maharashtra ke naye [[Clinical Establishments Bill]] mein'), (7, 15, '[[healthcare rates]] ko clearly display karne ke provisions hain.')],
    3: [(0, 4, '[[Marathi, Hindi aur English]] mein'), (5, 11, 'rates aur services ki information accessible rakhna'), (12, 18, 'patients ke liye helpful ho sakta hai.')],
    4: [(0, 5, 'Aaj patients appointment lene se pehle'), (6, 12, '[[Google]] par clinics compare kar sakte hain.')],
    5: [(0, 5, 'Agar doctor details, services ya fees'), (6, 9, '[[online clear nahi]] hain…'), (10, 19, 'toh patient kisi [[doosre clinic]] ko choose kar sakta hai.')],
    6: [(0, 3, 'Ek [[professional website]] par'), (4, 7, 'doctor profiles, services, rates'), (8, 10, 'aur [[appointment booking]]'), (11, 16, 'sab ek jagah dikha sakte hain.')],
    7: [(0, 8, 'Apne clinic, hospital ya lab ki website banwani hai?'), (9, 11, 'Abhi [[DM karein]]'), (12, 17, 'ya bio link se contact karein.')],
}
DARK_SCENES = {4, 5, 7}
SUBLIST = []


def subs():
    html = []
    for si, chunks in SUBS.items():
        W = SENT[si]['words']
        for k, (a, b, text) in enumerate(chunks):
            t0 = W[a]['t'] - .06
            t1 = (W[chunks[k + 1][0]]['t'] - .05) if k + 1 < len(chunks) else (W[b]['t'] + W[b]['d'] + .30)
            if k + 1 < len(chunks):
                t1 = max(t1, W[b]['t'] + W[b]['d'] + .02)
            sid = f'sub{si}_{k}'
            SUBLIST.append((round(t0 + .06, 3), round(t1, 3), text.replace('[[', '').replace(']]', '')))
            body = text.replace('[[', '<em>').replace(']]', '</em>')
            html.append(f'<div class="sub{" dk" if si in DARK_SCENES else ""}" id="{sid}"><span>{body}</span></div>')
            FT(f'#{sid}', {'opacity': 0, 'y': 14}, {'opacity': 1, 'y': 0}, t0, .2, 'power2.out')
            TO(f'#{sid}', {'opacity': 0, 'y': -6}, t1 - .16, .16, 'power1.in')
            SET(f'#{sid}', {'opacity': 0}, t1 + .01)
    return html


# ============================================================================================ ANIMATION
SFX = []   # (name, time, volume)


def sx(name, t, vol=1.0):
    SFX.append((name, round(t, 3), vol))


def build_timeline():
    H = .42   # headline enters after the transition slab has passed
    # ---- scene visibility + branded wipe transitions
    for n in range(1, 8):
        a, b = SC[n]
        SETUP(f'#sc{n}', opacity=1 if n == 1 else 0)
        rise(f'#lb{n}', a + H if n > 1 else .15, .5, 10, 0)
        FT(f'#pf{n}', {'width': f'{a / DUR * 100:.3f}%'}, {'width': f'{b / DUR * 100:.3f}%'}, a, b - a, 'none')
    SETUP('#wipe', x=-1160)
    for n in range(2, 8):
        a, _ = SC[n]
        col = '#11191C' if n in DARK_SCENES else '#145B43'
        edge = '#B99A68' if n in DARK_SCENES else '#ECE8DF'
        SET('#wipe', {'backgroundColor': col}, a - .34)
        SET('#wipe i', {'backgroundColor': edge}, a - .34)
        TW.append(f"tl.fromTo('#wipe',{{x:-1160}},{{x:0,duration:.30,ease:'power2.in',immediateRender:false}},{a - .30:.3f});")
        SET(f'#sc{n}', {'opacity': 1}, a)
        SET(f'#sc{n - 1}', {'opacity': 0}, a)
        TW.append(f"tl.fromTo('#wipe',{{x:0}},{{x:1160,duration:.38,ease:'power2.out',immediateRender:false}},{a:.3f});")
        sx('whoosh-short', a - .28, .35)

    # ---------------- scene 1: nearby clinics on a map
    a, b = SC[1]
    FT('#sc1 .bg,#sc1 .grid', {'opacity': 0}, {'opacity': 1}, 0, .7, 'power1.out')
    rise('#h1 .ln:nth-child(1) > span', .7, .5)
    rise('#h1 .ln:nth-child(2) > span', .95, .5)
    FT('#map', {'opacity': 0, 'y': 36, 'scale': .98}, {'opacity': 1, 'y': 0, 'scale': 1}, .55, .8, 'power3.out')
    SETUP('#c1,#c2,#c3', opacity=0)
    for pid, t, c in (('pinY', 1.5, None), ('pinA', 2.0, 'c1'), ('pinB', 2.5, 'c2'), ('pinC', 3.0, 'c3')):
        FT(f'#{pid} > svg', {'scale': 0, 'y': -46, 'opacity': 0}, {'scale': 1, 'y': 0, 'opacity': 1}, t, .55, 'back.out(2.4)')
        FT(f'#{pid} .ptag', {'opacity': 0, 'x': -14}, {'opacity': 1, 'x': 0}, t + .25, .45, 'power2.out')
        FT(f'#{pid} .ripple', {'scale': .2, 'opacity': .55}, {'scale': 2.6, 'opacity': 0}, t + .25, 1.0, 'power2.out')
        sx('pop', t, .45)
        if c:
            SET('#c0', {'opacity': 0}, t + .3)
            for k in range(1, 4):
                SET(f'#c{k}', {'opacity': 1 if f'c{k}' == c else 0}, t + .3)
    FT('#pinY .ring', {'scale': 1, 'opacity': .6}, {'scale': 1.9, 'opacity': 0}, 3.4, .9, 'power1.out')
    FT('#sheet', {'y': 240, 'opacity': 0}, {'y': 0, 'opacity': 1}, 3.55, .6, 'power3.out')
    sx('whoosh-short', 3.55, .45)
    FT('#map', {'scale': 1}, {'scale': 1.03}, 3.6, b - 3.6, 'sine.inOut')
    FT('#s1btn', {'scale': 1}, {'scale': .94}, 4.35, .1, 'power2.in')
    TO('#s1btn', {'scale': 1}, 4.45, .25, 'back.out(3)')
    sx('click-soft', 4.38, .45)

    # ---------------- scene 2: policy ledger
    a, b = SC[2]
    rise('#h2 .ln:nth-child(1) > span', a + H, .5)
    rise('#h2 .ln:nth-child(2) > span', a + H + .2, .5)
    FT('#mark26', {'opacity': 0, 'y': 40}, {'opacity': 1, 'y': -10}, a + .5, b - a - .5, 'sine.out')
    FT('#led .ledtop,#ledsub', {'opacity': 0, 'y': 14}, {'opacity': 1, 'y': 0}, a + .85, .5, 'power2.out', .15)
    FT('#lr0', {'scaleX': 0}, {'scaleX': 1}, a + .95, .7, 'power2.out')
    FT('#spine', {'scaleY': 0}, {'scaleY': 1}, a + 1.5, 1.5, 'power1.inOut')
    for i in range(3):
        t = a + 1.55 + i * .5
        FT(f'#lrow{i + 1}', {'opacity': 0, 'x': 40}, {'opacity': 1, 'x': 0}, t, .45, 'power3.out')
        FT(f'#lr{i + 1}', {'scaleX': 0}, {'scaleX': 1}, t + .1, .55, 'power2.out')
        FT(f'#lrow{i + 1} .node', {'backgroundColor': '#FAF9F5'}, {'backgroundColor': '#145B43'}, t + .25, .25)
        FT(f'#lrow{i + 1} .ck', {'scale': 0}, {'scale': 1}, t + .3, .35, 'back.out(3)')
        sx('click-soft', t + .3, .4)
    FT('#ledfoot', {'opacity': 0, 'y': 10}, {'opacity': 1, 'y': 0}, a + 3.3, .5, 'power2.out')
    sx('paper', a + .45, .55)

    # ---------------- scene 3: trilingual triptych
    a, b = SC[3]
    rise('#h3 .ln:nth-child(1) > span', a + H, .5)
    rise('#h3 .ln:nth-child(2) > span', a + H + .2, .5)
    for i, t in enumerate([.9, 1.4, 1.9]):
        FT(f'#tp{i + 1}', {'opacity': 0, 'y': 90, 'scale': .96}, {'opacity': 1, 'y': 0, 'scale': 1}, a + t, .6, 'power3.out')
        FT(f'#tp{i + 1} .glyph', {'opacity': 0, 'scale': .85}, {'opacity': 1, 'scale': 1}, a + t + .2, .7, 'power2.out')
        FT(f'#tp{i + 1} .price', {'backgroundPosition': '160% 0'}, {'backgroundPosition': '-60% 0'}, a + 3.4 + i * .3, .9, 'power2.inOut')
        sx('click', a + t + .25, .4); sx('whoosh-short', a + t, .22)
    FT('#s3foot', {'opacity': 0}, {'opacity': 1}, a + 2.7, .6, 'power1.out')

    # ---------------- scene 4: comparison table
    a, b = SC[4]
    SETUP('#sc4 .head .w', opacity=1)
    rise('#h4 .ln:nth-child(1) > span', a + H, .5)
    FT('#search', {'x': -700, 'opacity': 0}, {'x': 0, 'opacity': 1}, a + .65, .6, 'power3.out')
    sx('whoosh-short', a + .65, .3)
    SETUP('#sc4 .typed s', opacity=0)
    for k in range(14):
        t = a + 1.3 + k * .075
        SET(f'#ty{k}', {'opacity': 1}, t)
        sx('key', t, .5 if k % 2 else .42)
    TW.append(f"tl.fromTo('#caret',{{opacity:1}},{{opacity:0,duration:.01,repeat:9,repeatDelay:.4,yoyo:true,immediateRender:false}},{a + .9:.3f});")
    sx('chime', a + 2.4, .35)
    FT('#th', {'opacity': 0, 'y': 14}, {'opacity': 1, 'y': 0}, a + 2.35, .45, 'power2.out')
    for i in range(4):
        t = a + 2.65 + i * .27
        FT(f'#tr{i + 1}', {'opacity': 0, 'x': -40}, {'opacity': 1, 'x': 0}, t, .4, 'power3.out')
        FT(f'#tr{i + 1} .ck', {'scale': 0}, {'scale': 1}, t + .2, .3, 'back.out(3)')
        sx('tap', t + .15, .3)
    FT('#hlcol', {'opacity': 0, 'scaleY': .6}, {'opacity': 1, 'scaleY': 1}, a + 3.85, .55, 'power3.out')
    FT('#tnote', {'opacity': 0, 'y': 10}, {'opacity': .9, 'y': 0}, a + 4.1, .45, 'power2.out')

    # ---------------- scene 5: missing -> ready, before/after slider
    a, b = SC[5]
    rise('#h5 .ln:nth-child(1) > span', a + H, .5)
    rise('#h5 .ln:nth-child(2) > span', a + H + .25, .5)
    FT('#pg', {'opacity': 0, 'y': 30}, {'opacity': 1, 'y': 0}, a + .8, .6, 'power3.out')
    for i, t in enumerate([1.25, 2.0, 2.75]):
        FT(f'#pm{i + 1}', {'x': -560 if i % 2 == 0 else 560, 'opacity': 0, 'filter': 'blur(10px)'}, {'x': 0, 'opacity': 1, 'filter': 'blur(0px)'}, a + t, .6, 'power3.out')
        FT(f'#pm{i + 1} .rdot', {'scale': 0}, {'scale': 1}, a + t + .5, .3, 'back.out(3)')
        sx('whoosh-short', a + t, .22)
    SETUP('#lok', clipPath='inset(0px 880px 0px 0px)')
    SETUP('#slider', x=0, opacity=0)
    t0 = a + 4.7
    TW.append(f"tl.to('#slider',{{opacity:1,duration:.2}},{t0 - .15:.3f});")
    TW.append(f"tl.to('#lok',{{clipPath:'inset(0px 0px 0px 0px)',duration:1.0,ease:'power2.inOut'}},{t0:.3f});")
    TW.append(f"tl.to('#slider',{{x:880,duration:1.0,ease:'power2.inOut'}},{t0:.3f});")
    TW.append(f"tl.to('#slider',{{opacity:0,duration:.25}},{t0 + 1.0:.3f});")
    sx('impact-bass-1', t0, .3); sx('click', t0 + 1.05, .5)
    FT('#pg', {'boxShadow': '0 0 0 0 rgba(31,138,102,0)'}, {'boxShadow': '0 0 0 3px #1f8a66, 0 30px 70px -20px rgba(31,138,102,.55)'}, t0 + .9, .6, 'power2.out')

    # ---------------- scene 6: phone + scrolling site
    a, b = SC[6]
    rise('#h6 .ln:nth-child(1) > span', a + H, .5)
    rise('#h6 .ln:nth-child(2) > span', a + H + .2, .5)
    FT('#phone', {'y': 760, 'rotateY': -8, 'rotateX': 4, 'opacity': 0}, {'y': 0, 'rotateY': -2, 'rotateX': 1.5, 'opacity': 1}, a + .85, .7, 'power3.out')
    FT('#stage6', {'scale': 1}, {'scale': 1.045}, a + 1.6, b - a - 1.6, 'sine.inOut')
    sx('whoosh', a + .85, .5)
    FT('#phone .shead,#phone .snav', {'opacity': 0, 'y': 10}, {'opacity': 1, 'y': 0}, a + 1.55, .4, 'power2.out', .1)
    FT('#phone .pi', {'opacity': 0, 'y': 16}, {'opacity': 1, 'y': 0}, a + 1.9, .4, 'power3.out', .22)
    FT('#phone .pfoot', {'opacity': 0, 'y': 12}, {'opacity': 1, 'y': 0}, a + 2.0, .4)
    for i in range(7):
        sx('tap', a + 1.95 + i * .22, .25)
    FT('#page', {'y': 0}, {'y': -128}, a + 3.1, 2.4, 'power1.inOut')
    SETUP('#lpill', x=0)
    SETUP('#r0mr,#r1mr,#r0hi,#r1hi', opacity=0)
    SETUP('#lg0', color='#fff'); SETUP('#lg1,#lg2', color=INK)
    SET('#r0en,#r1en', {'opacity': 0}, a + 2.4)
    SET('#r0mr,#r1mr', {'opacity': 1}, a + 2.4)
    t1, t2 = a + 4.3, a + 5.2
    TO('#lpill', {'x': 50}, t1, .3, 'power3.out'); TO('#lg0', {'color': INK}, t1, .2); TO('#lg1', {'color': '#fff'}, t1, .2)
    SET('#r0mr,#r1mr', {'opacity': 0}, t1 + .12); SET('#r0hi,#r1hi', {'opacity': 1}, t1 + .12)
    TO('#lpill', {'x': 100, 'width': 36}, t2, .3, 'power3.out'); TO('#lg1', {'color': INK}, t2, .2); TO('#lg2', {'color': '#fff'}, t2, .2)
    SET('#r0hi,#r1hi', {'opacity': 0}, t2 + .12); SET('#r0en,#r1en', {'opacity': 1}, t2 + .12)
    sx('tap', t1, .35); sx('tap', t2, .35)
    for sel, t, d in [('#fl0', 2.4, -1), ('#fl1', 3.4, 1), ('#fl2', 4.6, -1)]:
        FT(sel, {'opacity': 0, 'x': 90 * d}, {'opacity': 1, 'x': 0}, a + t, .55, 'power3.out')
        FT(f'{sel} .conn', {'scaleX': 0}, {'scaleX': 1}, a + t + .3, .45, 'power2.out')
        sx('whoosh-short', a + t, .2)
    tb = a + 6.55
    FT('#bookbtn', {'scale': 1}, {'scale': .95}, tb, .1, 'power2.in')
    TO('#bookbtn', {'scale': 1}, tb + .1, .3, 'back.out(3)')
    sx('click-soft', tb + .05, .5)

    # ---------------- scene 7: CTA
    a, b = SC[7]
    rise('#h7 .ln:nth-child(1) > span', a + .55, .6, 40)
    rise('#h7 .ln:nth-child(2) > span', a + 1.0, .6, 40)
    rise('#support', a + 1.65, .5, 18)
    FT('#ctabtn', {'opacity': 0, 'scale': .92}, {'opacity': 1, 'scale': 1}, a + 2.1, .5, 'back.out(2)')
    FT('#dm', {'opacity': 0, 'y': 22}, {'opacity': 1, 'y': 0}, a + 2.6, .5, 'power3.out')
    FT('#r7a', {'scaleX': 0}, {'scaleX': 1}, a + 2.9, .8, 'power2.out')
    rise('#brand', a + 3.1, .5, 14)
    rise('#bottomlab', a + 3.4, .5, 10)
    sx('pop', a + 2.15, .5); sx('accent', a + .55, .55)
    ts = a + 3.9
    FT('#send .sring', {'scale': 1, 'opacity': .7}, {'scale': 2.4, 'opacity': 0}, ts, .9, 'power2.out')
    TW.append(f"tl.fromTo('#send .sring',{{scale:1,opacity:.7}},{{scale:2.4,opacity:0,duration:.9,ease:'power2.out',immediateRender:false}},{ts + 1.2:.3f});")
    TO('#ctabtn', {'boxShadow': '0 0 0 14px rgba(236,232,223,.10), 0 20px 50px -16px rgba(0,0,0,.6)'}, ts, .5)
    TO('#ctabtn', {'boxShadow': '0 0 0 0px rgba(236,232,223,0), 0 20px 50px -16px rgba(0,0,0,.6)'}, ts + .6, .6)
    sx('click-soft', ts, .4)
    FT('#sc7 .rad', {'opacity': .0}, {'opacity': 1}, a, 1.5, 'power1.out')
    TW.append(f"tl.set({{}},{{}},{DUR:.3f});")


# ============================================================================================ CSS
CSS = '''
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#ECE8DF}
body{font-family:'Inter','Noto Sans Devanagari',sans-serif;color:#101410;-webkit-font-smoothing:antialiased}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#ECE8DF}
.scene{position:absolute;inset:0;overflow:hidden}
.scene .bg{position:absolute;inset:0;background:#ECE8DF}
.scene.dark .bg{background:#11191C}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(16,20,16,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(16,20,16,.045) 1px,transparent 1px);background-size:72px 72px;background-position:0 12px}
.dark .grid{background-image:linear-gradient(rgba(248,247,242,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(248,247,242,.035) 1px,transparent 1px)}
.shade{position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 50% 42%,rgba(255,255,255,.35),rgba(0,0,0,0) 60%,rgba(60,50,30,.10) 100%)}
.dark .shade{background:radial-gradient(ellipse 85% 65% at 50% 40%,rgba(40,62,68,.38),rgba(0,0,0,0) 62%,rgba(0,0,0,.45) 100%)}
.grain{position:absolute;inset:0;opacity:.07;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .9 0'/></filter><rect width='260' height='260' filter='url(%23n)'/></svg>")}
.dark .grain{opacity:.10;mix-blend-mode:screen}
.mono{font-family:'IBM Plex Mono',monospace;font-weight:500;letter-spacing:.16em;text-transform:uppercase}
.sans{font-family:'Manrope','Noto Sans Devanagari',sans-serif;font-weight:800;letter-spacing:-.035em;line-height:1.02;color:#101410}
.serif{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600;letter-spacing:-.01em;color:#145B43}
.w{color:#F8F7F2!important}.gold{color:#B99A68!important}
.serifgold{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600;color:#B99A68;font-size:1.14em}
.dv{font-family:'Noto Sans Devanagari',sans-serif}
.arr{font-family:'Noto Sans Devanagari','DejaVu Sans',sans-serif;font-weight:700}

/* chrome */
.chrome{position:absolute;left:64px;right:64px;top:262px;height:30px;display:flex;justify-content:space-between;align-items:center;font-size:19px;color:#145B43}
.chrome .dim{opacity:.55;color:#101410;font-size:17px}
.chrome.dk{color:#B99A68}.chrome.dk .dim{color:#F8F7F2;opacity:.5}
.chrome .lab{position:absolute;left:0;right:0;text-align:center;font-size:20px}
.prog{position:absolute;left:64px;right:64px;top:236px;height:3px}
.prog u,.prog i{position:absolute;left:0;top:0;height:2px;display:block;text-decoration:none}
.prog u{width:100%;background:rgba(16,20,16,.14)}
.prog i{background:#145B43;width:0}
.prog.dk u{background:rgba(248,247,242,.16)}.prog.dk i{background:#B99A68}

/* headlines */
.head{position:absolute;left:0;right:0;text-align:center}
.head .ln{display:block;line-height:1.02;white-space:nowrap}
.head .ln.serif{font-size:1.14em;line-height:1.0;margin-top:2px}
.head .ln.hide{display:none}
.head .ln>span{display:inline-block}

/* shared cards */
.card,.lcard,.doc,.ccard,.dcard{box-shadow:0 26px 50px -22px rgba(16,20,16,.30),0 2px 7px rgba(16,20,16,.06)}
.ck{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:50%;background:#145B43;padding:7px;flex:none}
.ck svg{display:block;width:100%;height:100%}
.ck.w{background:rgba(255,255,255,.2)}
.rule{height:2px;background:#101410;transform-origin:0 50%;margin:0}
.rule.thin{height:1px;background:rgba(16,20,16,.22)}
.dim{opacity:.55}
.tiny{font-size:15px}
.status{display:inline-flex;align-items:center;gap:10px;background:#145B43;color:#F8F7F2;padding:10px 18px;border-radius:30px;font-size:15px}
.status i{width:9px;height:9px;border-radius:50%;background:#7fe0b8}
.lav{width:84px;height:84px;border-radius:50%;background:#E4E1D8;display:flex;align-items:center;justify-content:center;font:800 28px 'Manrope';color:#555;flex:none}
.lav.g{background:#145B43;color:#fff}
.lbody{flex:1}
.lname{font:800 36px 'Manrope';letter-spacing:-.02em;margin-bottom:8px}
.lsub{font-weight:500;font-size:25px;color:#44483f;margin-top:5px;display:flex;align-items:center;gap:12px}
.dot{width:12px;height:12px;border-radius:50%;background:#1f8a66;display:inline-block;flex:none}.dot.r{background:#a34237;opacity:.8}
.lbtn{background:#145B43;color:#fff;font:700 27px 'Manrope';border-radius:16px;padding:18px 26px;text-align:center;white-space:nowrap}

/* scene 1: map */
.map{position:absolute;left:60px;top:600px;width:960px;height:650px;border-radius:28px;background:#E3DFD4;overflow:hidden;border:1px solid rgba(16,20,16,.1);box-shadow:0 36px 70px -30px rgba(16,20,16,.4);transform-origin:50% 50%}
.roads{position:absolute;inset:0;width:100%;height:100%}
.maplab{position:absolute;left:28px;top:22px;display:flex;align-items:center;gap:12px;font-size:15px;background:#FAF9F5;padding:10px 18px;border-radius:30px;color:#145B43;box-shadow:0 8px 20px -10px rgba(16,20,16,.3);z-index:5}
.maplab i{width:9px;height:9px;border-radius:50%;background:#1f8a66}
.cnt{position:relative;display:inline-block;width:26px;height:20px;color:#101410}.cnt u{position:absolute;left:0;top:0;text-decoration:none}
.pin{position:absolute;width:46px;height:60px;z-index:3}
.pin>svg{position:relative;display:block;transform-origin:50% 100%;filter:drop-shadow(0 10px 8px rgba(16,20,16,.25))}
.pin .ripple{position:absolute;left:3px;top:6px;width:40px;height:40px;border-radius:50%;border:3px solid #1f8a66;opacity:0}
.pin.off .ripple{border-color:#a34237}
.pin .ring{position:absolute;left:-24px;top:-18px;width:94px;height:94px;border-radius:50%;border:2px dashed rgba(122,125,118,.7);opacity:0}
.pin.off .ring{opacity:.6}
.ptag{position:absolute;left:54px;top:2px;background:#FAF9F5;border-radius:14px;padding:10px 16px;white-space:nowrap;box-shadow:0 12px 24px -12px rgba(16,20,16,.4);border:1px solid rgba(16,20,16,.08)}
.ptag b{display:block;font:800 22px 'Manrope';letter-spacing:-.02em}
.ptag span{display:block;font:500 17px 'Inter';color:#145B43;margin-top:2px;line-height:1.3}
.pin.off .ptag{background:#D6D3CB}.pin.off .ptag b{color:#7a7d76}.pin.off .ptag span{color:#8b8e88}
.sheet{position:absolute;left:30px;right:30px;bottom:26px;height:176px;background:#FAF9F5;border-radius:24px;padding:24px 28px;display:flex;align-items:center;gap:24px;box-shadow:0 -10px 40px -14px rgba(16,20,16,.35);border:1px solid rgba(16,20,16,.08);z-index:6}
.sheet .lav{width:76px;height:76px}
.sheet .lname{font-size:32px}.sheet .lsub{font-size:22px}

/* scene 2: ledger */
.mark26{position:absolute;left:0;right:0;top:830px;text-align:center;font:800 470px/1 'Manrope';letter-spacing:-.06em;color:transparent;-webkit-text-stroke:2px rgba(20,91,67,.09)}
.led{position:absolute;left:90px;top:630px;width:900px}
.ledtop{display:flex;justify-content:space-between;font-size:16px;color:#145B43;margin-bottom:16px}
.ledsub{font:600 50px 'Cormorant Garamond';font-style:italic;color:#145B43;margin:22px 0 14px}
.lrow{position:relative;display:flex;align-items:center;gap:24px;height:118px;padding-left:2px}
.node{position:relative;z-index:2;width:48px;height:48px;border-radius:50%;background:#FAF9F5;border:2px solid #145B43;display:flex;align-items:center;justify-content:center;flex:none;margin-left:0}
.node .ck{width:28px;height:28px;padding:5px;background:transparent}
.lrow b{font-size:18px;color:#B99A68;width:34px;letter-spacing:.1em}
.lrow span{font:800 46px 'Manrope';letter-spacing:-.03em}
.spine{position:absolute;left:25px;top:158px;width:2px;height:256px;background:#145B43;transform-origin:50% 0;z-index:1}
.ledfoot{display:flex;justify-content:space-between;align-items:center;margin-top:24px;font-size:15px}

/* scene 3: triptych */
.tri{position:absolute;left:80px;top:590px;width:920px;height:600px}
.tp{position:absolute;bottom:0;width:292px;background:#FAF9F5;border:1px solid rgba(16,20,16,.09);border-radius:24px;padding:26px 26px 24px;overflow:hidden;box-shadow:0 30px 60px -28px rgba(16,20,16,.4),0 2px 7px rgba(16,20,16,.06)}
#tp1{left:0;height:528px}#tp2{left:314px;height:494px}#tp3{left:628px;height:460px}
.glyph{position:absolute;right:-8px;bottom:-34px;font:800 190px/1 'Noto Sans Devanagari','Manrope';color:rgba(20,91,67,.07);font-style:normal}
.tlang{font:800 34px 'Manrope';color:#145B43;letter-spacing:-.01em;margin-bottom:30px;position:relative}
.tlab{font-weight:500;font-size:25px;color:#4a4f46;line-height:1.25;min-height:62px;position:relative}
.tlab.dv{font-size:25px}
.price.big{display:inline-block;font:800 56px 'Manrope';letter-spacing:-.03em;color:#101410;margin:6px 0 18px;padding:4px 14px;border-radius:14px;background:linear-gradient(100deg,#ECE8DF 35%,#f7e9c4 50%,#ECE8DF 65%);background-size:260% 100%;background-position:160% 0;position:relative}
.tsep{height:1px;background:rgba(16,20,16,.14);margin:10px 0 24px}
.foot{position:absolute;left:0;right:0;top:1218px;text-align:center;font-size:15px;opacity:.6}

/* scene 4: search + table */
.search{position:absolute;left:100px;top:540px;width:880px;height:100px;border-radius:50px;background:#20292D;border:1.5px solid rgba(185,154,104,.45);display:flex;align-items:center;padding:0 42px;gap:22px;font:500 40px 'Inter';color:#F8F7F2;box-shadow:0 20px 50px -20px rgba(0,0,0,.7)}
.typed{display:inline-block}.typed s{text-decoration:none;display:inline-block}
.caret{width:3px;height:48px;background:#B99A68;margin-left:-14px}
.tbl{position:absolute;left:80px;top:690px;width:920px;color:#F8F7F2}
.hlcol{position:absolute;left:400px;top:-12px;width:272px;height:520px;border-radius:24px;background:rgba(31,138,102,.13);border:2px solid #1f8a66;box-shadow:0 0 50px -8px rgba(31,138,102,.55);transform-origin:50% 100%}
.trow{position:relative;display:grid;grid-template-columns:400px 272px 248px;align-items:center;height:92px;border-top:1px solid rgba(248,247,242,.12);font:600 30px 'Inter'}
.trow>em,.trow>i{justify-self:center}
.trow .ck{width:42px;height:42px;padding:9px}
.dash{font-style:normal;color:rgba(248,247,242,.28);font:600 40px 'Inter'}
.thead{height:84px;border-top:0;font:800 30px 'Manrope';letter-spacing:-.02em}
.thead .tiny{color:#B99A68;font-size:14px}.thead b{justify-self:center;font-weight:800}
.thead .thb{color:rgba(248,247,242,.45)}
.tnote{margin:28px 0 0 672px;width:248px;text-align:center;font:600 24px 'Inter';color:#B99A68;padding:14px 0;border:1.5px dashed rgba(185,154,104,.5);border-radius:16px}

/* scene 5: missing -> ready */
.pg{position:absolute;left:100px;top:620px;width:880px;height:580px;border-radius:28px;overflow:hidden;background:#20292D;border:1px solid rgba(248,247,242,.1);box-shadow:0 40px 80px -30px rgba(0,0,0,.8)}
.layer{position:absolute;inset:0;padding:32px 40px}
.layer.miss{background:repeating-linear-gradient(135deg,rgba(163,66,55,.05) 0 14px,rgba(0,0,0,0) 14px 28px),#20292D;color:#F8F7F2}
.layer.ok{background:#145B43;color:#F8F7F2;z-index:2}
.pgtop{display:flex;justify-content:space-between;align-items:center;margin-bottom:26px;color:#B99A68}
.layer.ok .pgtop{color:#cfe5db}
.chip{display:inline-flex;align-items:center;gap:10px;padding:10px 18px;border-radius:30px;font-size:14px}
.chip i{width:9px;height:9px;border-radius:50%;background:currentColor}
.chip.red{background:rgba(163,66,55,.18);color:#e0948a}
.chip.cream{background:#F8F7F2;color:#145B43}.chip.cream i{background:#1f8a66}
.prow{position:relative;display:flex;align-items:center;gap:24px;height:128px;border-top:1px solid rgba(248,247,242,.14);margin-top:0}
.layer.ok .prow{border-color:rgba(255,255,255,.2)}
.rdot{width:18px;height:18px;border-radius:50%;background:#A34237;box-shadow:0 0 0 8px rgba(163,66,55,.2);flex:none}
.dt{flex:1;font:800 38px 'Manrope';letter-spacing:-.025em}.dt .tiny{display:block;color:#B99A68;margin-bottom:6px;font-size:14px}
.layer.ok .dt .tiny{color:#cfe5db}
.dna{font:600 25px 'Inter';color:#d9988f;background:rgba(163,66,55,.16);padding:10px 20px;border-radius:30px}
.layer.ok .ck{width:44px;height:44px;padding:10px}
.sl{position:absolute;left:0;top:0;width:3px;height:100%;background:#B99A68;z-index:5;box-shadow:0 0 24px 4px rgba(185,154,104,.6)}
.sl i{position:absolute;left:-19px;top:50%;margin-top:-20px;width:40px;height:40px;border-radius:50%;background:#B99A68;box-shadow:0 8px 20px rgba(0,0,0,.5)}
.sl i:after{content:'';position:absolute;inset:11px;border-radius:50%;background:#11191C}

/* scene 6 */
.stage3d{position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:1800px;transform-origin:50% 55%}
.phone{position:absolute;left:353px;top:530px;width:374px;height:748px;border-radius:58px;background:#0b0d0c;padding:11px;box-shadow:0 0 0 2px #2a2d2b,0 50px 70px -26px rgba(16,20,16,.55),0 18px 30px -12px rgba(16,20,16,.3);transform-style:preserve-3d}
.screen{position:relative;width:100%;height:100%;border-radius:48px;background:#F3F0E8;overflow:hidden;padding:0 18px}
.island{position:absolute;left:50%;top:11px;width:92px;height:27px;margin-left:-46px;border-radius:20px;background:#0b0d0c;z-index:4}
.sbar{display:flex;justify-content:space-between;padding:15px 12px 0;font:700 14px 'Inter';height:46px;color:#101410}
.shead{display:flex;align-items:center;gap:10px;margin-top:6px}
.logo{width:34px;height:34px;border-radius:10px;background:#145B43;color:#fff;font:800 18px 'Manrope';display:flex;align-items:center;justify-content:center;font-style:normal}
.shead b{font:800 18px 'Manrope';letter-spacing:-.02em}
.snav{display:flex;align-items:center;gap:13px;margin-top:12px;font:600 13px 'Inter';color:#5a5f56;position:relative}
.nv.on{color:#101410;border-bottom:2px solid #145B43;padding-bottom:2px}
.lang{margin-left:auto;display:flex;position:relative;background:#E4E1D8;border-radius:20px;padding:3px;font:600 12px 'Noto Sans Devanagari','Inter'}
.lang span{position:relative;z-index:1;width:50px;text-align:center;padding:4px 0}.lang span#lg2{width:36px}
.lpill{position:absolute;left:3px;top:3px;height:calc(100% - 6px);width:50px;border-radius:18px;background:#145B43}
.vp{height:506px;overflow:hidden;margin:12px -18px 0;padding:0 18px}
.hero{background:#145B43;color:#F8F7F2;border-radius:18px;padding:16px 18px 16px;height:128px;position:relative;overflow:hidden}
.hero .tiny{font-size:10px;color:#cfe5db;letter-spacing:.2em}
.hero .serif{color:#F8F7F2;font-size:38px;line-height:1.05;margin:6px 0 6px;font-weight:600}
.hs{font:500 13px 'Inter';opacity:.85}
.docp{margin-top:10px;display:flex;align-items:center;gap:12px;background:#FAF9F5;border:1px solid rgba(16,20,16,.08);border-radius:14px;padding:10px 12px}
.dav{width:42px;height:42px;border-radius:50%;background:#E4E1D8;color:#145B43;font:800 14px 'Manrope';display:flex;align-items:center;justify-content:center;font-style:normal}
.docp b{display:block;font:800 15px 'Manrope';letter-spacing:-.01em}.docp span{font:500 11.5px 'Inter';color:#5a5f56}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin-top:10px}
.tile{background:#FAF9F5;border:1px solid rgba(16,20,16,.08);border-radius:14px;padding:11px 12px;font:700 14px 'Manrope';letter-spacing:-.01em;height:64px;line-height:1.15}
.tile b{display:block;color:#B99A68;font-size:11px;margin-bottom:4px}
.rates{margin-top:10px;background:#FAF9F5;border:1px solid rgba(16,20,16,.08);border-radius:14px;padding:11px 14px 4px}
.rtop{font-size:10px;color:#145B43;margin-bottom:2px}
.rr{display:flex;justify-content:space-between;align-items:center;padding:8px 0;font:600 14px 'Inter';border-top:1px solid rgba(16,20,16,.08)}
.rr span{position:relative;display:inline-block;height:20px;min-width:150px}.rr u{position:absolute;left:0;top:0;text-decoration:none;white-space:nowrap}
.rr b{font:800 16px 'Manrope'}
.loc{margin-top:10px;background:#E4E1D8;border-radius:14px;padding:12px 14px;height:86px}
.loc .tiny{font-size:10px;color:#145B43;display:block}.loc b{display:block;font:800 16px 'Manrope';margin:6px 0 3px}.loc em{font:500 12.5px 'Inter';font-style:normal;color:#4a4f46}
.pfoot{position:absolute;left:0;right:0;bottom:0;height:84px;padding:12px 18px 0;background:linear-gradient(rgba(243,240,232,0),#F3F0E8 28%)}
.bookbtn{background:#145B43;color:#fff;border-radius:15px;text-align:center;font:700 16px 'Manrope';padding:14px 0;box-shadow:0 10px 20px -10px rgba(20,91,67,.7)}
.flab{position:absolute;display:flex;align-items:center;gap:14px;background:#FAF9F5;border:1px solid rgba(16,20,16,.09);border-radius:18px;padding:16px 20px;font:700 23px 'Manrope';letter-spacing:-.015em;box-shadow:0 20px 40px -20px rgba(16,20,16,.32);white-space:nowrap}
.flab .mono{font-size:14px;color:#B99A68;letter-spacing:.1em}
.flab.l{left:34px}.flab.r{right:34px}
.flab .conn{position:absolute;top:50%;height:2px;background:#145B43;width:26px}
.flab.l .conn{left:100%;transform-origin:0 50%}.flab.r .conn{right:100%;transform-origin:100% 50%}
#fl0{top:640px;width:296px}#fl1{top:880px;width:296px;left:auto}#fl2{top:1110px;width:260px}

/* scene 7 */
.rad{position:absolute;inset:0;background:radial-gradient(ellipse 70% 45% at 50% 38%,rgba(185,154,104,.20),rgba(0,0,0,0) 70%)}
.cta{position:absolute;left:0;right:0;top:380px;text-align:center}
.cta .head .ln{line-height:1}
.support{font:500 34px 'Inter';color:rgba(248,247,242,.82);margin-top:40px}
.ctabtn{display:inline-block;margin-top:46px;background:#ECE8DF;color:#101410;font:800 46px 'Manrope';letter-spacing:-.02em;padding:32px 82px;border-radius:70px;box-shadow:0 0 0 0 rgba(236,232,223,0),0 20px 50px -16px rgba(0,0,0,.6)}
.dm{display:flex;align-items:center;gap:18px;width:620px;height:86px;margin:34px auto 0;border-radius:44px;background:rgba(32,41,45,.9);border:1px solid rgba(185,154,104,.4);padding:0 14px 0 14px;font:500 28px 'Inter';color:rgba(248,247,242,.6);text-align:left}
.dm span{flex:1}
.dmav{width:58px;height:58px;border-radius:50%;background:#145B43;color:#fff;font:800 28px 'Manrope';display:flex;align-items:center;justify-content:center;font-style:normal}
.send{position:relative;width:58px;height:58px;border-radius:50%;background:#B99A68;display:flex;align-items:center;justify-content:center}
.sring{position:absolute;inset:0;border-radius:50%;border:3px solid #B99A68;opacity:0}
.rule2{width:360px;height:1px;background:rgba(185,154,104,.55);margin:44px auto 26px;transform-origin:50% 50%}
.brand{display:flex;justify-content:center;align-items:center;gap:30px;color:#F8F7F2}
.wm{font:800 34px 'Manrope';letter-spacing:-.03em}.wm em{color:#B99A68;font-style:normal}
.brand .mono{font-size:21px;color:#F8F7F2;opacity:.75;letter-spacing:.08em;padding-left:30px;border-left:1px solid rgba(248,247,242,.25)}
.bottomlab{margin-top:26px;font-size:19px;color:#B99A68}

/* transition slab */
#wipe{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:60;background:#145B43;pointer-events:none}
#wipe i{position:absolute;right:0;top:0;width:10px;height:100%;background:#ECE8DF;display:block}

/* subtitles */
#subs{position:absolute;left:0;right:0;top:1296px;height:160px;pointer-events:none}
.sub{position:absolute;left:0;right:0;top:0;height:160px;display:flex;align-items:center;justify-content:center;opacity:0}
.sub span{display:inline-block;max-width:940px;text-align:center;background:#252625;color:#F8F7F2;font:500 41px/1.28 'Inter';letter-spacing:-.005em;padding:16px 36px 17px;border-radius:24px;text-wrap:balance;box-shadow:0 14px 30px -14px rgba(16,20,16,.5)}
.sub.dk span{background:rgba(9,13,15,.66);border:1px solid rgba(248,247,242,.10);box-shadow:none}
.sub em{font-style:normal;color:#B99A68;font-weight:600}
.safe{position:absolute;inset:0;z-index:99;pointer-events:none;border:0}
.safe i{position:absolute;background:rgba(255,0,0,.18)}
'''

SAFE_GUIDE = ('<div class="safe"><i style="left:0;top:0;width:1080px;height:220px"></i><i style="left:0;top:1470px;width:1080px;height:450px"></i>'
              '<i style="left:0;top:0;width:35px;height:1920px"></i><i style="left:980px;top:1155px;width:100px;height:315px"></i></div>')


def page():
    build_timeline()
    scenes = ''.join([
        scene(1, S1), scene(2, S2), scene(3, S3), scene(4, S4, True), scene(5, S5, True), scene(6, S6), scene(7, S7, True)])
    sub_html = '' if CLEAN else '<div id="subs">' + ''.join(subs()) + '</div>'
    tw = '\n'.join(TW)
    return f'''<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<link rel="stylesheet" href="assets/fonts/fonts.css" />
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.3f}" data-width="1080" data-height="1920">
{scenes}
<div id="wipe"><i></i></div>
{sub_html}
{SAFE_GUIDE if SAFE else ''}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{tw}
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''


def cover_page():
    phone = PHONE.split('<div class="flab')[0]
    extra = """
.cv{position:absolute;inset:0}
.cvlab{position:absolute;left:0;right:0;top:330px;text-align:center;font-size:25px;color:#145B43;letter-spacing:.22em}
.cvh{position:absolute;left:0;right:0;top:395px;text-align:center}
.cvsup{position:absolute;left:0;right:0;top:1600px;text-align:center;font:600 31px 'Inter';letter-spacing:.01em;color:#101410}
.cvsup i{font-style:normal;color:#B99A68;margin:0 14px}
.phone{top:830px!important;transform:rotateY(-3deg) rotateX(1deg)}
.stage3d{transform:none}
#r0mr,#r1mr,#r0hi,#r1hi{opacity:0}
#lpill{transform:translateX(100px);width:36px}
#lg0,#lg1{color:#101410}#lg2{color:#fff}
.cvline{position:absolute;left:64px;right:64px;top:318px;height:2px;background:#145B43;opacity:.55}
"""
    return f'''<!doctype html>
<html lang="en" data-resolution="portrait"><head><meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<link rel="stylesheet" href="assets/fonts/fonts.css" />
<script src="assets/gsap.min.js"></script>
<style>{CSS}{extra}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="1080" data-height="1920">
<div class="scene" style="opacity:1"><div class="bg"></div><div class="grid"></div><div class="shade"></div><div class="grain"></div>
<div class="cvlab mono">MAHARASHTRA DOCTORS</div>
<div class="cvh"><div class="head" style="position:relative;font-size:118px"><div class="ln sans"><span>Is Your Clinic</span></div><div class="ln serif"><span>Online Yet?</span></div></div></div>
{phone}
<div class="cvsup">Website<i>•</i>Services<i>•</i>Rates<i>•</i>Booking</div>
</div></div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});tl.set({{}},{{}},1);window.__timelines["main"]=tl;</script>
</body></html>'''


if COVER:
    os.makedirs('cover', exist_ok=True)
    with open('cover/index.html', 'w', encoding='utf-8', newline='\n') as f:
        f.write(cover_page())
    for d in ('assets', 'hyperframes.json'):
        if not os.path.exists(os.path.join('cover', d)):
            os.symlink(os.path.abspath(d), os.path.join('cover', d))
    print('wrote cover/index.html')
else:
    out = 'index_clean.html' if CLEAN else 'index.html'
    html = page()
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write(html)
    json.dump(SFX, open('work/sfx_cues.json', 'w'))
    if SUBLIST:
        json.dump(SUBLIST, open('work/subs.json', 'w'), ensure_ascii=False)
    print(f'wrote {out}  {DUR:.3f}s  {len(SFX)} sfx cues')
