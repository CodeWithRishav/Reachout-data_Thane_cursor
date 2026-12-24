#!/usr/bin/env python3
"""Clinical Establishments Act explainer reel (Hinglish, ~93 s, 1080x1920, 30 fps). Writes a HyperFrames composition.

python3 build.py            index.html (with synchronized subtitles)
python3 build.py --clean    index_clean.html (no subtitles)
python3 build.py --cover    cover/index.html (reel cover still)
python3 build.py --safe     adds a red Instagram safe-zone guide (snapshots only)

Scene boundaries and word times come from timing.json (timing.py, from the real narration).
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
INK, GREEN, GOLD = '#101410', '#145B43', '#B99A68'
DARK_SCENES = {1, 4, 6, 8}
NSC = 8


def W(i, k):
    return SENT[i]['words'][k]['t']


TW = []
SFX = []


def sx(name, t, vol=1.0):
    SFX.append((name, round(t, 3), vol))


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


def fall(sel, at, dur=.3, y=-18):
    TO(sel, {'opacity': 0, 'y': y, 'filter': 'blur(6px)'}, at, dur, 'power2.in')


# --------------------------------------------------------------------------------------------- html helpers
LABELS = {1: 'MAHARASHTRA · BREAKING', 2: 'OLD LAW · NEW LAW', 3: 'WHO IS COVERED', 4: 'RULE 01 · REGISTRATION',
          5: 'RULE 02 · RATE LIST', 6: 'THE PATIENT COMES FIRST', 7: 'HOW ANLYTIC HELPS', 8: 'READY TO GO ONLINE?'}
CHECK = ('<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M6 12.5l4 4 8-9" fill="none" stroke="#fff" '
         'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ARROW = '<span class="arr">→</span>'
CK = f'<em class="ck">{CHECK}</em>'


def chrome(n, dark):
    return (f'<div class="chrome{" dk" if dark else ""}"><span class="mono dim">MH — 2026</span>'
            f'<span class="mono lab" id="lb{n}">{LABELS[n]}</span><span class="mono dim">0{n} / 0{NSC}</span></div>'
            f'<div class="prog{" dk" if dark else ""}"><u></u><i id="pf{n}"></i></div>')


def scene(n, inner):
    dark = n in DARK_SCENES
    return (f'<div class="scene{" dark" if dark else ""}" id="sc{n}"><div class="bg"></div>'
            f'<div class="grid"></div><div class="shade"></div><div class="grain"></div>{chrome(n, dark)}{inner}</div>')


def head(hid, l1, l2='', top=330, cls1='sans', cls2='serif g', size=92):
    second = f'<div class="ln {cls2}"><span>{l2}</span></div>' if l2 else ''
    return (f'<div class="head" id="{hid}" style="top:{top}px;font-size:{size}px">'
            f'<div class="ln {cls1}"><span>{l1}</span></div>{second}</div>')


# ============================================================================================ SCENES
BUILDING = '''<svg viewBox="0 -24 520 384" width="500" height="369" fill="none" stroke="#B99A68" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
<path class="bp" pathLength="1" d="M10 344 H510"/><path class="bp" pathLength="1" d="M34 344 V316 H486 V344"/><path class="bp" pathLength="1" d="M58 316 V300 H462 V316"/>
<path class="bp" pathLength="1" d="M52 150 H468"/><path class="bp" pathLength="1" d="M52 150 L260 66 L468 150"/><path class="bp" pathLength="1" d="M196 66 C196 -8 324 -8 324 66"/>
<path class="bp" pathLength="1" d="M260 14 V-18"/><path class="bp" pathLength="1" d="M260 -18 H288 V-6 H260"/>
<path class="bp" pathLength="1" d="M92 166 V298"/><path class="bp" pathLength="1" d="M168 166 V298"/><path class="bp" pathLength="1" d="M244 166 V298"/>
<path class="bp" pathLength="1" d="M296 166 V298"/><path class="bp" pathLength="1" d="M372 166 V298"/><path class="bp" pathLength="1" d="M448 166 V298"/>
<path class="bp" pathLength="1" d="M82 166 H102 M158 166 H178 M234 166 H254 M286 166 H306 M362 166 H382 M438 166 H458"/>
</svg>'''

S1 = '''<div class="kick mono" id="kick">MAHARASHTRA VIDHAN SABHA</div>''' + head('h1', 'Bada faisla', 'ho gaya hai.', top=420, size=122, cls1='sans w', cls2='serif gold') + '''
<div class="bld" id="bld">''' + BUILDING + '''</div>
<div class="lower" id="lower"><span class="chip3 mono" id="lw1"><i></i>VIDHAN SABHA · PASSED 16 DEC 2026</span><span class="chip3 mono" id="lw2"><i></i>VIDHAN PARISHAD · PASSED 17 DEC 2026</span></div>'''

S2 = head('h2', 'Old law retires.', 'New law arrives.', size=78, top=322) + '''
<div class="oldc" id="oldc"><div class="otop mono"><span>MAHARASHTRA</span><span>ACT OF 1949</span></div>
  <div class="oyear" id="oyear">1949</div><div class="otit">Nursing Homes Act<u class="strk" id="strk"></u></div>
  <div class="osub">Covers nursing &amp; maternity homes only</div><div class="retired mono" id="retired">RETIRED</div></div>
<div class="arrow" id="arrow"><i id="aline"></i><span class="mono" id="alab">REPLACED BY</span></div>
<div class="newc" id="newc"><div class="ntop mono"><span><i></i>NEW LAW</span><span>PASSED BY BOTH HOUSES</span></div>
  <div class="nyear">2026</div><div class="ntit">Clinical Establishments<br><em>Registration &amp; Regulation Act</em></div></div>
<div class="mono foot2" id="foot2">COMMENCEMENT DATE · TO BE NOTIFIED</div>'''

CH_POS = [(540, 640, 'Hospital', ''), (832, 850, 'Nursing Home', ''), (722, 1190, 'Dawakhana', 'DISPENSARY'),
          (358, 1190, 'Clinic', ''), (248, 850, 'Lab', 'DIAGNOSTIC')]
S3 = head('h3', 'Not just hospitals.', 'Sab iske daayre mein.', size=80, top=322) + '''
<svg class="rings" viewBox="0 0 1080 1920" width="1080" height="1920">
  <circle class="rg" id="rg0" cx="540" cy="940" r="120" pathLength="1"/><circle class="rg" id="rg1" cx="540" cy="940" r="215" pathLength="1"/>
  <circle class="rg out" id="rg2" cx="540" cy="940" r="305" pathLength="1"/>''' + ''.join(
    f'<line class="cl" id="cl{i}" x1="540" y1="940" x2="{x}" y2="{y}"/>' for i, (x, y, _, _) in enumerate(CH_POS)) + '''</svg>
<div class="core" id="core"><span class="serif">one law</span></div>''' + ''.join(
    f'<div class="cchip" id="ch{i}" style="left:{x}px;top:{y}px"><b>{n}</b>{f"<span class=mono>{s}</span>" if s else ""}</div>'
    for i, (x, y, n, s) in enumerate(CH_POS))

S4 = head('h4', 'Registration', 'zaroori.', size=100, top=322, cls1='sans w', cls2='serif gold') + '''
<div class="cert" id="cert">
  <div class="certtop"><span class="mono tiny">CERTIFICATE OF REGISTRATION · SAMPLE</span><span class="regd mono" id="regd"><i></i>REGISTERED</span></div>
  <div class="certno"><span class="mono tiny">REG. NO.</span><b class="regno">''' + ''.join(f'<s id="rn{k}">{c}</s>' for k, c in enumerate('MH/0000/2026')) + '''</b></div>
  <div class="certname">Sahyadri Care Clinic</div></div>
<div class="jhat" id="jhat">
  <div class="jtop"><span class="jname">Jhatpat Clinic</span><span class="unreg mono" id="unreg"><i></i>UNREGISTERED</span></div>
  <div class="jno"><span class="mono tiny">REG. NO.</span><u></u></div>
  <div class="pen" id="pen"><div class="penl mono tiny"><span>MAX PENALTY · BY CATEGORY</span><span id="penv">up to ₹5,00,000</span></div>
    <div class="penbar"><i id="penfill"></i></div><div class="pens mono tiny"><span>₹10,000</span><span>₹5,00,000</span></div></div></div>'''

HOTEL = [('Masala Dosa', '₹120'), ('Filter Coffee', '₹60'), ('Veg Thali', '₹250')]
RATES = [('OPD Consultation', '₹400'), ('X-ray', '₹350'), ('Blood Test', '₹300'), ('ECG', '₹250'), ('Ward · per day', '₹1,500'), ('ICU · per day', '₹6,000')]
S5 = head('h5', 'Rate list', 'ab dikhani hogi.', size=96, top=322) + head('h5b', 'Itemised bills,', 'no more MISC.', size=80, top=322) + '''
<div class="bignum" id="bignum">02</div>
<div class="menu" id="menu">
  <div class="mhead"><div class="mt serif" id="mt1">Hotel Menu</div><div class="mt serif" id="mt2">Clinic Rate List</div></div>
  <div class="mlang" id="mlang"><span class="dv">मराठी</span><span class="dv">हिन्दी</span><span>English</span><span class="web">+ WEBSITE</span></div>
  <div class="mrows">''' + ''.join(
    f'<div class="mrow hotel" id="hr{i}"><span>{n}</span><i></i><b>{p}</b></div>' for i, (n, p) in enumerate(HOTEL)) + ''.join(
    f'<div class="mrow rate" id="rr{i}"><span>{n}</span><i></i><b class="pp">₹ ···</b><b class="pv">{p}</b></div>' for i, (n, p) in enumerate(RATES)) + '''</div>
  <div class="mono msample" id="msample">SAMPLE RATES · ILLUSTRATIVE</div></div>
<div class="bill" id="bill"><div class="btop mono tiny"><span>ITEMISED BILL · SAMPLE</span><span>NO. 0000</span></div>
  <div class="brows"><div class="brow misc" id="misc"><span>MISC</span><i></i><b>₹15,000</b><u class="strike" id="strike"></u></div>
  <div class="notallow mono" id="nota">NOT ALLOWED</div>''' + ''.join(
    f'<div class="brow it" id="bi{i}"><span>{n}</span><i></i><b>{p}</b></div>' for i, (n, p) in enumerate(
        [('Cotton', '₹20'), ('Gauze', '₹45'), ('Syringe', '₹15'), ('IV set', '₹180'), ('Gloves', '₹30'), ('Dressing', '₹120')])) + '''</div>
  <div class="bfoot" id="bfoot">''' + CK + '''Break-up of every charge, on demand</div></div>'''

EST = [('Consultation', '₹500'), ('Investigations', '₹4,500'), ('Procedure', '₹14,500'), ('Ward · 3 days', '₹5,000')]
S6 = head('h6', 'Mareez hi', 'asli raja.', size=104, top=322, cls1='sans w', cls2='serif gold') + '''
<div class="est" id="est">
  <div class="esttop"><span class="mono tiny">WRITTEN ESTIMATE · SAMPLE CASE</span><span class="chip cream mono"><i></i>BEFORE TREATMENT</span></div>''' + ''.join(
    f'<div class="erow" id="er{i}"><span>{n}</span><b>{p}</b></div>' for i, (n, p) in enumerate(EST)) + '''
  <div class="etotal"><span>Total estimate</span><b class="tot">''' + ''.join(
    f'<s id="tv{k}">₹{round(24500 * k / 12):,}</s>' for k in range(13)) + '''</b></div>
  <div class="steps"><div class="st on" id="st1"><i>1</i>Estimate</div><div class="st" id="st2"><i>2</i>Consent</div><div class="st" id="st3"><i>3</i>Treatment</div></div>
  <div class="knows" id="knows">''' + CK + '''Kharcha pehle se pata</div></div>'''

TCHIPS = [('Registration', 120, 640, -5), ('Rate list', 560, 700, 4), ('Itemised bills', 250, 820, 3), ('Written estimates', 600, 900, -4),
          ('3 languages', 140, 1010, -3), ('Website', 640, 1090, 5), ('Patient queries', 330, 1160, 4)]
S7 = head('h7', 'Doctor sahab,', 'yeh sab kaise?', size=88, top=322) + ''.join(
    f'<div class="tchip" id="tc{i}" style="left:{x}px;top:{y}px"><span>{n}</span></div>' for i, (n, x, y, r) in enumerate(TCHIPS)) + '''
<div class="wmark" id="wmark"><div class="wm2" id="wm2">''' + ''.join(f'<s>{c}</s>' for c in 'anlytic') + '''<em>.</em></div>
  <div class="wsub mono" id="wsub">WEBSITES FOR CLINICS &amp; HOSPITALS</div></div>
<div class="stage3d" id="stage7"><div class="phone" id="phone7"><div class="screen">
  <div class="island"></div><div class="sbar"><b>9:41</b><span>5G ▪▪▪</span></div>
  <div class="wblk" id="wh"><div class="shead"><i class="logo">S</i><div><b>Sahyadri Care Clinic</b><span class="regtag" id="regtag">Reg. No. MH/0000/2026</span></div></div></div>
  <div class="hero pi"><span class="mono tiny">DOCTOR-LED CARE</span><div class="serif">Doctor-led care</div></div>
  <div class="wblk" id="wdoc"><div class="docp"><i class="dav">AD</i><div><b>Dr. Anjali Deshmukh</b><span>MBBS, MD · Reg. No. 00000 · Sample</span></div></div></div>
  <div class="wblk" id="wrates"><div class="rates"><div class="rtop"><span class="mono tiny">RATE LIST</span><span class="lg dv">मराठी · हिन्दी · EN</span></div>
    <div class="rr"><span>OPD Consultation</span><b>₹400</b></div><div class="rr"><span>X-ray</span><b>₹350</b></div><div class="rr"><span>Blood Test</span><b>₹300</b></div><div class="rr"><span>ECG</span><b>₹250</b></div></div></div>
  <div class="wblk" id="wwa"><div class="wa"><svg viewBox="0 0 24 24" width="26" height="26"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z" fill="#fff"/><path d="M9 8.5c.4 2.4 3 5.2 5.6 5.9l1.2-1.4-1.9-.9-.8.7c-1.1-.4-2-1.3-2.4-2.4l.7-.8-.9-1.9z" fill="#1f8a66"/></svg>Book on WhatsApp</div></div>
</div></div></div>
<div class="flab l" id="fa"><span class="mono">01</span>Registration number<i class="conn"></i></div>
<div class="flab r" id="fb"><span class="mono">02</span>Doctor profile<i class="conn"></i></div>
<div class="flab l" id="fc"><span class="mono">03</span>Full rate list<i class="conn"></i></div>
<div class="flab r" id="fd"><span class="mono">04</span>WhatsApp booking<i class="conn"></i></div>'''

S8 = '<div class="rad"></div>' + head('h8', 'Niyam bhi,', 'naye mareez bhi.', size=104, top=330, cls1='sans w', cls2='serif gold') + head('h8b', 'Apne clinic ki', 'website chahiye?', size=96, top=330, cls1='sans w', cls2='serif gold') + '''
<div class="ticks" id="ticks"><div class="tick" id="tk1">''' + CK + '''Niyam ka paalan</div><div class="tick" id="tk2">''' + CK + '''Naye mareez</div></div>
<div class="cm" id="cm"><div class="cmh mono tiny">COMMENT BELOW</div><div class="cmrow"><i class="dmav">Y</i><div class="cmin"><span class="ph" id="ph">Add a comment…</span><span class="cmt">''' + ''.join(
    f'<s id="cl{k}">{c}</s>' for k, c in enumerate('CLINIC')) + '''<i class="caret2" id="caret2"></i></span></div><b class="send" id="send8"><i class="sring"></i><svg viewBox="0 0 24 24" width="26" height="26"><path d="M4 12l16-8-6 16-3-7z" fill="#11191C"/></svg></b></div></div>
<div class="fol" id="fol"><i class="dmav g">A</i><div class="fn"><b>Anlytic</b><span>anlytic.in</span></div><div class="fbtn" id="fbtn"><u id="fu1">Follow</u><u id="fu2">Following ✓</u></div></div>
<div class="brand8" id="brand8"><span class="wm">anlytic<em>.</em>in</span><span class="mono">+91 7240710723</span></div>'''

# ============================================================================================ SUBTITLES
SUBS = {
    0: [(0, 3, 'Maharashtra Vidhan Sabha mein'), (4, 8, '[[bada faisla]] ho gaya hai!')],
    1: [(0, 7, '1949 ka purana Nursing Homes Act ab [[retire]],'), (8, 17, 'aur uski jagah aa gaya hai naya [[Clinical Establishments]] kanoon.')],
    2: [(0, 4, 'Ab sirf bade hospital nahi,'), (5, 9, 'nursing home, dawakhana, clinic, lab,'), (10, 14, 'sab iske daayre mein hain.')],
    3: [(0, 4, 'Sabse pehla niyam, [[registration zaroori]].')],
    4: [(0, 7, 'Jo Jhatpat Clinic bina registration chal rahe hain,'), (8, 15, 'unpar ab [[laakhon ka jurmana]] lag sakta hai.')],
    5: [(0, 3, 'Doosra niyam, [[rate list]].')],
    6: [(0, 5, 'Jaise hotel mein menu hota hai,'), (6, 13, 'waise hi ab har clinic aur hospital ko'), (14, 18, 'apni [[rate list]] dikhani hogi.')],
    7: [(0, 4, 'OPD, X-ray, blood test, ECG,'), (5, 9, 'ward, ICU, sabke rates [[saaf-saaf]].')],
    8: [(0, 5, 'Aur bill mein “[[MISC pandrah hazaar]]”'), (6, 10, 'jaisa golmaal ab nahi chalega.')],
    9: [(0, 4, 'Cotton se lekar syringe tak,'), (5, 11, 'har cheez ka [[alag hisaab]] dena hoga.')],
    10: [(0, 6, 'Matlab ab [[mareez hi asli raja]] hai.')],
    11: [(0, 4, 'Use pehle se pata hoga'), (5, 10, 'ki ilaaj mein kitna kharcha aayega.')],
    12: [(0, 4, 'Ab sawaal yeh hai ki'), (5, 10, 'doctor sahab yeh sab kaise sambhaalenge?')],
    13: [(0, 4, 'Yahin kaam aata hai [[Anlytic]]!')],
    14: [(0, 9, 'Hum aapke clinic ya hospital ki [[professional website]] banate hain,'), (10, 14, 'jis par aapka [[registration number]],'),
         (15, 17, 'doctor ki jaankari,'), (18, 21, 'poori [[rate list]] aur'), (22, 25, '[[WhatsApp]] par appointment booking,'), (26, 29, 'sab ek jagah hoga.')],
    15: [(0, 3, 'Niyam ka paalan bhi,'), (4, 7, 'aur naye mareez bhi.')],
    16: [(0, 4, 'Apne clinic ki [[website]] chahiye?')],
    17: [(0, 2, 'Comment karo “[[CLINIC]]”.')],
    18: [(0, 5, 'Aur aise hi updates ke liye'), (6, 9, '[[Anlytic]] ko follow karo.')],
}
SUBLIST = []


def subs():
    html = []
    for si, chunks in SUBS.items():
        Wd = SENT[si]['words']
        dark = SENT[si]['scene'] in DARK_SCENES
        for k, (a, b, text) in enumerate(chunks):
            t0 = Wd[a]['t'] - .06
            if k + 1 < len(chunks):
                t1 = max(Wd[chunks[k + 1][0]]['t'] - .05, Wd[b]['t'] + Wd[b]['d'] + .02)
            else:
                t1 = Wd[b]['t'] + Wd[b]['d'] + .30
            sid = f'sub{si}_{k}'
            SUBLIST.append((round(t0 + .06, 3), round(t1, 3), text.replace('[[', '').replace(']]', '')))
            body = text.replace('[[', '<em>').replace(']]', '</em>')
            html.append(f'<div class="sub{" dk" if dark else ""}" id="{sid}"><span>{body}</span></div>')
            FT(f'#{sid}', {'opacity': 0, 'y': 14}, {'opacity': 1, 'y': 0}, t0, .2, 'power2.out')
            TO(f'#{sid}', {'opacity': 0, 'y': -6}, t1 - .16, .16, 'power1.in')
            SET(f'#{sid}', {'opacity': 0}, t1 + .01)
    return html


# ============================================================================================ ANIMATION
def build_timeline():
    H = .42
    for n in range(1, NSC + 1):
        a, b = SC[n]
        SETUP(f'#sc{n}', opacity=1 if n == 1 else 0)
        if n > 1:
            rise(f'#lb{n}', a + H, .5, 10, 0)
        FT(f'#pf{n}', {'width': f'{a / DUR * 100:.3f}%'}, {'width': f'{b / DUR * 100:.3f}%'}, a, b - a, 'none')
    # ---- shutter transitions
    SETUP('#shutter i', scaleY=0, transformOrigin='50% 0%')
    for n in range(2, NSC + 1):
        a, _ = SC[n]
        col = '#11191C' if n in DARK_SCENES else '#145B43'
        SET('#shutter i', {'backgroundColor': col}, a - .45)
        TW.append(f"tl.fromTo('#shutter i',{{scaleY:0}},{{scaleY:1,transformOrigin:'50% 0%',duration:.24,ease:'power2.in',stagger:.035,immediateRender:false}},{a - .42:.3f});")
        SET(f'#sc{n}', {'opacity': 1}, a)
        SET(f'#sc{n - 1}', {'opacity': 0}, a)
        SET('#shutter i', {'transformOrigin': '50% 100%'}, a)
        TW.append(f"tl.fromTo('#shutter i',{{scaleY:1}},{{scaleY:0,transformOrigin:'50% 100%',duration:.26,ease:'power2.out',stagger:.035,immediateRender:false}},{a:.3f});")
        SET('#shutter i', {'transformOrigin': '50% 0%'}, a + .5)
        sx('whoosh-short', a - .36, .35)

    # ---------------- scene 1: breaking
    a, b = SC[1]
    FT('#sc1 .bg,#sc1 .grid', {'opacity': 0}, {'opacity': 1}, 0, .6, 'power1.out')
    rise('#lb1', .15, .5, 10, 0)
    rise('#kick', .25, .6, 14)
    TW.append("gsap.set('#bld .bp',{strokeDasharray:1,strokeDashoffset:1});")
    TW.append("tl.to('#bld .bp',{strokeDashoffset:0,duration:1.5,ease:'power1.inOut',stagger:.09},0.35);")
    FT('#lw1', {'opacity': 0, 'x': -120}, {'opacity': 1, 'x': 0}, 1.0, .6, 'power3.out')
    FT('#lw2', {'opacity': 0, 'x': -120}, {'opacity': 1, 'x': 0}, 1.3, .6, 'power3.out')
    FT('#h1 .ln:nth-child(1) > span', {'opacity': 0, 'scale': 1.35, 'filter': 'blur(14px)'}, {'opacity': 1, 'scale': 1, 'filter': 'blur(0px)'}, W(0, 4) - .08, .45, 'power4.out')
    FT('#h1 .ln:nth-child(2) > span', {'opacity': 0, 'y': 40, 'filter': 'blur(8px)'}, {'opacity': 1, 'y': 0, 'filter': 'blur(0px)'}, W(0, 6) - .05, .55, 'power3.out')
    sx('impact-bass-1', W(0, 4) - .05, .55); sx('accent', .3, .35)
    FT('#bld', {'scale': 1}, {'scale': 1.05}, 1.5, b - 1.5, 'sine.inOut')

    # ---------------- scene 2: old law retires, new law arrives
    a, b = SC[2]
    rise('#h2 .ln:nth-child(1) > span', a + H, .5)
    rise('#h2 .ln:nth-child(2) > span', a + H + .2, .5)
    FT('#oldc', {'opacity': 0, 'y': 50}, {'opacity': 1, 'y': 0}, W(1, 0) - .25, .6, 'power3.out')
    sx('paper', W(1, 0) - .25, .5)
    t = W(1, 7) - .1
    TO('#oldc', {'filter': 'grayscale(1) brightness(.96)', 'scale': .96, 'opacity': .78}, t, .6)
    FT('#retired', {'opacity': 0, 'scale': 2.0}, {'opacity': 1, 'scale': 1}, t, .35, 'power4.in')
    FT('#strk', {'scaleX': 0}, {'scaleX': 1}, t + .2, .5, 'power2.out')
    sx('stamp', t + .3, .8)
    FT('#aline', {'scaleY': 0}, {'scaleY': 1}, W(1, 13) - .1, .5, 'power2.out')
    rise('#alab', W(1, 13) + .1, .4, 8, 0)
    FT('#newc', {'opacity': 0, 'y': 120, 'scale': .96}, {'opacity': 1, 'y': 0, 'scale': 1}, W(1, 14) - .15, .7, 'power3.out')
    sx('whoosh-short', W(1, 14) - .15, .4); sx('chime', W(1, 15), .35)
    FT('#newc', {'boxShadow': '0 0 0 0 rgba(31,138,102,0)'}, {'boxShadow': '0 0 0 3px #1f8a66, 0 34px 70px -22px rgba(31,138,102,.6)'}, W(1, 16), .7, 'power2.out')
    rise('#foot2', W(1, 17) + .1, .5, 8, 0)

    # ---------------- scene 3: who is covered
    a, b = SC[3]
    rise('#h3 .ln:nth-child(1) > span', a + H, .5)
    rise('#h3 .ln:nth-child(2) > span', a + H + .2, .5)
    TW.append("gsap.set('#sc3 .rg,#sc3 .cl',{strokeDasharray:1,strokeDashoffset:1});")
    for i, d in enumerate([.55, .75, .95]):
        TW.append(f"tl.to('#rg{i}',{{strokeDashoffset:{0 if i < 2 else .22},duration:.9,ease:'power2.out'}},{a + d:.3f});")
    FT('#core', {'scale': 0, 'opacity': 0}, {'scale': 1, 'opacity': 1}, a + .6, .6, 'back.out(2)')
    for i, k in enumerate([3, 5, 7, 8, 9]):
        t = W(2, k) - .1
        FT(f'#ch{i}', {'opacity': 0, 'scale': .4}, {'opacity': 1, 'scale': 1}, t, .5, 'back.out(2.2)')
        TW.append(f"tl.to('#cl{i}',{{strokeDashoffset:0,duration:.45,ease:'power2.out'}},{t:.3f});")
        FT(f'#ch{i}', {'boxShadow': '0 0 0 0 rgba(31,138,102,0)'}, {'boxShadow': '0 0 0 14px rgba(31,138,102,.0)'}, t, .1)
        sx('pop', t, .45)
    t = W(2, 10)
    TW.append(f"tl.to('#rg2',{{strokeDashoffset:0,duration:.8,ease:'power2.inOut'}},{t:.3f});")
    TO('.cchip', {'backgroundColor': '#145B43', 'color': '#F8F7F2'}, t + .1, .5)
    TO('#sc3 .cchip span', {'color': '#cfe5db'}, t + .1, .5)
    TO('#core', {'scale': 1.12}, t + .1, .5, 'back.out(3)')
    sx('chime', t + .3, .4)

    # ---------------- scene 4: registration
    a, b = SC[4]
    rise('#h4 .ln:nth-child(1) > span', a + H, .5)
    rise('#h4 .ln:nth-child(2) > span', a + H + .2, .5)
    FT('#cert', {'opacity': 0, 'y': 60}, {'opacity': 1, 'y': 0}, W(3, 3) - .45, .6, 'power3.out')
    sx('paper', W(3, 3) - .45, .45)
    SETUP('#cert .regno s', opacity=0)
    for k in range(12):
        t = W(3, 3) + .05 + k * .055
        SET(f'#rn{k}', {'opacity': 1}, t); sx('key', t, .4)
    FT('#regd', {'opacity': 0, 'scale': 1.8, 'rotation': -6}, {'opacity': 1, 'scale': 1, 'rotation': -3}, W(3, 4) + .15, .35, 'power4.in')
    sx('stamp', W(3, 4) + .4, .7)
    FT('#jhat', {'opacity': 0, 'x': 400}, {'opacity': 1, 'x': 0}, W(4, 0) - .1, .6, 'power3.out')
    sx('whoosh-short', W(4, 0) - .1, .4)
    FT('#unreg', {'opacity': 0, 'scale': 1.6}, {'opacity': 1, 'scale': 1}, W(4, 3), .3, 'power4.in'); sx('stamp', W(4, 3) + .2, .55)
    FT('#pen', {'opacity': 0, 'y': 20}, {'opacity': 1, 'y': 0}, W(4, 8) - .2, .5, 'power2.out')
    FT('#penfill', {'width': '3%'}, {'width': '100%'}, W(4, 8), W(4, 13) - W(4, 8), 'power2.inOut')
    TO('#jhat', {'boxShadow': '0 0 0 3px #a34237, 0 30px 70px -22px rgba(163,66,55,.55)'}, W(4, 10), .5)
    sx('impact-bass-1', W(4, 10), .35)

    # ---------------- scene 5: rate list + itemised bill
    a, b = SC[5]
    rise('#h5 .ln:nth-child(1) > span', a + H, .5)
    rise('#h5 .ln:nth-child(2) > span', a + H + .2, .5)
    FT('#bignum', {'opacity': 0, 'scale': .85, 'y': 40}, {'opacity': 1, 'scale': 1, 'y': 0}, W(5, 0), .8, 'power3.out')
    t = W(6, 0) - .15
    TO('#bignum', {'opacity': 0, 'scale': 1.1}, t, .35, 'power2.in')
    FT('#menu', {'opacity': 0, 'y': 60}, {'opacity': 1, 'y': 0}, t + .1, .6, 'power3.out')
    sx('paper', t + .1, .5)
    SETUP('#menu', transformPerspective=1400)
    SETUP('#mt2,#mlang,#menu .rate,#msample', opacity=0)
    for i, d in enumerate([.45, .75, 1.0]):
        FT(f'#hr{i}', {'opacity': 0, 'x': -30}, {'opacity': 1, 'x': 0}, t + d, .4, 'power3.out')
    # flip hotel menu -> clinic rate list
    tf = W(6, 6) - .1
    TO('#menu', {'rotateX': 90}, tf, .28, 'power2.in')
    SET('#mt1', {'opacity': 0}, tf + .28); SET('#mt2', {'opacity': 1}, tf + .28)
    SET('#menu .hotel', {'opacity': 0}, tf + .28)
    SET('#menu .rate', {'opacity': .28}, tf + .28)
    SET('#mlang', {'opacity': 1}, tf + .28); SET('#msample', {'opacity': .7}, tf + .28)
    TW.append(f"tl.fromTo('#menu',{{rotateX:-90}},{{rotateX:0,duration:.3,ease:'power2.out',immediateRender:false}},{tf + .28:.3f});")
    sx('whoosh', tf, .4)
    for i, k in enumerate([0, 1, 2, 4, 5, 6]):
        t2 = W(7, k) - .05
        SET(f'#rr{i}', {'opacity': 1}, t2)
        FT(f'#rr{i} .pv', {'opacity': 0, 'y': 8}, {'opacity': 1, 'y': 0}, t2, .3, 'power2.out')
        SET(f'#rr{i} .pp', {'opacity': 0}, t2)
        sx('tap', t2, .4)
    FT('#menu .rate .pv', {'color': '#101410'}, {'color': '#145B43'}, W(7, 8), .5)
    FT('#menu', {'boxShadow': '0 26px 50px -22px rgba(16,20,16,.3)'}, {'boxShadow': '0 0 0 3px #1f8a66, 0 30px 70px -22px rgba(31,138,102,.45)'}, W(7, 8), .6, 'power2.out')
    sx('chime', W(7, 9), .35)
    # phase 2: the bill
    t = W(8, 0) - .3
    fall('#h5', t, .3)
    TO('#menu', {'x': -900, 'opacity': 0, 'rotateX': 0}, t, .45, 'power2.in')
    rise('#h5b .ln:nth-child(1) > span', t + .35, .5)
    rise('#h5b .ln:nth-child(2) > span', t + .55, .5)
    FT('#bill', {'opacity': 0, 'x': 700}, {'opacity': 1, 'x': 0}, t + .2, .6, 'power3.out')
    sx('whoosh-short', t + .2, .4)
    SETUP('#bi0,#bi1,#bi2,#bi3,#bi4,#bi5,#nota,#bfoot', opacity=0)
    FT('#misc', {'backgroundColor': 'rgba(163,66,55,0)'}, {'backgroundColor': 'rgba(163,66,55,.14)'}, W(8, 3), .4)
    FT('#strike', {'scaleX': 0}, {'scaleX': 1}, W(8, 7), .55, 'power2.out')
    FT('#nota', {'opacity': 0, 'scale': 1.8, 'rotation': -10}, {'opacity': 1, 'scale': 1, 'rotation': -6}, W(8, 9), .3, 'power4.in')
    sx('stamp', W(8, 9) + .25, .7)
    tc = W(9, 0) - .25
    TO('#nota', {'opacity': 0}, tc, .25)
    TO('#misc', {'opacity': 0, 'scaleY': .5, 'y': -16}, tc, .4, 'power2.in')
    for i, tt in enumerate([W(9, 0), W(9, 0) + .38, W(9, 3), W(9, 3) + .38, W(9, 6), W(9, 8)]):
        FT(f'#bi{i}', {'opacity': 0, 'x': 40}, {'opacity': 1, 'x': 0}, tt, .4, 'power3.out')
        sx('tap', tt + .1, .35)
    FT('#bfoot', {'opacity': 0, 'y': 12}, {'opacity': 1, 'y': 0}, W(9, 10), .5, 'power2.out')
    sx('chime', W(9, 10), .35)

    # ---------------- scene 6: patient comes first
    a, b = SC[6]
    rise('#h6 .ln:nth-child(1) > span', a + H, .5)
    rise('#h6 .ln:nth-child(2) > span', a + H + .2, .5)
    FT('#est', {'opacity': 0, 'y': 70}, {'opacity': 1, 'y': 0}, W(10, 2) - .2, .7, 'power3.out')
    sx('whoosh-short', W(10, 2) - .2, .35)
    SETUP('#est .erow', opacity=0)
    SETUP('#est .tot s', opacity=0); SETUP('#tv0', opacity=1)
    SETUP('#st2,#st3', opacity=.35); SETUP('#knows', opacity=0)
    for i in range(4):
        t = W(11, 0) + i * .3
        FT(f'#er{i}', {'opacity': 0, 'x': -40}, {'opacity': 1, 'x': 0}, t, .45, 'power3.out'); sx('tap', t + .1, .3)
    TO('#st2', {'opacity': 1}, W(11, 2), .4)
    sx('click-soft', W(11, 2), .4)
    t0, t1 = W(11, 6), W(11, 10)
    for k in range(1, 13):
        tt = t0 + (t1 - t0) * k / 12
        SET(f'#tv{k - 1}', {'opacity': 0}, tt); SET(f'#tv{k}', {'opacity': 1}, tt)
    FT('#knows', {'opacity': 0, 'y': 12}, {'opacity': 1, 'y': 0}, t1 + .15, .5, 'back.out(2)')
    TO('#est .tot', {'color': '#1f8a66'}, t1, .4)
    FT('#est', {'boxShadow': '0 0 0 0 rgba(31,138,102,0)'}, {'boxShadow': '0 0 0 3px #1f8a66, 0 30px 70px -22px rgba(31,138,102,.5)'}, t1, .6, 'power2.out')
    sx('chime', t1 + .1, .4)

    # ---------------- scene 7: Anlytic
    a, b = SC[7]
    rise('#h7 .ln:nth-child(1) > span', a + H, .5)
    rise('#h7 .ln:nth-child(2) > span', a + H + .2, .5)
    for i, (n, x, y, r) in enumerate(TCHIPS):
        tt = a + .7 + i * .22
        FT(f'#tc{i}', {'opacity': 0, 'y': -120, 'rotation': r * 3, 'scale': .8}, {'opacity': 1, 'y': 0, 'rotation': r, 'scale': 1}, tt, .55, 'back.out(1.8)')
        sx('pop', tt, .3)
    for i, (n, x, y, r) in enumerate(TCHIPS):
        TW.append(f"tl.to('#tc{i}',{{rotation:{r * -1.3},x:{(-10 if i % 2 else 10)},duration:.16,yoyo:true,repeat:3,ease:'sine.inOut'}},{W(12, 9) + i * .03:.3f});")
    tw = W(13, 0) - .1
    fall('#h7', tw - .1, .3)
    for i in range(len(TCHIPS)):
        TO(f'#tc{i}', {'x': 540 - TCHIPS[i][1] - 100, 'y': 940 - TCHIPS[i][2], 'scale': .2, 'opacity': 0, 'rotation': 0}, tw + i * .04, .7, 'power3.in')
    sx('whoosh', tw, .45)
    ta = W(13, 4) - .1
    SETUP('#wm2 s', opacity=0)
    FT('#wm2 s', {'opacity': 0, 'y': 70, 'scale': .9}, {'opacity': 1, 'y': 0, 'scale': 1}, ta, .5, 'back.out(2)', .07)
    FT('#wm2 em', {'opacity': 0, 'scale': 0}, {'opacity': 1, 'scale': 1}, ta + .5, .4, 'back.out(3)')
    rise('#wsub', ta + .6, .5, 10, 0)
    sx('accent', ta, .5); sx('sparkle', ta + .4, .35)
    tm = W(14, 0) - .15
    TO('#wmark', {'y': -440, 'scale': .55, 'filter': 'blur(0px)'}, tm, .7, 'power3.inOut')
    FT('#phone7', {'y': 800, 'rotateY': -8, 'rotateX': 4, 'opacity': 0}, {'y': 0, 'rotateY': -2, 'rotateX': 1.5, 'opacity': 1}, tm + .25, .8, 'power3.out')
    FT('#stage7', {'scale': 1}, {'scale': 1.04}, tm + 1.2, b - tm - 1.2, 'sine.inOut')
    sx('whoosh', tm + .25, .5)
    SETUP('#phone7 .wblk,#phone7 .hero', opacity=0)
    for i, sel in enumerate(['#wh', '#phone7 .hero', '#wdoc', '#wrates', '#wwa']):
        FT(sel, {'opacity': 0, 'y': 14}, {'opacity': 1, 'y': 0}, tm + .9 + i * .25, .4, 'power3.out')
    cues = [('#fa', W(14, 13), '#wh'), ('#fb', W(14, 15), '#wdoc'), ('#fc', W(14, 19) - .15, '#wrates'), ('#fd', W(14, 22), '#wwa')]
    for k, (sel, t, tgt) in enumerate(cues):
        d = -1 if k % 2 == 0 else 1
        FT(sel, {'opacity': 0, 'x': 90 * d}, {'opacity': 1, 'x': 0}, t - .1, .5, 'power3.out')
        FT(f'{sel} .conn', {'scaleX': 0}, {'scaleX': 1}, t + .2, .4, 'power2.out')
        FT(f'{tgt} > *', {'boxShadow': '0 0 0 0 rgba(31,138,102,0)'}, {'boxShadow': '0 0 0 3px #1f8a66, 0 10px 24px -8px rgba(31,138,102,.55)'}, t, .4, 'power2.out')
        TO(f'{tgt} > *', {'boxShadow': '0 0 0 0 rgba(31,138,102,0)'}, t + 1.5, .5)
        sx('click-soft', t, .4)
    ts = W(14, 26)
    TO('#phone7', {'boxShadow': '0 0 0 4px #B99A68, 0 0 60px 8px rgba(185,154,104,.45), 0 50px 70px -26px rgba(16,20,16,.55)'}, ts, .6)
    sx('chime', ts + .1, .4)
    TW.append(f"tl.fromTo('#wwa .wa',{{scale:1}},{{scale:1.06,duration:.25,yoyo:true,repeat:3,ease:'sine.inOut',immediateRender:false}},{W(14, 22):.3f});")

    # ---------------- scene 8: CTA
    a, b = SC[8]
    rise('#h8 .ln:nth-child(1) > span', a + H, .5)
    rise('#h8 .ln:nth-child(2) > span', a + H + .2, .5)
    SETUP('#sc8 .tick', opacity=0)
    for i, k in enumerate([2, 5]):
        FT(f'#tk{i + 1}', {'opacity': 0, 'x': -60}, {'opacity': 1, 'x': 0}, W(15, k) - .1, .5, 'power3.out')
        FT(f'#tk{i + 1} .ck', {'scale': 0}, {'scale': 1}, W(15, k) + .1, .35, 'back.out(3)')
        sx('click-soft', W(15, k), .4)
    tq = W(16, 0) - .2
    fall('#h8', tq, .3); fall('#ticks', tq, .3)
    rise('#h8b .ln:nth-child(1) > span', tq + .35, .5)
    rise('#h8b .ln:nth-child(2) > span', tq + .55, .5)
    FT('#cm', {'opacity': 0, 'y': 50}, {'opacity': 1, 'y': 0}, W(16, 4), .6, 'power3.out')
    sx('whoosh-short', W(16, 4), .35)
    SETUP('#cm .cmt s', opacity=0); SETUP('#caret2', opacity=0)
    TO('#ph', {'opacity': 0}, W(17, 0) + .3, .15)
    for k in range(6):
        t = W(17, 2) + k * .09
        SET(f'#cl{k}', {'opacity': 1}, t); sx('key', t, .5)
    SET('#caret2', {'opacity': 1}, W(17, 2))
    TO('#cm .cmin', {'borderColor': '#B99A68'}, W(17, 2), .3)
    FT('#send8 .sring', {'scale': 1, 'opacity': .7}, {'scale': 2.4, 'opacity': 0}, W(17, 2) + .7, .9, 'power2.out')
    TO('#send8', {'scale': 1.12}, W(17, 2) + .65, .2, 'back.out(3)'); TO('#send8', {'scale': 1}, W(17, 2) + .85, .25)
    sx('click-soft', W(17, 2) + .7, .5)
    FT('#fol', {'opacity': 0, 'y': 60}, {'opacity': 1, 'y': 0}, W(18, 3) - .2, .6, 'power3.out')
    sx('whoosh-short', W(18, 3) - .2, .35)
    SETUP('#fu2', opacity=0)
    tf2 = W(18, 8)
    TO('#fbtn', {'scale': .93}, tf2, .1, 'power2.in'); TO('#fbtn', {'scale': 1}, tf2 + .1, .3, 'back.out(3)')
    SET('#fu1', {'opacity': 0}, tf2 + .08); SET('#fu2', {'opacity': 1}, tf2 + .08)
    TO('#fbtn', {'backgroundColor': '#1f8a66', 'color': '#fff'}, tf2 + .08, .25)
    sx('pop', tf2 + .05, .5); sx('chime', tf2 + .3, .4)
    rise('#brand8', W(18, 6), .6, 14)
    FT('#sc8 .rad', {'opacity': 0}, {'opacity': 1}, a, 1.5, 'power1.out')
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
.dv{font-family:'Noto Sans Devanagari',sans-serif}
.arr{font-family:'Noto Sans Devanagari','DejaVu Sans',sans-serif;font-weight:700}
.dim{opacity:.55}.tiny{font-size:15px}
.chrome{position:absolute;left:64px;right:64px;top:262px;height:30px;display:flex;justify-content:space-between;align-items:center;font-size:19px;color:#145B43}
.chrome .dim{opacity:.55;color:#101410;font-size:17px}
.chrome.dk{color:#B99A68}.chrome.dk .dim{color:#F8F7F2;opacity:.5}
.chrome .lab{position:absolute;left:0;right:0;text-align:center;font-size:20px}
.prog{position:absolute;left:64px;right:64px;top:236px;height:3px}
.prog u,.prog i{position:absolute;left:0;top:0;height:2px;display:block;text-decoration:none}
.prog u{width:100%;background:rgba(16,20,16,.14)}.prog i{background:#145B43;width:0}
.prog.dk u{background:rgba(248,247,242,.16)}.prog.dk i{background:#B99A68}
.head{position:absolute;left:0;right:0;text-align:center}
.head .ln{display:block;line-height:1.02;white-space:nowrap}
.head .ln.serif{font-size:1.14em;line-height:1.0;margin-top:2px}
.head .ln>span{display:inline-block}
.ck{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:50%;background:#145B43;padding:7px;flex:none}
.ck svg{display:block;width:100%;height:100%}.ck.w{background:rgba(255,255,255,.2)}
.chip{display:inline-flex;align-items:center;gap:10px;padding:10px 18px;border-radius:30px;font-size:14px}
.chip i{width:9px;height:9px;border-radius:50%;background:currentColor}
.chip.cream{background:#F8F7F2;color:#145B43}.chip.cream i{background:#1f8a66}
.card{box-shadow:0 26px 50px -22px rgba(16,20,16,.30),0 2px 7px rgba(16,20,16,.06)}

/* scene 1 */
.kick{position:absolute;left:0;right:0;top:352px;text-align:center;font-size:30px;color:#B99A68;letter-spacing:.3em}
.bld{position:absolute;left:290px;top:735px;width:500px;height:369px;transform-origin:50% 60%}
.lower{position:absolute;left:0;right:0;top:1140px;display:flex;flex-direction:column;align-items:center;gap:14px}
.chip3{display:inline-flex;align-items:center;gap:12px;background:rgba(32,41,45,.85);border:1px solid rgba(185,154,104,.4);color:#F8F7F2;padding:14px 26px;border-radius:40px;font-size:17px}
.chip3 i{width:10px;height:10px;border-radius:50%;background:#1f8a66}

/* scene 2 */
.oldc{position:absolute;left:100px;top:585px;width:880px;height:236px;background:#FAF9F5;border:1px solid rgba(16,20,16,.1);border-radius:24px;padding:28px 40px;box-shadow:0 26px 50px -22px rgba(16,20,16,.3)}
.otop{display:flex;justify-content:space-between;font-size:15px;color:#145B43}
.oyear{position:absolute;right:40px;top:58px;font:800 120px/1 'Manrope';letter-spacing:-.05em;color:rgba(16,20,16,.1)}
.otit{position:relative;display:inline-block;font:800 54px 'Manrope';letter-spacing:-.03em;margin-top:34px}
.strk{position:absolute;left:-6px;right:-6px;top:50%;height:5px;background:#A34237;transform-origin:0 50%;transform:scaleX(0);display:block}
.osub{font:500 28px 'Inter';color:#5a5f56;margin-top:10px}
.retired{position:absolute;right:54px;top:112px;transform:rotate(-8deg);border:4px solid #A34237;color:#A34237;font-size:34px;padding:10px 26px;border-radius:12px;letter-spacing:.2em;opacity:0}
.arrow{position:absolute;left:0;right:0;top:830px;height:90px;display:flex;flex-direction:column;align-items:center}
.arrow i{display:block;width:3px;height:56px;background:#145B43;transform-origin:50% 0}
.arrow span{margin-top:6px;font-size:15px;color:#145B43}
.newc{position:absolute;left:100px;top:932px;width:880px;height:272px;background:#145B43;border-radius:26px;padding:28px 40px;color:#F8F7F2;box-shadow:0 30px 60px -24px rgba(20,91,67,.5)}
.ntop{display:flex;justify-content:space-between;font-size:15px;color:#cfe5db}
.ntop span:first-child{display:inline-flex;align-items:center;gap:10px;background:#F8F7F2;color:#145B43;padding:9px 18px;border-radius:30px}
.ntop i{width:9px;height:9px;border-radius:50%;background:#1f8a66}
.nyear{position:absolute;right:40px;top:78px;font:800 120px/1 'Manrope';letter-spacing:-.05em;color:rgba(255,255,255,.14)}
.ntit{position:relative;font:800 50px/1.08 'Manrope';letter-spacing:-.03em;margin-top:34px}
.ntit em{font:600 40px 'Cormorant Garamond';font-style:italic;color:#e6d6b4;letter-spacing:0}
.foot2{position:absolute;left:0;right:0;top:1226px;text-align:center;font-size:15px;opacity:.6}

/* scene 3 */
.rings{position:absolute;left:0;top:0;pointer-events:none}
.rg{fill:none;stroke:rgba(20,91,67,.32);stroke-width:2.5;transform-origin:540px 940px;transform:rotate(-90deg)}
.rg.out{stroke:#145B43;stroke-width:3.5}
.cl{stroke:rgba(20,91,67,.35);stroke-width:2;stroke-dasharray:1}
.core{position:absolute;left:440px;top:840px;width:200px;height:200px;border-radius:50%;background:#145B43;display:flex;align-items:center;justify-content:center;box-shadow:0 20px 50px -18px rgba(20,91,67,.6)}
.core .serif{color:#F8F7F2;font-size:50px;line-height:1}
.cchip{position:absolute;transform:translate(-50%,-50%);background:#FAF9F5;border:1px solid rgba(16,20,16,.1);border-radius:40px;padding:16px 30px;font:800 30px 'Manrope';letter-spacing:-.02em;color:#101410;text-align:center;white-space:nowrap;box-shadow:0 18px 36px -16px rgba(16,20,16,.4)}
.cchip span{display:block;font-size:12px;color:#B99A68;margin-top:2px;letter-spacing:.2em}

/* scene 4 */
.cert{position:absolute;left:90px;top:620px;width:900px;background:#FAF9F5;border:1px solid rgba(16,20,16,.1);border-radius:24px;padding:28px 40px;color:#101410;box-shadow:0 30px 60px -26px rgba(0,0,0,.7)}
.certtop{display:flex;justify-content:space-between;align-items:center;color:#145B43}
.regd{display:inline-flex;align-items:center;gap:10px;border:3px solid #1f8a66;color:#1f8a66;padding:8px 18px;border-radius:12px;font-size:20px;transform:rotate(-3deg);opacity:0}
.regd i{width:10px;height:10px;border-radius:50%;background:#1f8a66}
.certno{display:flex;align-items:baseline;gap:22px;margin-top:22px}
.certno .tiny{color:#B99A68}
.regno{font:800 54px 'IBM Plex Mono';letter-spacing:.02em}.regno s{text-decoration:none}
.certname{font:600 36px 'Cormorant Garamond';font-style:italic;color:#145B43;margin-top:10px}
.jhat{position:absolute;left:90px;top:900px;width:900px;background:#20292D;border:2px dashed rgba(163,66,55,.7);border-radius:24px;padding:28px 40px;color:#F8F7F2;box-shadow:0 30px 60px -26px rgba(0,0,0,.7)}
.jtop{display:flex;justify-content:space-between;align-items:center}
.jname{font:800 48px 'Manrope';letter-spacing:-.03em}
.unreg{display:inline-flex;align-items:center;gap:10px;background:rgba(163,66,55,.2);color:#e0948a;padding:10px 20px;border-radius:30px;font-size:17px}
.unreg i{width:10px;height:10px;border-radius:50%;background:#A34237}
.jno{display:flex;align-items:center;gap:20px;margin-top:18px}.jno .tiny{color:#B99A68}
.jno u{display:block;flex:1;border-bottom:2px dashed rgba(248,247,242,.3);height:24px}
.pen{margin-top:30px}
.penl{display:flex;justify-content:space-between;color:#e0948a;font-size:15px}.penl span:last-child{color:#F8F7F2;font-family:'Manrope';letter-spacing:0;text-transform:none;font-weight:800;font-size:28px;margin-top:-8px}
.penbar{height:16px;border-radius:10px;background:rgba(248,247,242,.1);margin-top:12px;overflow:hidden}
.penbar i{display:block;height:100%;width:3%;border-radius:10px;background:linear-gradient(90deg,#B99A68,#d17f4d 55%,#A34237)}
.pens{display:flex;justify-content:space-between;margin-top:10px;color:rgba(248,247,242,.55);font-size:14px}

/* scene 5 */
.bignum{position:absolute;left:0;right:0;top:760px;text-align:center;font:800 520px/1 'Manrope';letter-spacing:-.07em;color:transparent;-webkit-text-stroke:3px rgba(20,91,67,.28)}
.menu{position:absolute;left:110px;top:590px;width:860px;background:#FAF9F5;border-radius:24px;padding:26px 44px 24px;box-shadow:0 26px 50px -22px rgba(16,20,16,.3);outline:2px solid rgba(185,154,104,.7);outline-offset:-12px;transform-origin:50% 50%}
.mhead{position:relative;height:74px;text-align:center}
.mt{position:absolute;left:0;right:0;top:0;font-size:60px;line-height:1.1}
.mlang{display:flex;justify-content:center;gap:14px;margin:0 0 6px;font:600 20px 'Inter'}
.mlang span{background:#E4E1D8;padding:6px 16px;border-radius:20px}.mlang .web{background:#145B43;color:#fff;font-family:'IBM Plex Mono';letter-spacing:.1em;font-size:15px;padding-top:9px}
.mrows{position:relative;height:456px;margin-top:6px}
.mrow{position:absolute;left:0;right:0;height:74px;display:flex;align-items:center;gap:14px;font:600 33px 'Inter'}
.mrow i{flex:1;border-bottom:3px dotted rgba(16,20,16,.28);height:18px;transform:translateY(8px)}
.mrow b{font:800 36px 'Manrope';letter-spacing:-.02em;min-width:130px;text-align:right}
.hotel:nth-child(1){top:20px}.hotel:nth-child(2){top:110px}.hotel:nth-child(3){top:200px}
.rate:nth-child(4){top:0}.rate:nth-child(5){top:76px}.rate:nth-child(6){top:152px}.rate:nth-child(7){top:228px}.rate:nth-child(8){top:304px}.rate:nth-child(9){top:380px}
.rate .pv{position:absolute;right:0;opacity:0}.rate .pp{color:rgba(16,20,16,.35)}
.msample{text-align:center;font-size:13px;color:#145B43;margin-top:10px}
.bill{position:absolute;left:150px;top:600px;width:780px;background:#FAF9F5;border-radius:6px 6px 24px 24px;padding:30px 44px 26px;box-shadow:0 26px 50px -22px rgba(16,20,16,.35);border-top:8px dashed #ECE8DF}
.btop{display:flex;justify-content:space-between;color:#145B43;padding-bottom:14px;border-bottom:2px solid #101410}
.brows{position:relative;height:460px}
.brow{position:absolute;left:0;right:0;display:flex;align-items:center;gap:14px;font:600 33px 'Inter';padding:10px 8px;border-radius:12px}
.brow i{flex:1;border-bottom:3px dotted rgba(16,20,16,.28);height:18px;transform:translateY(8px)}
.brow b{font:800 36px 'Manrope'}
.brow.misc{top:18px;overflow:hidden}.brow.misc b{color:#A34237}
.strike{position:absolute;left:0;right:0;top:50%;height:5px;background:#A34237;transform-origin:0 50%;display:block}
.notallow{position:absolute;right:20px;top:92px;border:4px solid #A34237;color:#A34237;font-size:30px;padding:8px 22px;border-radius:10px;letter-spacing:.2em;transform:rotate(-6deg);background:rgba(250,249,245,.9)}
.brow.it:nth-of-type(3){top:18px}.brow.it:nth-of-type(4){top:92px}.brow.it:nth-of-type(5){top:166px}.brow.it:nth-of-type(6){top:240px}.brow.it:nth-of-type(7){top:314px}.brow.it:nth-of-type(8){top:388px}
.bfoot{display:flex;align-items:center;gap:16px;font:600 28px 'Inter';color:#145B43;border-top:2px solid #101410;padding-top:16px}

/* scene 6 */
.est{position:absolute;left:100px;top:600px;width:880px;background:#FAF9F5;border-radius:26px;padding:28px 44px 30px;color:#101410;box-shadow:0 36px 70px -28px rgba(0,0,0,.8)}
.esttop{display:flex;justify-content:space-between;align-items:center;color:#145B43;padding-bottom:12px}
.esttop .chip{background:#145B43;color:#F8F7F2}.esttop .chip i{background:#7fe0b8}
.erow{display:flex;justify-content:space-between;font:600 33px 'Inter';padding:15px 0;border-top:1px solid rgba(16,20,16,.12)}
.erow b{font:800 34px 'Manrope'}
.etotal{display:flex;justify-content:space-between;align-items:center;border-top:2px solid #101410;padding-top:16px;margin-top:2px;font:800 34px 'Manrope'}
.tot{position:relative;display:inline-block;width:260px;height:68px;text-align:right;font:800 62px/68px 'Manrope';letter-spacing:-.04em;color:#101410}
.tot s{position:absolute;right:0;top:0;text-decoration:none}
.steps{display:flex;gap:12px;margin-top:20px}
.st{flex:1;display:flex;align-items:center;gap:12px;background:#E4E1D8;border-radius:16px;padding:12px 16px;font:700 24px 'Manrope'}
.st i{width:34px;height:34px;border-radius:50%;background:#145B43;color:#fff;font:800 18px/34px 'Manrope';text-align:center;font-style:normal}
.knows{display:flex;align-items:center;justify-content:center;gap:14px;margin-top:18px;font:700 30px 'Manrope';color:#145B43}

/* scene 7 */
.tchip{position:absolute;background:#FAF9F5;border:1px solid rgba(16,20,16,.1);border-radius:16px;padding:18px 28px;font:800 32px 'Manrope';letter-spacing:-.02em;box-shadow:0 20px 40px -20px rgba(16,20,16,.4)}
.wmark{position:absolute;left:0;right:0;top:760px;text-align:center}
.wm2{font:800 170px/1 'Manrope';letter-spacing:-.06em;color:#101410;display:flex;justify-content:center}
.wm2 s{text-decoration:none;display:inline-block;opacity:0}.wm2 em{font-style:normal;color:#145B43;opacity:0;display:inline-block}
.wsub{font-size:20px;color:#145B43;margin-top:14px;opacity:0}
.stage3d{position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:1800px;transform-origin:50% 55%}
.phone{position:absolute;left:353px;top:530px;width:374px;height:748px;border-radius:58px;background:#0b0d0c;padding:11px;box-shadow:0 0 0 2px #2a2d2b,0 50px 70px -26px rgba(16,20,16,.55),0 18px 30px -12px rgba(16,20,16,.3);transform-style:preserve-3d}
.screen{position:relative;width:100%;height:100%;border-radius:48px;background:#F3F0E8;overflow:hidden;padding:0 18px}
.island{position:absolute;left:50%;top:11px;width:92px;height:27px;margin-left:-46px;border-radius:20px;background:#0b0d0c;z-index:4}
.sbar{display:flex;justify-content:space-between;padding:15px 12px 0;font:700 14px 'Inter';height:46px;color:#101410}
.shead{display:flex;align-items:center;gap:10px;background:#FAF9F5;border:1px solid rgba(16,20,16,.08);border-radius:14px;padding:10px 12px}
.shead b{display:block;font:800 17px 'Manrope';letter-spacing:-.02em}
.regtag{display:inline-block;margin-top:3px;font:600 11.5px 'IBM Plex Mono';color:#145B43;background:#dfeee7;padding:2px 8px;border-radius:8px}
.logo{width:36px;height:36px;border-radius:10px;background:#145B43;color:#fff;font:800 18px 'Manrope';display:flex;align-items:center;justify-content:center;font-style:normal;flex:none}
.wblk{margin-top:10px}
.hero{margin-top:10px;background:#145B43;color:#F8F7F2;border-radius:18px;padding:14px 18px;height:96px}
.hero .tiny{font-size:10px;color:#cfe5db;letter-spacing:.2em}
.hero .serif{color:#F8F7F2;font-size:38px;line-height:1.05;margin-top:8px;font-weight:600}
.docp{display:flex;align-items:center;gap:12px;background:#FAF9F5;border:1px solid rgba(16,20,16,.08);border-radius:14px;padding:11px 12px}
.dav{width:44px;height:44px;border-radius:50%;background:#E4E1D8;color:#145B43;font:800 14px 'Manrope';display:flex;align-items:center;justify-content:center;font-style:normal;flex:none}
.docp b{display:block;font:800 15px 'Manrope'}.docp span{font:500 11px 'Inter';color:#5a5f56}
.rates{background:#FAF9F5;border:1px solid rgba(16,20,16,.08);border-radius:14px;padding:11px 14px 4px}
.rtop{display:flex;justify-content:space-between;font-size:10px;color:#145B43;margin-bottom:2px}.rtop .lg{font:600 11px 'Noto Sans Devanagari';letter-spacing:0}
.rr{display:flex;justify-content:space-between;align-items:center;padding:8px 0;font:600 14px 'Inter';border-top:1px solid rgba(16,20,16,.08)}
.rr b{font:800 15px 'Manrope'}
.wa{display:flex;align-items:center;justify-content:center;gap:10px;background:#1f8a66;color:#fff;border-radius:16px;padding:13px 0;font:700 17px 'Manrope';box-shadow:0 12px 22px -10px rgba(31,138,102,.7)}
.flab{position:absolute;display:flex;align-items:center;gap:14px;background:#FAF9F5;border:1px solid rgba(16,20,16,.09);border-radius:18px;padding:16px 20px;font:700 23px 'Manrope';letter-spacing:-.015em;box-shadow:0 20px 40px -20px rgba(16,20,16,.32);white-space:nowrap}
.flab .mono{font-size:14px;color:#B99A68;letter-spacing:.1em}
.flab.l{left:30px}.flab.r{right:30px}
.flab .conn{position:absolute;top:50%;height:2px;background:#145B43;width:30px}
.flab.l .conn{left:100%;transform-origin:0 50%}.flab.r .conn{right:100%;transform-origin:100% 50%}
#fa{top:590px}#fb{top:742px}#fc{top:930px}#fd{top:1150px}

/* scene 8 */
.rad{position:absolute;inset:0;background:radial-gradient(ellipse 70% 45% at 50% 38%,rgba(185,154,104,.20),rgba(0,0,0,0) 70%)}
.ticks{position:absolute;left:0;right:0;top:760px;display:flex;flex-direction:column;align-items:center;gap:22px}
.tick{display:flex;align-items:center;gap:20px;background:rgba(32,41,45,.9);border:1px solid rgba(248,247,242,.12);border-radius:24px;padding:24px 40px;width:620px;font:700 38px 'Manrope';color:#F8F7F2;letter-spacing:-.02em}
.cm{position:absolute;left:100px;top:730px;width:880px;background:rgba(32,41,45,.92);border:1px solid rgba(185,154,104,.4);border-radius:28px;padding:22px 30px 28px;color:#F8F7F2}
.cmh{color:#B99A68;margin-bottom:16px}
.cmrow{display:flex;align-items:center;gap:18px}
.dmav{width:64px;height:64px;border-radius:50%;background:#2c383c;color:#F8F7F2;font:800 28px 'Manrope';display:flex;align-items:center;justify-content:center;font-style:normal;flex:none}
.dmav.g{background:#145B43}
.cmin{position:relative;flex:1;height:76px;border:2px solid rgba(248,247,242,.22);border-radius:40px;padding:0 28px;display:flex;align-items:center;font:600 38px 'Inter'}
.ph{position:absolute;left:28px;color:rgba(248,247,242,.45);font-weight:500}
.cmt{display:inline-flex;color:#B99A68;letter-spacing:.08em}.cmt s{text-decoration:none;opacity:0}
.caret2{width:3px;height:42px;background:#B99A68;margin-left:6px;display:inline-block;opacity:0}
.send{position:relative;width:64px;height:64px;border-radius:50%;background:#B99A68;display:flex;align-items:center;justify-content:center;flex:none}
.sring{position:absolute;inset:0;border-radius:50%;border:3px solid #B99A68;opacity:0}
.fol{position:absolute;left:100px;top:950px;width:880px;display:flex;align-items:center;gap:22px;background:rgba(32,41,45,.92);border:1px solid rgba(248,247,242,.14);border-radius:28px;padding:24px 30px;color:#F8F7F2}
.fn{flex:1}.fn b{display:block;font:800 36px 'Manrope';letter-spacing:-.02em}.fn span{font:500 24px 'Inter';color:rgba(248,247,242,.6)}
.fbtn{position:relative;width:230px;height:70px;border-radius:36px;background:#F8F7F2;color:#101410;font:800 28px/70px 'Manrope';text-align:center}
.fbtn u{position:absolute;left:0;right:0;text-decoration:none}
.brand8{position:absolute;left:0;right:0;top:1140px;display:flex;justify-content:center;align-items:center;gap:30px;color:#F8F7F2}
.wm{font:800 34px 'Manrope';letter-spacing:-.03em}.wm em{color:#B99A68;font-style:normal}
.brand8 .mono{font-size:21px;color:#F8F7F2;opacity:.75;letter-spacing:.08em;padding-left:30px;border-left:1px solid rgba(248,247,242,.25)}

/* shutter */
#shutter{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:60;display:flex;pointer-events:none}
#shutter i{flex:1;height:100%;background:#145B43;display:block;transform:scaleY(0);transform-origin:50% 0}

/* subtitles */
#subs{position:absolute;left:0;right:0;top:1296px;height:160px;pointer-events:none;z-index:70}
.sub{position:absolute;left:0;right:0;top:0;height:160px;display:flex;align-items:center;justify-content:center;opacity:0}
.sub span{display:inline-block;max-width:940px;text-align:center;background:#252625;color:#F8F7F2;font:500 41px/1.28 'Inter';letter-spacing:-.005em;padding:16px 36px 17px;border-radius:24px;text-wrap:balance;box-shadow:0 14px 30px -14px rgba(16,20,16,.5)}
.sub.dk span{background:rgba(9,13,15,.66);border:1px solid rgba(248,247,242,.10);box-shadow:none}
.sub em{font-style:normal;color:#B99A68;font-weight:600}
.safe{position:absolute;inset:0;z-index:99;pointer-events:none}.safe i{position:absolute;background:rgba(255,0,0,.18)}
'''

SAFE_GUIDE = ('<div class="safe"><i style="left:0;top:0;width:1080px;height:220px"></i><i style="left:0;top:1470px;width:1080px;height:450px"></i>'
              '<i style="left:0;top:0;width:35px;height:1920px"></i><i style="left:980px;top:1155px;width:100px;height:315px"></i></div>')


def page():
    build_timeline()
    scenes = ''.join(scene(n, s) for n, s in enumerate([S1, S2, S3, S4, S5, S6, S7, S8], 1))
    sub_html = '' if CLEAN else '<div id="subs">' + ''.join(subs()) + '</div>'
    shutter = '<div id="shutter">' + '<i></i>' * 6 + '</div>'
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
{shutter}
{sub_html}
{SAFE_GUIDE if SAFE else ''}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(TW)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''


def cover_page():
    return f'''<!doctype html>
<html lang="en" data-resolution="portrait"><head><meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<link rel="stylesheet" href="assets/fonts/fonts.css" />
<script src="assets/gsap.min.js"></script>
<style>{CSS}
.cvlab{{position:absolute;left:0;right:0;top:330px;text-align:center;font-size:25px;color:#145B43;letter-spacing:.22em}}
.cvh{{position:absolute;left:0;right:0;top:400px}}
.oc{{position:absolute;left:150px;top:900px;width:780px;height:200px;background:#FAF9F5;border:1px solid rgba(16,20,16,.1);border-radius:24px;padding:26px 36px;filter:grayscale(1);opacity:.8;box-shadow:0 26px 50px -22px rgba(16,20,16,.3)}}
.oc .otit{{margin-top:22px;font-size:46px}}
.nc{{position:absolute;left:150px;top:1060px;width:780px;height:250px;background:#145B43;border-radius:26px;padding:26px 36px;color:#F8F7F2;box-shadow:0 30px 60px -24px rgba(20,91,67,.5)}}
.nc .ntit{{font-size:44px;margin-top:26px}}.nc .ntit em{{font-size:36px}}
.cvsup{{position:absolute;left:0;right:0;top:1400px;text-align:center;font:600 30px 'Inter'}}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="1080" data-height="1920">
<div class="scene" style="opacity:1"><div class="bg"></div><div class="grid"></div><div class="shade"></div><div class="grain"></div>
<div class="cvlab mono">MAHARASHTRA CLINICS · NEW LAW</div>
<div class="cvh"><div class="head" style="position:relative;font-size:112px"><div class="ln sans"><span>Nursing Homes Act</span></div><div class="ln serif"><span>retired.</span></div></div></div>
<div class="oc"><div class="otop mono"><span>MAHARASHTRA</span><span>1949</span></div><div class="otit">Nursing Homes Act<u class="strk" style="transform:scaleX(1)"></u></div></div>
<div class="nc"><div class="ntop mono"><span><i></i>NEW LAW</span><span>2026</span></div><div class="ntit">Clinical Establishments<br><em>Registration &amp; Regulation Act</em></div></div>
<div class="cvsup">Registration • Rate list • Itemised bill</div>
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
