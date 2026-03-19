
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'
c = r"""</head>
<body>
<div id="reading-progress"></div>
<canvas id="bg-canvas"></canvas>
<div id="cursor-dot"></div>
<div id="cursor-ring"></div>

<nav class="sidebar" id="sidebar">
  <div class="sidebar-logo">
    <span>Pitch Script</span>
    <h2>DATATHON 2026</h2>
  </div>
  <div class="nav-item active" data-target="intro"><span class="nav-num">01</span>Opening</div>
  <div class="nav-item" data-target="overview"><span class="nav-num">02</span>Event Overview</div>
  <div class="nav-item" data-target="phases"><span class="nav-num">03</span>5-Phase Plan</div>
  <div class="nav-item" data-target="money"><span class="nav-num">04</span>Money</div>
  <div class="nav-item" data-target="sponsors"><span class="nav-num">05</span>Sponsor Strategy</div>
  <div class="nav-item" data-target="objections"><span class="nav-num">06</span>Objections</div>
  <div class="nav-item" data-target="closing"><span class="nav-num">07</span>Closing Ask</div>
</nav>

<main class="main">
  <div class="page-header">
    <div class="badge"><span class="badge-dot"></span>Tomorrow's Pitch — Stats-O-Locked</div>
    <h1 id="hero-title">Your Full<br><em>Pitch Script</em></h1>
    <p>DATATHON 2026 · VIT Bhopal University · Panel Presentation</p>
  </div>

  <div class="howto">
    <div class="howto-card float-el" style="--dur:5s;--del:0s">
      <div class="howto-icon">🎤</div>
      <strong>Say It Out Loud</strong>
      <p>The speech text is written in natural spoken language. Read it as-is — don't improvise too much.</p>
    </div>
    <div class="howto-card float-el" style="--dur:6s;--del:.8s">
      <div class="howto-icon">💡</div>
      <strong>Yellow Tips = Delivery Notes</strong>
      <p>Yellow boxes are coaching cues: pause here, make eye contact, slow down, etc.</p>
    </div>
    <div class="howto-card float-el" style="--dur:4.5s;--del:1.4s">
      <div class="howto-icon">❓</div>
      <strong>Red Boxes = Objections</strong>
      <p>Anticipated tough questions from the panel with exact answers pre-written for you.</p>
    </div>
  </div>

  <button class="expand-btn" id="expand-btn">▼ Expand All Sections</button>

  <!-- SECTION 01 -->
  <div class="section" id="intro">
    <div class="section-header">
      <span class="section-num">01</span>
      <span class="section-title">The Opening — First 90 Seconds</span>
      <div class="section-divider"></div>
    </div>
    <div class="speech-card open">
      <div class="speech-card-header" data-toggle>
        <div style="display:flex;align-items:center;gap:12px">
          <span class="speech-tag tag-open">OPENING</span>
          <span class="speech-card-title">Start Here — Don't Skip This</span>
        </div>
        <span class="speech-chevron">▼</span>
      </div>
      <div class="speech-body">
        <p class="speech-text">"I want to start by being completely honest with everyone in this room. I know what some of you are thinking — <strong>we are two months old as a club. How on earth are we going to pull off a national-level hackathon?</strong></p>
        <p class="speech-text">I don't want to sell you a dream. I want to show you <strong>a plan</strong>. A plan that has a realistic budget, a step-by-step sponsor strategy, and a built-in safety net so that even if things go wrong, we don't lose money and we don't damage the club's reputation.</p>
        <p class="speech-text">By the end of the next ten minutes, I want each of you to walk out of this room with one feeling — <strong>not excitement, but confidence.</strong> The kind of confidence that comes from understanding every number, every risk, and every backup plan. So let me break it down."</p>
        <div class="coach-tip">
          <span class="coach-tip-icon">💡</span>
          <div class="coach-tip-text"><strong>DELIVERY:</strong> Say the first two sentences slowly. Make eye contact with the most skeptical person in the room when you say "how on earth." Then smile slightly and say "I want to show you a plan" with calm confidence — not excitement.</div>
        </div>
      </div>
    </div>
  </div>

  <!-- SECTION 02 -->
  <div class="section" id="overview">
    <div class="section-header">
      <span class="section-num">02</span>
      <span class="section-title">What DATATHON 2026 Actually Is</span>
      <div class="section-divider"></div>
    </div>
    <div class="speech-card">
      <div class="speech-card-header" data-toggle>
        <div style="display:flex;align-items:center;gap:12px">
          <span class="speech-tag tag-data">EVENT OVERVIEW</span>
          <span class="speech-card-title">The 30-Second Picture</span>
        </div>
        <span class="speech-chevron">▼</span>
      </div>
      <div class="speech-body">
        <p class="speech-text">"DATATHON 2026 is a national-level Data and AI Hackathon. Hybrid format — most of it runs online, which massively reduces our on-ground risk. The Grand Finale alone is offline, right here at VIT Bhopal.</p>
        <p class="speech-text">We're targeting <strong>500 to 800 student registrations from 50-plus colleges across India</strong>. The total prize pool is ₹4,00,000. Registration fee is ₹200 per person — but here's the key: <strong>no one pays before they pass a free MCQ qualifier.</strong> That one design choice is what protects us from dropouts, empty teams, and wasted effort.</p>
        <p class="speech-text">Four tracks — GenAI, Data Analytics, Social Impact AI, and FinTech. All four are areas where companies are actively hiring right now. That's not accidental — it's how we got 45 sponsor targets on our outreach list."</p>
        <div class="data-row">
          <div class="data-stat"><span class="data-stat-num" data-count="400000" data-prefix="₹" data-suffix="L" data-divisor="100000">₹4L</span><span class="data-stat-label">Prize Pool</span><div class="progress-bar"><div class="progress-fill" style="width:70%"></div></div></div>
          <div class="data-stat"><span class="data-stat-num">500–800</span><span class="data-stat-label">Target Registrations</span><div class="progress-bar"><div class="progress-fill" style="width:85%"></div></div></div>
          <div class="data-stat"><span class="data-stat-num" data-count="5">5</span><span class="data-stat-label">Phases</span><div class="progress-bar"><div class="progress-fill" style="width:50%"></div></div></div>
          <div class="data-stat"><span class="data-stat-num">8 Wks</span><span class="data-stat-label">Total Duration</span><div class="progress-bar"><div class="progress-fill" style="width:60%"></div></div></div>
          <div class="data-stat"><span class="data-stat-num" data-count="45">45</span><span class="data-stat-label">Sponsor Targets</span><div class="progress-bar"><div class="progress-fill" style="width:90%"></div></div></div>
          <div class="data-stat"><span class="data-stat-num">₹200</span><span class="data-stat-label">Reg. Fee / Person</span><div class="progress-bar"><div class="progress-fill" style="width:20%"></div></div></div>
        </div>
        <div class="coach-tip">
          <span class="coach-tip-icon">💡</span>
          <div class="coach-tip-text"><strong>PAUSE:</strong> After saying "₹4,00,000 prize pool" — give it 2 seconds. Let people react. Then immediately say "but here's the key" to redirect before anyone can ask "where's that money coming from?"</div>
        </div>
      </div>
    </div>
  </div>

  <!-- SECTION 03 -->
  <div class="section" id="phases">
    <div class="section-header">
      <span class="section-num">03</span>
      <span class="section-title">The 5-Phase Plan — Why It's Smart</span>
      <div class="section-divider"></div>
    </div>
    <div class="speech-card">
      <div class="speech-card-header" data-toggle>
        <div style="display:flex;align-items:center;gap:12px">
          <span class="speech-tag tag-answer">STRUCTURE</span>
          <span class="speech-card-title">Why 5 Phases Protects Us</span>
        </div>
        <span class="speech-chevron">▼</span>
      </div>
      <div class="speech-body">
        <p class="speech-text">"Let me explain why we didn't design this as a simple one-day hackathon. The 5-phase structure is <strong>our biggest operational protection</strong>.</p>
        <p class="speech-text">In Phase 1A — the MCQ qualifier — entry is free. Any student in India can attempt it. Only those who score 50 out of 100 get an unlock code to register. <strong>This means by the time someone pays us ₹200, they've already proven they're serious.</strong> No casual signups. No dropouts. No refund drama.</p>
        <p class="speech-text">The online phases cost us almost nothing extra and give us months of social media content, engagement, and sponsor visibility. <strong>You start with scale online, and go offline only when you've already filtered to the best.</strong>"</p>
        <ul class="phase-list">
          <li class="phase-item"><div class="phase-name">Phase 1A — Free MCQ Qualifier (Week 1)</div><div class="phase-desc">Open to all India. 40 questions, 60 mins. Only 50+ scorers get registration code. Free on HackerEarth.</div></li>
          <li class="phase-item"><div class="phase-name">Phase 1B — Idea Submission (Week 2–3)</div><div class="phase-desc">Registered & paid teams submit a 2-page idea brief. Expert panel shortlists top 300 teams.</div></li>
          <li class="phase-item"><div class="phase-name">Phase 2 — 72-Hr Prototype Sprint (Week 4–5)</div><div class="phase-desc">Online. Top 300 build and submit a working prototype. Virtual pitch to judges. Top 50 advance.</div></li>
          <li class="phase-item"><div class="phase-name">Phase 3 — MVP Sprint (Week 6)</div><div class="phase-desc">Top 50 teams build a full MVP in one week. Only top 10 go to the finale.</div></li>
          <li class="phase-item"><div class="phase-name">Phase 4 — Grand Finale (Week 7–8, Offline)</div><div class="phase-desc">2-day event at VIT Bhopal. Top 10 teams pitch live. Awards ceremony. 300–500 audience.</div></li>
        </ul>
        <div class="coach-tip">
          <span class="coach-tip-icon">💡</span>
          <div class="coach-tip-text"><strong>KEY POINT:</strong> Stress "20 to 60 people offline." Say it slowly: "Our offline event is for — at maximum — sixty people."</div>
        </div>
      </div>
    </div>
  </div>
"""
with open(p,'a',encoding='utf-8') as f:
    f.write(c)
print('Part2 written')
