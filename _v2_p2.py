
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'
html = r"""</head>
<body>
<canvas id="three-canvas"></canvas>
<div id="cx"></div><div id="cr"></div>
<div id="rp"></div>
<div id="vig"></div>
<div id="scl"></div>

<!-- LOADER -->
<div id="loader">
  <div class="ld-title">Initializing Scene</div>
  <div class="ld-num" id="ld-num">0</div>
  <div class="ld-track"><div class="ld-fill" id="ld-fill"></div></div>
  <div class="ld-msg" id="ld-msg">Building 3D environment...</div>
</div>

<header class="topbar">
  <div class="tb-logo">DATATHON 2026</div>
  <div class="tb-r"><span class="sdot"></span>Stats-O-Locked · VIT Bhopal</div>
</header>

<div class="hud tl">VIT / BHOPAL<br>23.2599° N 77.4126° E<br>MARCH 2026</div>
<div class="hud tr">DATATHON-26<br>SESSION ACTIVE<br>CLEARANCE: FULL</div>
<div class="hud bl">STATION <span id="hbl-st">0</span>/7<br>CAM Z: <span id="hbl-z">0.0</span></div>

<div class="ctrl"><span class="key">SCROLL</span> or <span class="key">↑</span><span class="key">↓</span> — walk the gallery</div>
<div style="position:fixed;right:26px;bottom:22px;z-index:300;font-family:'DM Mono',monospace;font-size:10px;color:rgba(255,255,255,.18);letter-spacing:2px;">Station <span id="secdisp" style="color:var(--a);">0</span> / 7</div>

<!-- S0: HERO -->
<div class="cs" id="cs0">
  <div class="gp hero-gp">
    <div class="eyebrow">VIT Bhopal University · Panel Presentation · March 2026</div>
    <div class="badge"><span class="sdot"></span>Tomorrow's Pitch — Stats-O-Locked</div>
    <div class="htitle" id="htitle">DATATHON<br>2026</div>
    <div class="hsub">Data &amp; AI · National Hackathon · Full Pitch Script</div>
    <div class="hscroll"><div class="hscroll-line"></div>Scroll to enter the gallery</div>
  </div>
</div>

<!-- S1: OPENING -->
<div class="cs" id="cs1">
  <div class="gp">
    <div class="ch"><span class="cn">01</span><span class="ct to">OPENING</span></div>
    <div class="ctitle">The Opening — First 90 Seconds</div>
    <div class="div"></div>
    <p class="st">"I want to start by being completely honest with everyone in this room. I know what some of you are thinking — <strong>we are two months old as a club. How on earth are we going to pull off a national-level hackathon?</strong></p>
    <p class="st">I don't want to sell you a dream. I want to show you <strong>a plan</strong>. A plan with a realistic budget, a step-by-step sponsor strategy, and a built-in safety net so that even if things go wrong, we don't lose money or damage the club's reputation.</p>
    <p class="st">By the end of the next ten minutes, I want each of you to walk out of this room with one feeling — <strong>not excitement, but confidence.</strong>"</p>
    <div class="tip"><span class="ti">💡</span><div class="tt"><strong>DELIVERY:</strong> Say the first sentences slowly. Make eye contact with the most skeptical person. Smile slightly at "I want to show you a plan" — calm confidence, not excitement.</div></div>
  </div>
</div>

<!-- S2: OVERVIEW -->
<div class="cs" id="cs2">
  <div class="gp">
    <div class="ch"><span class="cn">02</span><span class="ct td">EVENT OVERVIEW</span></div>
    <div class="ctitle">What DATATHON 2026 Actually Is</div>
    <div class="div"></div>
    <p class="st">"National-level Data and AI Hackathon. Hybrid format — mostly online, reducing on-ground risk massively. Grand Finale offline at VIT Bhopal. We're targeting <strong>500–800 registrations from 50+ colleges across India</strong>. Prize pool ₹4,00,000. Fee ₹200 per person — but <strong>no one pays before passing a free MCQ qualifier.</strong>"</p>
    <div class="sg">
      <div class="sb"><span class="sn">₹4L</span><span class="sl">Prize Pool</span></div>
      <div class="sb"><span class="sn">500+</span><span class="sl">Registrations</span></div>
      <div class="sb"><span class="sn">5</span><span class="sl">Phases</span></div>
      <div class="sb"><span class="sn">8 Wks</span><span class="sl">Duration</span></div>
      <div class="sb"><span class="sn">45</span><span class="sl">Sponsors</span></div>
      <div class="sb"><span class="sn">₹200</span><span class="sl">Reg. Fee</span></div>
    </div>
    <div class="tip"><span class="ti">💡</span><div class="tt"><strong>PAUSE:</strong> After "₹4,00,000 prize pool" — 2 seconds silence. Let people react. Then: "but here's the key" before anyone asks where the money comes from.</div></div>
  </div>
</div>

<!-- S3: PHASES -->
<div class="cs" id="cs3">
  <div class="gp">
    <div class="ch"><span class="cn">03</span><span class="ct ta">STRUCTURE</span></div>
    <div class="ctitle">The 5-Phase Plan — Why It's Smart</div>
    <div class="div"></div>
    <p class="st">"The 5-phase structure is <strong>our biggest operational protection</strong>. By the time someone pays ₹200, they've proven they're serious. <strong>No dropouts. No refund drama.</strong> The online phases cost almost nothing while giving us months of sponsor visibility."</p>
    <div class="tl">
      <div class="ti-i"><div class="tn">Phase 1A — Free MCQ Qualifier (Week 1)</div><div class="tdesc">Open to all India. 40 questions, 60 mins. Only 50+ scorers get registration code. Free on HackerEarth.</div></div>
      <div class="ti-i"><div class="tn">Phase 1B — Idea Submission (Week 2–3)</div><div class="tdesc">Paid teams submit 2-page idea brief. Expert panel shortlists top 300 teams.</div></div>
      <div class="ti-i"><div class="tn">Phase 2 — 72-Hr Prototype Sprint (Week 4–5)</div><div class="tdesc">Online. Top 300 build a prototype. Top 50 advance to Phase 3.</div></div>
      <div class="ti-i"><div class="tn">Phase 3 — MVP Sprint (Week 6)</div><div class="tdesc">Top 50 teams build full MVPs. Only top 10 go to the finale.</div></div>
      <div class="ti-i"><div class="tn">Phase 4 — Grand Finale (Week 7–8, Offline, VIT Bhopal)</div><div class="tdesc">2-day event. Top 10 pitch live. 300–500 audience. Awards ceremony.</div></div>
    </div>
    <div class="tip"><span class="ti">💡</span><div class="tt"><strong>KEY POINT:</strong> Say slowly: "Our offline event is for — at maximum — sixty people." That's when they realize this is logistically feasible.</div></div>
  </div>
</div>

<!-- S4: BUDGET -->
<div class="cs" id="cs4">
  <div class="gp">
    <div class="ch"><span class="cn">04</span><span class="ct td">BUDGET</span></div>
    <div class="ctitle">The Money — Honest Numbers</div>
    <div class="div"></div>
    <p class="st">"Total expenditure ₹2,80,500 — all-in including prizes, venue, food, merch, photography, travel, and a 10% contingency buffer. Even our worst case — 400 registrations, minimum sponsorship — shows a <strong>surplus of ₹1,49,500</strong>.</p>
    <p class="st">Most important rule: <em>we do not announce the ₹4L prize pool until ₹2L in sponsorship is confirmed and signed.</em> We don't promise what we don't have."</p>
    <div class="sg">
      <div class="sb"><span class="sn">₹2.8L</span><span class="sl">Total Expenditure</span></div>
      <div class="sb"><span class="sn">₹4.3L</span><span class="sl">Conservative Rev.</span></div>
      <div class="sb"><span class="sn">₹5.6L+</span><span class="sl">Target Revenue</span></div>
      <div class="sb"><span class="sn">₹1.5L</span><span class="sl">Min. Surplus</span></div>
    </div>
    <div class="tip"><span class="ti">💡</span><div class="tt"><strong>TRUST MOMENT:</strong> The rule about not announcing prizes until ₹2L is confirmed makes you sound responsible. Say it slowly. It shows you've thought about risk, not just the dream.</div></div>
  </div>
</div>

<!-- S5: SPONSORS -->
<div class="cs" id="cs5">
  <div class="gp">
    <div class="ch"><span class="cn">05</span><span class="ct ta">SPONSORSHIP</span></div>
    <div class="ctitle">45 Targets, 5 Tiers — We Will Win</div>
    <div class="div"></div>
    <p class="st">"<strong>They don't sponsor the club. They sponsor access to students.</strong> Every company on our list already recruits from VIT Bhopal. PAT Cell has warm contacts with all Tier 1 targets — that's where we walk on Day 1."</p>
    <div class="stier"><div class="slbl">🔴 Tier 1 — Title Sponsors (₹1.5L–₹2L) Via PAT Cell</div><div class="chips"><div class="chip"><span class="dp dr"></span>TCS</div><div class="chip"><span class="dp dr"></span>Wipro</div><div class="chip"><span class="dp dr"></span>Cognizant</div><div class="chip"><span class="dp dr"></span>Infosys</div><div class="chip"><span class="dp dr"></span>Microsoft</div></div></div>
    <div class="stier"><div class="slbl">🟠 Tier 2 — Gold (₹40K–₹75K)</div><div class="chips"><div class="chip"><span class="dp do"></span>Accenture</div><div class="chip"><span class="dp do"></span>IBM India</div><div class="chip"><span class="dp do"></span>AWS</div><div class="chip"><span class="dp do"></span>Deloitte</div><div class="chip"><span class="dp do"></span>PayPal</div><div class="chip"><span class="dp do"></span>Adobe</div></div></div>
    <div class="stier"><div class="slbl">🟡🟢 Tier 3–4 — Silver + In-Kind</div><div class="chips"><div class="chip"><span class="dp dy"></span>Razorpay</div><div class="chip"><span class="dp dy"></span>Postman</div><div class="chip"><span class="dp dg"></span>JetBrains</div><div class="chip"><span class="dp dg"></span>GitHub Edu</div><div class="chip"><span class="dp dg"></span>HackerEarth</div><div class="chip"><span class="dp dg"></span>Devfolio+AWS</div><div class="chip"><span class="dp dg"></span>Figma Edu</div></div></div>
    <div class="stier"><div class="slbl">🔵 Tier 5 — Govt + Institutional</div><div class="chips"><div class="chip"><span class="dp dv"></span>Startup MP</div><div class="chip"><span class="dp dv"></span>NASSCOM</div><div class="chip"><span class="dp dv"></span>VIT Alumni</div></div></div>
    <div class="tip"><span class="ti">💡</span><div class="tt"><strong>IMPORTANT:</strong> Say "Forty-five" then pause dramatically. Add: "We have exact email IDs, contact persons, and which week to approach each one. This is not guesswork."</div></div>
  </div>
</div>

<!-- S6: OBJECTIONS -->
<div class="cs" id="cs6">
  <div class="gp">
    <div class="ch"><span class="cn">06</span><span class="ct tc">Q&amp;A PREP</span></div>
    <div class="ctitle">The 6 Hardest Questions — Answered</div>
    <div class="div"></div>
    <div class="obj"><div class="oq">We're 2 months old. Why will sponsors care?</div><div class="oa">"We lead with VIT Bhopal's brand, not our age. <strong>We need 3–4 sponsors to say yes to be viable. Not all 45.</strong>"</div></div>
    <div class="obj"><div class="oq">What if registrations fall short?</div><div class="oa">"MCQ is free — zero barrier. Even 200 teams at ₹200 = ₹40K, covering all online phase costs."</div></div>
    <div class="obj"><div class="oq">What if sponsorship doesn't come through?</div><div class="oa">"<strong>We don't announce ₹4L prize pool until ₹2L is confirmed and signed.</strong> Prize pool scales proportionally."</div></div>
    <div class="obj"><div class="oq">Who will do all this work?</div><div class="oa">"HackerEarth runs the MCQ, Devfolio handles registrations. <strong>We need 15–20 volunteers for the finale, not 200.</strong>"</div></div>
    <div class="obj"><div class="oq">What if the offline event has a logistics failure?</div><div class="oa">"Venue booked 8 weeks in advance. Backup building identified. 2 backup judges briefed. <strong>Every risk has a documented mitigation.</strong>"</div></div>
    <div class="obj"><div class="oq">What's the benefit to the club?</div><div class="oa">"Stats-O-Locked goes on the national map in Year 1. <strong>This first edition defines whether the club exists next year or not.</strong>"</div></div>
  </div>
</div>

<!-- S7: CLOSING -->
<div class="cs" id="cs7">
  <div class="gp">
    <div class="ch"><span class="cn">07</span><span class="ct tcl">CLOSING</span></div>
    <div class="ctitle">The Closing — End With Clarity</div>
    <div class="div"></div>
    <div class="cta">
      <div class="cta-t">Give me a green light<br>to start Week 1.</div>
      <p class="st" style="max-width:500px;margin:0 auto 20px;font-size:16px;">"I am not asking you to believe we can do it. I am asking you to look at this plan and tell me where the hole is. If you can't find one — <strong>we need your backing to start.</strong>"</p>
      <button class="mbtn" id="mbtn">🚀 Approve Week 1 Actions</button>
    </div>
    <div class="wk">
      <div class="wk-t">✅ Week 1 Action List (If Approved Today)</div>
      <ul class="chk">
        <li>Apply to Devfolio + AWS Grant at devfolio.co (20 mins, free money)</li>
        <li>Fill JetBrains sponsorship form (3–5 days approval)</li>
        <li>Email HackerEarth for free MCQ platform hosting</li>
        <li>Walk into PAT Cell — get contacts for TCS, Wipro, Cognizant</li>
        <li>Find on-campus Microsoft MLSA for Azure credits</li>
        <li>Email VIT Alumni Network for warm sponsor introductions</li>
        <li>Apply for GitHub Education campus event support</li>
        <li>Set up Kaggle In-Class Competition for Phase 1B</li>
      </ul>
    </div>
    <div class="tip" style="margin-top:14px;"><span class="ti">💡</span><div class="tt"><strong>FINAL NOTE:</strong> End with the words above. Put down your notes. Look up. Be silent. Let the room respond. Never undercut a strong close with filler.</div></div>
  </div>
</div>

<!-- SCROLL SPACER -->
<div style="height:800vh;"></div>
"""
with open(p,'a',encoding='utf-8') as f:
    f.write(html)
print('HTML done')
