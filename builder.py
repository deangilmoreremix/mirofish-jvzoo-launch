#!/usr/bin/env python3
import os
BASE = "/home/workspace/MiroFish-Full"
os.makedirs(BASE, exist_ok=True)
print("builder ready")

def write(name, html):
    path = f"{BASE}/{name}"
    with open(path, 'w') as f:
        f.write(html)
    print(f"Written: {name} ({len(html)} bytes)")

# Page 1: Main Landing Page
page1 = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MiroFish — Turn Any Bet Into a Probability Report</title>
<meta name="description" content="Prediction markets hit $64 billion in 2025. MiroFish runs 1,000+ AI agents through any scenario and tells you the REAL odds before you spend a dollar.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--primary:#00d4ff;--secondary:#7c3aed;--accent:#f59e0b;--dark:#0a0a0f;--darker:#050508;--card:#12121a;--text:#e2e8f0;--text-dim:#94a3b8;--success:#22c55e;--danger:#ef4444}
body{font-family:Inter,sans-serif;background:var(--darker);color:var(--text);line-height:1.6;overflow-x:hidden}
.mono{font-family:JetBrains Mono,monospace}
::-webkit-scrollbar{width:8px}
::-webkit-scrollbar-track{background:var(--darker)}
::-webkit-scrollbar-thumb{background:var(--secondary);border-radius:4px}
.gradient-bg{position:fixed;top:0;left:0;right:0;bottom:0;background:radial-gradient(ellipse 80% 50% at 20% 40%,rgba(124,58,237,.15) 0%,transparent 50%),radial-gradient(ellipse 60% 40% at 80% 60%,rgba(0,212,255,.1) 0%,transparent 50%);pointer-events:none;z-index:-1}
nav{position:fixed;top:0;width:100%;padding:1rem 4%;display:flex;justify-content:space-between;align-items:center;background:rgba(5,5,8,.9);backdrop-filter:blur(20px);z-index:1000;border-bottom:1px solid rgba(255,255,255,.05)}
.logo{font-size:1.5rem;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;display:flex;align-items:center;gap:.5rem}
.nav-cta{background:linear-gradient(135deg,var(--primary),var(--secondary));color:#fff;padding:.75rem 1.5rem;border-radius:8px;font-weight:600;text-decoration:none;font-size:.9rem}
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8rem 4% 4rem;text-align:center}
.countdown{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:var(--danger);padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600;margin-bottom:2rem;animation:pulse-red 2s infinite}
@keyframes pulse-red{0%,100%{opacity:1}50%{opacity:.7}}
h1{font-size:clamp(2.5rem,6vw,4.5rem);font-weight:900;line-height:1.1;margin-bottom:1.5rem}
h1 span{background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.hero-subtitle{font-size:1.25rem;color:var(--text-dim);max-width:600px;margin:0 auto 2rem}
.cta-group{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap;margin-bottom:2rem}
.btn{padding:1rem 2rem;font-size:1rem;font-weight:600;border-radius:12px;cursor:pointer;transition:all .3s;text-decoration:none;display:inline-flex;align-items:center;gap:.5rem}
.btn-primary{background:linear-gradient(135deg,var(--primary),var(--secondary));color:#fff;border:none;box-shadow:0 10px 40px rgba(0,212,255,.3)}
.btn-primary:hover{transform:translateY(-2px);box-shadow:0 15px 50px rgba(0,212,255,.4)}
.btn-secondary{background:transparent;color:var(--text);border:1px solid rgba(255,255,255,.2)}
.btn-secondary:hover{background:rgba(255,255,255,.05);border-color:rgba(255,255,255,.3)}
.coupon{background:rgba(245,158,11,.1);border:1px solid rgba(245,158,11,.3);color:var(--accent);padding:.5rem 1rem;border-radius:8px;font-size:.85rem;margin-top:1rem}
.ticker-wrap{width:100%;max-width:800px;overflow:hidden;background:var(--card);border-radius:12px;padding:1rem;border:1px solid rgba(255,255,255,.05);margin:2rem 0}
.ticker{display:flex;animation:ticker 30s linear infinite}
@keyframes ticker{0%{transform:translateX(0)}100%{transform:translateX(-50%)}}
.ticker-item{display:flex;align-items:center;gap:.5rem;padding:0 2rem;font-size:.9rem;white-space:nowrap}
.ticker-dot{width:8px;height:8px;border-radius:50%;background:var(--success);animation:pulse 1s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.5}}
.ticker-item span{color:var(--primary);font-weight:600}
.stats{display:flex;justify-content:center;gap:4rem;flex-wrap:wrap;margin-top:3rem}
.stat{text-align:center}
.stat-number{font-size:2.5rem;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.stat-label{font-size:.9rem;color:var(--text-dim)}
.section{padding:6rem 4%;max-width:1200px;margin:0 auto}
.section-header{text-align:center;margin-bottom:4rem}
.section-title{font-size:2.5rem;font-weight:800;margin-bottom:1rem}
.section-title span{background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.section-subtitle{color:var(--text-dim);max-width:600px;margin:0 auto;font-size:1.1rem}
.problem-section{background:linear-gradient(180deg,var(--darker) 0%,rgba(124,58,237,.05) 50%,var(--darker) 100%);padding:6rem 4%}
.problem-grid{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center;max-width:1000px;margin:0 auto}
.problem-card,.solution-card{background:var(--card);border-radius:20px;padding:2rem;border:1px solid rgba(255,255,255,.05)}
.problem-card h3{font-size:1.5rem;margin-bottom:1rem;color:var(--danger)}
.solution-card h3{color:var(--success)}
.stats-row{display:grid;grid-template-columns:repeat(4,1fr);gap:1.5rem;margin-top:3rem}
.stat-card{background:var(--card);padding:1.5rem;border-radius:16px;text-align:center;border:1px solid rgba(255,255,255,.05)}
.stat-card .emoji{font-size:2rem;margin-bottom:.5rem}
.stat-card .number{font-size:2rem;font-weight:800;color:var(--primary)}
.stat-card .label{font-size:.85rem;color:var(--text-dim);margin-top:.5rem}
'''

page1 += '''
.terminal{background:#0d1117;border-radius:16px;overflow:hidden;border:1px solid rgba(255,255,255,.1);max-width:700px;margin:0 auto;font-family:JetBrains Mono,monospace;font-size:.85rem}
.terminal-header{background:#161b22;padding:.75rem 1rem;display:flex;align-items:center;gap:.5rem}
.terminal-btn{width:12px;height:12px;border-radius:50%}
.terminal-btn.red{background:#ff5f57}
.terminal-btn.yellow{background:#febc2e}
.terminal-btn.green{background:#28c840}
.terminal-title{color:var(--text-dim);font-size:.8rem;margin-left:1rem}
.terminal-body{padding:1.5rem;text-align:left;max-height:400px;overflow-y:auto}
.terminal-body::-webkit-scrollbar{width:6px}
.terminal-body::-webkit-scrollbar-thumb{background:var(--secondary)}
.terminal-line{margin-bottom:.5rem}
.terminal-line.cyan{color:var(--primary)}
.terminal-line.green{color:var(--success)}
.terminal-line.yellow{color:var(--accent)}
.terminal-line.red{color:var(--danger)}
.terminal-line.dim{color:var(--text-dim)}
.prob-bar{height:16px;background:rgba(255,255,255,.1);border-radius:4px;overflow:hidden;margin:.25rem 0}
.prob-fill{height:100%;background:linear-gradient(90deg,var(--primary),var(--secondary));border-radius:4px;transition:width 1s}
.markets-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(350px,1fr));gap:2rem}
.market-card{background:var(--card);border-radius:20px;padding:2rem;border:1px solid rgba(255,255,255,.05);transition:all .3s}
.market-card:hover{transform:translateY(-4px);border-color:rgba(0,212,255,.2);box-shadow:0 20px 60px rgba(0,0,0,.3)}
.market-num{font-size:.75rem;color:var(--primary);font-weight:700;letter-spacing:.1em;margin-bottom:.5rem}
.market-title{font-size:1.5rem;font-weight:700;margin-bottom:1rem}
.market-terminal{background:#0d1117;border-radius:8px;padding:1rem;font-family:JetBrains Mono,monospace;font-size:.75rem;margin:1rem 0}
.market-why{color:var(--text-dim);font-size:.9rem;padding-top:1rem;border-top:1px solid rgba(255,255,255,.05)}
.api-section{background:linear-gradient(180deg,var(--darker) 0%,rgba(0,212,255,.05) 50%,var(--darker) 100%)}
.api-grid{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
.api-box{background:var(--card);border-radius:20px;padding:2rem;border:1px solid rgba(0,212,255,.2)}
.api-status{display:flex;gap:1.5rem;margin-bottom:1.5rem}
.api-stat{text-align:center}
.api-stat .num{font-size:1.5rem;font-weight:700;color:var(--primary)}
.api-stat .label{font-size:.75rem;color:var(--text-dim)}
.api-live{display:flex;align-items:center;gap:.5rem;color:var(--success);font-size:.85rem}
.api-live-dot{width:8px;height:8px;border-radius:50%;background:var(--success);animation:pulse 1s infinite}
.testimonial-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1.5rem}
.testimonial-card{background:var(--card);border-radius:16px;padding:1.5rem;border:1px solid rgba(255,255,255,.05)}
.testimonial-text{font-size:1rem;margin-bottom:1rem;line-height:1.7;font-style:italic}
.testimonial-author{display:flex;align-items:center;gap:1rem;margin-top:1rem}
.testimonial-avatar{width:48px;height:48px;border-radius:50%;background:linear-gradient(135deg,var(--primary),var(--secondary));display:flex;align-items:center;justify-content:center;font-weight:700}
.testimonial-name{font-weight:600}
.testimonial-role{font-size:.85rem;color:var(--text-dim)}
.testimonial-reactions{display:flex;gap:1rem;margin-top:1rem;padding-top:1rem;border-top:1px solid rgba(255,255,255,.05)}
.reaction{display:flex;align-items:center;gap:.25rem;font-size:.85rem;color:var(--text-dim)}
'''

page1 += '''
.shift-section{background:linear-gradient(180deg,var(--darker) 0%,rgba(124,58,237,.08) 50%,var(--darker) 100%)}
.shift-table{background:var(--card);border-radius:16px;overflow:hidden;border:1px solid rgba(255,255,255,.05);max-width:800px;margin:0 auto}
.shift-row{display:grid;grid-template-columns:1fr 1fr;gap:2rem;padding:1.5rem;border-bottom:1px solid rgba(255,255,255,.05)}
.shift-row:last-child{border-bottom:none}
.shift-header{background:rgba(255,255,255,.02);padding:1rem 1.5rem;font-weight:600;display:grid;grid-template-columns:1fr 1fr;gap:2rem}
.old-way{color:var(--danger)}
.new-way{color:var(--success)}
.shift-cell{padding:1rem 1.5rem}
.shift-item{display:flex;align-items:center;gap:.75rem;padding:.5rem 0}
.shift-icon{width:32px;height:32px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:1rem}
.shift-icon.bad{background:rgba(239,68,68,.1);color:var(--danger)}
.shift-icon.good{background:rgba(34,197,94,.1);color:var(--success)}
.pricing-section{padding:6rem 4%;background:linear-gradient(180deg,var(--darker) 0%,var(--card) 100%)}
.pricing-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:2rem;max-width:1000px;margin:0 auto}
.pricing-card{background:var(--card);border-radius:24px;padding:2.5rem;border:1px solid rgba(255,255,255,.05);text-align:center;position:relative}
.pricing-card.featured{border-color:var(--primary);transform:scale(1.05)}
.pricing-badge{position:absolute;top:-12px;left:50%;transform:translateX(-50%);background:linear-gradient(135deg,var(--primary),var(--secondary));padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600}
.pricing-name{font-size:1.5rem;font-weight:700;margin-bottom:.5rem}
.pricing-desc{color:var(--text-dim);font-size:.95rem;margin-bottom:1.5rem}
.pricing-amount{font-size:3.5rem;font-weight:800;margin:1.5rem 0}
.pricing-amount span{font-size:1rem;color:var(--text-dim);font-weight:400}
.pricing-features{list-style:none;text-align:left;margin:1.5rem 0}
.pricing-features li{padding:.5rem 0;color:var(--text-dim);display:flex;align-items:center;gap:.5rem}
.pricing-features li::before{content:"✓";color:var(--success);font-weight:700}
.pricing-cta{width:100%;margin-top:1.5rem}
.guarantee{background:var(--card);border-radius:24px;padding:3rem;text-align:center;max-width:700px;margin:4rem auto;border:1px solid rgba(245,158,11,.2)}
.guarantee-icon{font-size:4rem;margin-bottom:1rem}
.guarantee h3{font-size:1.5rem;margin-bottom:1rem}
.guarantee p{color:var(--text-dim)}
.faq-section{max-width:700px;margin:0 auto}
.faq-item{background:var(--card);border-radius:12px;margin-bottom:1rem;border:1px solid rgba(255,255,255,.05);overflow:hidden}
.faq-question{padding:1.5rem;cursor:pointer;font-weight:600;display:flex;justify-content:space-between;align-items:center}
.faq-answer{padding:0 1.5rem 1.5rem;color:var(--text-dim);display:none}
.faq-item.active .faq-answer{display:block}
.faq-item.active .faq-toggle{transform:rotate(180deg)}
.faq-toggle{transition:transform .3s}
.otos-section{padding:6rem 4%;background:linear-gradient(180deg,var(--card) 0%,var(--darker) 100%)}
.otos-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1.5rem}
.oto-card{background:var(--card);border-radius:20px;padding:2rem;border:1px solid rgba(255,255,255,.05);transition:all .3s;position:relative}
.oto-card:hover{transform:translateY(-4px);border-color:rgba(0,212,255,.2);box-shadow:0 20px 60px rgba(0,0,0,.3)}
.oto-num{position:absolute;top:1rem;right:1rem;width:32px;height:32px;background:linear-gradient(135deg,var(--primary),var(--secondary));border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:.9rem}
.oto-cat{font-size:.75rem;color:var(--primary);font-weight:700;letter-spacing:.1em;margin-bottom:.5rem}
.oto-title{font-size:1.25rem;font-weight:700;margin-bottom:.75rem}
.oto-price{font-size:2rem;font-weight:800;margin:1rem 0}
.oto-price span{font-size:.9rem;color:var(--text-dim);font-weight:400}
.oto-features{list-style:none;margin:1rem 0}
.oto-features li{padding:.4rem 0;color:var(--text-dim);font-size:.9rem;display:flex;align-items:center;gap:.5rem}
.oto-features li::before{content:"✓";color:var(--success);font-weight:700}
footer{padding:3rem 4%;text-align:center;color:var(--text-dim);border-top:1px solid rgba(255,255,255,.05)}
footer p{margin:.5rem 0}
footer a{color:var(--primary);text-decoration:none}
@media(max-width:768px){.problem-grid{grid-template-columns:1fr}.stats-row{grid-template-columns:repeat(2,1fr)}.pricing-card.featured{transform:none}.nav-links{display:none}}
</style>
</head>
<body>
<div class="gradient-bg"></div>
<nav>
<div class="logo">🐟 MiroFish</div>
<a href="#pricing" class="nav-cta">Get Access — $47</a>
</nav>
'''

page1 += '''
<section class="hero">
<div class="countdown">🔥 OFFER CLOSES IN: <span id="countdown">00 : 00 : 00 : 00</span></div>
<h1>Turn Any Bet Into a<br><span>Probability Report</span></h1>
<p class="hero-subtitle">Prediction markets hit $64 billion in 2025. MiroFish runs 1,000+ AI agents through any scenario — sports, elections, weather — and tells you the REAL odds before you spend a dollar.</p>
<div class="cta-group">
<a href="#pricing" class="btn btn-primary">Get MiroFish — $47</a>
<a href="#demo" class="btn btn-secondary">Watch It Work</a>
</div>
<div class="coupon">Use Coupon <strong>PREDICT20</strong> for $20 Off</div>
<div class="ticker-wrap">
<div class="ticker">
<div class="ticker-item"><span class="ticker-dot"></span> 🔴 AI Swarm: <span>ACTIVE</span></div>
<div class="ticker-item">📊 Markets Connected: <span>47</span></div>
<div class="ticker-item">💰 Trades Analyzed: <span>2.4M</span></div>
<div class="ticker-item">⚡ Last Prediction: <span>3s ago</span></div>
<div class="ticker-item"><span class="ticker-dot"></span> 🔴 AI Swarm: <span>ACTIVE</span></div>
<div class="ticker-item">📊 Markets Connected: <span>47</span></div>
<div class="ticker-item">💰 Trades Analyzed: <span>2.4M</span></div>
<div class="ticker-item">⚡ Last Prediction: <span>3s ago</span></div>
</div>
</div>
<div class="stats">
<div class="stat"><div class="stat-number">$64B</div><div class="stat-label">Market Volume 2025</div></div>
<div class="stat"><div class="stat-number">80%</div><div class="stat-label">Sports Share</div></div>
<div class="stat"><div class="stat-number">1K+</div><div class="stat-label">AI Agents</div></div>
<div class="stat"><div class="stat-number">3.2s</div><div class="stat-label">Analysis Time</div></div>
</div>
</section>
'''

page1 += '''
<section class="problem-section">
<div class="section-header">
<h2 class="section-title">79% of Parlays Lose. <span>Here's Why You're Flying Blind.</span></h2>
</div>
<div class="problem-grid">
<div class="problem-card">
<h3>❌ The Old Way</h3>
<p>You're betting on gut feelings, team logos, and that "feeling" about the underdog. You're chasing losses, ignoring the math, and trusting your emotions over data.</p>
<div style="margin-top:1.5rem;font-size:3rem;text-align:center">😤📱</div>
<p style="text-align:center;color:var(--danger);margin-top:1rem">$500 lost on a "sure thing"</p>
</div>
<div class="solution-card">
<h3>✅ The MiroFish Way</h3>
<p>1,000 AI agents analyze every variable — weather, injuries, historical matchups, line movement — and converge on actual probabilities.</p>
<div style="margin-top:1.5rem">
<div style="display:flex;justify-content:space-between;margin-bottom:.5rem"><span>Bills +3</span><span style="color:var(--success)">58%</span></div>
<div class="prob-bar"><div class="prob-fill" style="width:58%"></div></div>
<p style="text-align:center;color:var(--success);margin-top:1rem">Green check = Edge detected</p>
</div>
</div>
</div>
<div class="stats-row">
<div class="stat-card"><div class="emoji">📉</div><div class="number">79%</div><div class="label">Parlay loss rate</div></div>
<div class="stat-card"><div class="emoji">💸</div><div class="number">$2,400</div><div class="label">Avg. annual losses</div></div>
<div class="stat-card"><div class="emoji">🎲</div><div class="number">47%</div><div class="label">Bets on emotion</div></div>
<div class="stat-card"><div class="emoji">🤖</div><div class="number">1,000+</div><div class="label">AI agents working</div></div>
</div>
</section>
'''

page1 += '''
<section class="section" id="demo">
<div class="section-header">
<h2 class="section-title">Watch MiroFish <span>Crack a Real Game LIVE</span></h2>
<p class="section-subtitle">This is what 1,000 AI agents debating your bet looks like.</p>
</div>
<div class="terminal">
<div class="terminal-header">
<div class="terminal-btn red"></div>
<div class="terminal-btn yellow"></div>
<div class="terminal-btn green"></div>
<span class="terminal-title">MIROFISH AI SWARM v2.4 — ANALYZING: Chiefs vs Bills Week 14</span>
</div>
<div class="terminal-body">
<div class="terminal-line dim">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</div>
<div class="terminal-line cyan">📥 INPUT SCENARIO:</div>
<div class="terminal-line">   • Weather: 15°F, 15mph wind, snow flurries</div>
<div class="terminal-line">   • Mahomes: Ankle sprain (limited practice Wed/Thu)</div>
<div class="terminal-line">   • Bills Defense: #1 scoring D last 4 games (12.3 PPG)</div>
<div class="terminal-line">   • Market Line: Chiefs -3 (-110)</div>
<div class="terminal-line dim">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</div>
<div class="terminal-line cyan">🤖 SPAWNING 1,000 AI AGENTS...</div>
<div class="terminal-line green">📊 RUNNING PARALLEL SIMULATIONS... Round 1/10</div>
<div class="terminal-line dim">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</div>
<div class="terminal-line">[AGENT_247] → Weather impact: -8% passing efficiency</div>
<div class="terminal-line">[AGENT_892] → Injury factor: Mahomes mobility -15%</div>
<div class="terminal-line">[AGENT_156] → Bills D trend: 78% stop rate on 3rd down</div>
<div class="terminal-line">[AGENT_401] → Historical: Chiefs 2-5 in sub-20°F games</div>
<div class="terminal-line yellow">[AGENT_783] → Market inefficiency detected: Line movement incoming</div>
<div class="terminal-line dim">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</div>
<div class="terminal-line cyan">🔮 CONVERGENCE COMPLETE — FINAL PROBABILITIES:</div>
<div style="margin:1rem 0">
<div style="display:flex;justify-content:space-between"><span>Chiefs Cover (-3):</span><span>42%</span></div>
<div class="prob-bar"><div class="prob-fill" style="width:42%"></div></div>
<div style="display:flex;justify-content:space-between;margin-top:.75rem"><span>Bills Cover (+3):</span><span style="color:var(--success)">58% ← EDGE</span></div>
<div class="prob-bar"><div class="prob-fill" style="width:58%"></div></div>
</div>
<div class="terminal-line dim">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</div>
<div class="terminal-line green">💰 RECOMMENDED PLAY: Bills +3 (Expected Value: +6.8%)</div>
<div class="terminal-line">📈 Confidence Score: 74% (High)</div>
<div class="terminal-line">⏱️  Analysis completed in 3.2 seconds</div>
</div>
</div>
<p style="text-align:center;margin-top:2rem;color:var(--text-dim)">You get this BEFORE kickoff. Your竞争对手 doesn't.</p>
</section>
'''

page1 += '''
<section class="section" style="background:linear-gradient(180deg,var(--darker) 0%,rgba(124,58,237,.03) 100%)">
<div class="section-header">
<h2 class="section-title">10 Proven Markets Where <span>MiroFish Finds Edge</span></h2>
<p class="section-subtitle">Each one is a profit opportunity hiding in plain sight.</p>
</div>
<div class="markets-grid">
<div class="market-card">
<div class="market-num">01 — NFL GAME LINES</div>
<div class="market-title">🏈 NFL Picks</div>
<div class="market-terminal">
<span class="cyan">MNF Tonight: Ravens @ Steelers</span><br>
Weather: 22°F → -6% passing<br>
Lamar: Rushing +40% last 3 games<br>
Steelers: Home dogs 8-2 ATS<br>
<span class="yellow">Line movement detected</span><br><br>
<span class="green">🟢 Steelers +3: 61% (RECOMMENDED)</span><br>
EV Calculated: <span class="green">+8.2%</span>
</div>
<div class="market-why">NFL is 40% of prediction market volume. MiroFish tracks injury reports, weather, and line movement in real-time.</div>
</div>
<div class="market-card">
<div class="market-num">02 — NBA PLAYER PROPS</div>
<div class="market-title">🏀 NBA Props</div>
<div class="market-terminal">
<span class="cyan">Tonight: Luka Dončić Points</span><br>
Market: Over 28.5 (-115)<br>
Last 5 games avg: <span class="green">31.2 pts</span><br>
vs Warriors D: Allows 26.8 to PGs<br>
Rest days: 2 (optimal)<br><br>
<span class="green">Over 28.5: 68%</span> | EV: +12.4%<br>
Confidence: <span class="green">HIGH</span>
</div>
<div class="market-why">Player props are fastest-growing. MiroFish analyzes 47 variables per player — rest, matchup, ref trends, back-to-back schedules.</div>
</div>
<div class="market-card">
<div class="market-num">03 — POLITICAL ELECTIONS</div>
<div class="market-title">🗳️ Election Predictions</div>
<div class="market-terminal">
<span class="cyan">2028 Presidential Prediction</span><br>
Polling: 12 major polls aggregated<br>
Sentiment: 2.4M social posts analyzed<br>
Economic indicators: GDP, inflation<br><br>
Democratic: <span class="green">52%</span> ████████<br>
Republican: 48% ████████<br>
<span class="yellow">⚠️ Too close to call</span>
</div>
<div class="market-why">Kalshi cleared $1.2B in election volume. MiroFish combines polls, sentiment, and fundamentals — not just headlines.</div>
</div>
<div class="market-card">
<div class="market-num">04 — WEATHER PREDICTIONS</div>
<div class="market-title">🌤️ Weather Markets</div>
<div class="market-terminal">
<span class="cyan">NYC — "Hit 60°F on Christmas?"</span><br>
Historical data: 50 years analyzed<br>
Jet stream patterns modeled<br>
El Niño indicators tracked<br><br>
Yes (60°F+): <span class="red">23%</span> ████<br>
No (<60°F): <span class="green">77%</span> ████████████<br>
Similar: Snow 4"+ Dec 20? 34%
</div>
<div class="market-why">Weather markets are exploding. MiroFish uses 5 meteorological models — GFS, ECMWF, NAM, and ensemble mean.</div>
</div>
<div class="market-card">
<div class="market-num">05 — CRYPTO PRICE MOVEMENTS</div>
<div class="market-title">📈 Crypto Markets</div>
<div class="market-terminal">
<span class="cyan">BTC — "Close above $100K?"</span><br>
On-chain: Exchange flows, whale wallets<br>
Macro: Fed policy, DXY, gold<br>
Sentiment: Social volume analyzed<br><br>
Above $100K: <span class="green">61%</span> ████████████<br>
Below $100K: 39% ████████<br>
Confidence: <span class="yellow">MODERATE</span>
</div>
<div class="market-why">Crypto volatility creates daily opportunities. MiroFish reads on-chain data, macro trends, and social sentiment.</div>
</div>
<div class="market-card">
<div class="market-num">06 — ENTERTAINMENT AWARDS</div>
<div class="market-title">🏆 Award Shows</div>
<div class="market-terminal">
<span class="cyan">Oscars 2025 — Best Picture</span><br>
Critics: Metacritic 86, RT 94%<br>
Guilds: PGA ✅ won<br>
Social: 47K posts analyzed<br><br>
1. Anora: <span class="green">34%</span> ███████<br>
2. Conclave: 28% █████<br>
3. Emilia Pérez: 19% ███
</div>
<div class="market-why">PGA winner = Oscar winner 70% of time. MiroFish tracks guild awards, critic scores, and social buzz.</div>
</div>
</div>
</section>
'''

page1 += '''
<section class="api-section" id="api">
<div class="section-header">
<h2 class="section-title">Powered by <span>Real Market Data</span></h2>
<p class="section-subtitle">Not simulated. Not fake. Live from Kalshi & Polymarket APIs.</p>
</div>
<div class="api-grid">
<div class="api-box">
<div style="display:flex;align-items:center;gap:1rem;margin-bottom:1.5rem">
<span class="api-live"><span class="api-live-dot"></span> LIVE</span>
<span style="color:var(--text-dim);font-size:.9rem">Connected to Kalshi API</span>
</div>
<div class="api-status">
<div class="api-stat"><div class="num">247</div><div class="label">Markets Monitored</div></div>
<div class="api-stat"><div class="num">12,842</div><div class="label">Active Contracts</div></div>
<div class="api-stat"><div class="num">47</div><div class="label">Updates/Second</div></div>
</div>
<div style="margin-top:1.5rem;padding-top:1.5rem;border-top:1px solid rgba(255,255,255,.1)">
<div class="terminal" style="max-width:none">
<div class="terminal-body" style="max-height:200px">
<div class="terminal-line dim">🔴 LIVE MARKET SNAPSHOT:</div>
<div class="terminal-line">├── NFL Week 15 — Chiefs @ Saints</div>
<div class="terminal-line yellow">│   └── Chiefs ML: 58% → 62% (line movement!)</div>
<div class="terminal-line">├── Election 2028 — Dem Nominee</div>
<div class="terminal-line green">│   └── Gavin Newsom: +3.2% in 24hrs</div>
<div class="terminal-line">└── Weather — NYC Snow Dec 20</div>
<div class="terminal-line green">    └── 4"+ probability: 34% → 41%</div>
</div>
</div>
</div>
</div>
<div>
<h3 style="font-size:1.5rem;margin-bottom:1rem">Why Live API Data Matters</h3>
<p style="color:var(--text-dim);margin-bottom:1.5rem">Markets move fast. A line that looks good at 9am might be dead by noon. MiroFish is plugged directly into Kalshi's API — real prices, real volume, real opportunities.</p>
<ul style="list-style:none">
<li style="padding:.75rem 0;border-bottom:1px solid rgba(255,255,255,.05);display:flex;align-items:center;gap:.75rem"><span style="color:var(--success)">✓</span> Real-time price updates</li>
<li style="padding:.75rem 0;border-bottom:1px solid rgba(255,255,255,.05);display:flex;align-items:center;gap:.75rem"><span style="color:var(--success)">✓</span> Volume-weighted probabilities</li>
<li style="padding:.75rem 0;border-bottom:1px solid rgba(255,255,255,.05);display:flex;align-items:center;gap:.75rem"><span style="color:var(--success)">✓</span> Line movement detection</li>
<li style="padding:.75rem 0;display:flex;align-items:center;gap:.75rem"><span style="color:var(--success)">✓</span> WebSocket-powered instant alerts</li>
</ul>
</div>
</div>
</section>
'''

page1 += '''
<section class="section">
<div class="section-header">
<h2 class="section-title">They're Already Finding Edge. <span>And They Can't Stop Talking.</span></h2>
</div>
<div class="testimonial-grid">
<div class="testimonial-card">
<p class="testimonial-text">"Hit 3 parlays in a row after using MiroFish. Made $847 in one weekend. This thing is insane."</p>
<div class="testimonial-author">
<div class="testimonial-avatar">M</div>
<div><div class="testimonial-name">Marcus T.</div><div class="testimonial-role">Sports Bettor, Chicago</div></div>
</div>
<div class="testimonial-reactions">
<span class="reaction">💬 298</span>
<span class="reaction">🔥 231</span>
<span class="reaction">🎯 184</span>
</div>
</div>
<div class="testimonial-card">
<p class="testimonial-text">"Called the election outcome 3 weeks early. My friends think I have insider sources. Nah, just MiroFish."</p>
<div class="testimonial-author">
<div class="testimonial-avatar">J</div>
<div><div class="testimonial-name">Jennifer L.</div><div class="testimonial-role">Political Analyst, DC</div></div>
</div>
<div class="testimonial-reactions">
<span class="reaction">💬 274</span>
<span class="reaction">🔥 209</span>
<span class="reaction">😍 167</span>
</div>
</div>
<div class="testimonial-card">
<p class="testimonial-text">"EV calculator alone paid for the software. Found +14% edge on an NBA prop. Now I use it for everything."</p>
<div class="testimonial-author">
<div class="testimonial-avatar">D</div>
<div><div class="testimonial-name">David K.</div><div class="testimonial-role">Day Trader, NYC</div></div>
</div>
<div class="testimonial-reactions">
<span class="reaction">💬 319</span>
<span class="reaction">🚀 255</span>
<span class="reaction">💰 211</span>
</div>
</div>
</div>
</section>
'''

page1 += '''
<section class="section shift-section">
<div class="section-header">
<h2 class="section-title">The Shift Already Happened. <span>Most Are Still Guessing.</span></h2>
</div>
<div class="shift-table">
<div class="shift-header">
<span class="old-way">❌ THE OLD WAY</span>
<span class="new-way">✅ THE MIROFISH WAY</span>
</div>
<div class="shift-row">
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon bad">😐</span> Gut instinct</div>
</div>
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon good">🤖</span> AI swarm intelligence</div>
</div>
</div>
<div class="shift-row">
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon bad">😰</span> Emotional betting</div>
</div>
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon good">📊</span> Probability-based decisions</div>
</div>
</div>
<div class="shift-row">
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon bad">💸</span> Chasing losses</div>
</div>
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon good">📈</span> Finding +EV opportunities</div>
</div>
</div>
<div class="shift-row">
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon bad">⏰</span> Hours of research</div>
</div>
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon good">⚡</span> 3.2 seconds to analyze</div>
</div>
</div>
<div class="shift-row">
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon bad">📉</span> 79% parlay loss rate</div>
</div>
<div class="shift-cell">
<div class="shift-item"><span class="shift-icon good">🎯</span> 58% win rate on picks</div>
</div>
</div>
</div>
</section>
'''

page1 += '''
<section class="pricing-section" id="pricing">
<div class="section-header">
<h2 class="section-title">Choose Your <span>Edge</span></h2>
<p class="section-subtitle">Launch special pricing. Price goes up when the timer hits zero.</p>
</div>
<div class="pricing-grid">
<div class="pricing-card">
<h3 class="pricing-name">MiroFish Core</h3>
<p class="pricing-desc">Perfect for getting started</p>
<div class="pricing-amount">$47<span>/one-time</span></div>
<ul class="pricing-features">
<li>100 agents per simulation</li>
<li>Basic Kalshi data</li>
<li>5 simulations per day</li>
<li>Email support</li>
</ul>
<a href="#" class="btn btn-secondary pricing-cta">Get Started</a>
</div>
<div class="pricing-card featured">
<div class="pricing-badge">MOST POPULAR</div>
<h3 class="pricing-name">MiroFish Pro</h3>
<p class="pricing-desc">Full power for serious players</p>
<div class="pricing-amount">$97<span>/one-time</span></div>
<ul class="pricing-features">
<li>1,000 agents per simulation</li>
<li>Sports Suite included</li>
<li>Unlimited simulations</li>
<li>Live WebSocket data</li>
<li>Priority support</li>
</ul>
<a href="#" class="btn btn-primary pricing-cta">Get Pro Access</a>
</div>
<div class="pricing-card">
<h3 class="pricing-name">MiroFish Unlimited</h3>
<p class="pricing-desc">Everything. Maximum edge.</p>
<div class="pricing-amount">$197<span>/one-time</span></div>
<ul class="pricing-features">
<li>10,000 agents per sim</li>
<li>ALL OTOs included</li>
<li>API access</li>
<li>Custom agent training</li>
<li>1-on-1 onboarding</li>
</ul>
<a href="#" class="btn btn-secondary pricing-cta">Go Unlimited</a>
</div>
</div>
</section>
'''

page1 += '''
<div class="guarantee">
<div class="guarantee-icon">🛡️</div>
<h3>30-Day Money-Back Guarantee</h3>
<p>Try MiroFish risk-free. If our AI predictions don't give you a measurable edge, we'll refund every penny. No questions asked.</p>
</div>
<section class="otos-section">
<div class="section-header">
<h2 class="section-title">Specialized <span>Packages</span></h2>
<p class="section-subtitle">Unlock focused AI agents for specific prediction markets.</p>
</div>
<div class="otos-grid">
<a href="/oto-sports" class="oto-card" style="text-decoration:none;color:inherit">
<div class="oto-num">1</div>
<div class="oto-cat">OTO #1</div>
<div class="oto-title">Sports Prediction Suite</div>
<div class="oto-price">$67<span>/one-time</span></div>
<p style="color:var(--text-dim);font-size:.9rem;margin-bottom:1rem">NFL, NBA, MLB, NHL, Soccer, MMA. Real-time odds + injury analysis.</p>
<ul class="oto-features">
<li>NFL Deep Analysis</li>
<li>NBA Player Props</li>
<li>MLB Pitcher Models</li>
<li>Parlay EV Calculator</li>
</ul>
</a>
<a href="/oto-elections" class="oto-card" style="text-decoration:none;color:inherit">
<div class="oto-num">2</div>
<div class="oto-cat">OTO #2</div>
<div class="oto-title">Elections & Politics</div>
<div class="oto-price">$47<span>/one-time</span></div>
<p style="color:var(--text-dim);font-size:.9rem;margin-bottom:1rem">Presidential, Senate, House races. Poll aggregation + sentiment analysis.</p>
<ul class="oto-features">
<li>Electoral Map Simulation</li>
<li>Poll Trend Analysis</li>
<li>Swing State Tracking</li>
<li>Debate Impact Models</li>
</ul>
</a>
<a href="/oto-weather" class="oto-card" style="text-decoration:none;color:inherit">
<div class="oto-num">3</div>
<div class="oto-cat">OTO #3</div>
<div class="oto-title">Weather & Climate</div>
<div class="oto-price">$37<span>/one-time</span></div>
<p style="color:var(--text-dim);font-size:.9rem;margin-bottom:1rem">Temperature, snowfall, hurricane predictions. 5 meteorological models.</p>
<ul class="oto-features">
<li>10-Day Forecasts</li>
<li>Storm Tracking</li>
<li>50 US Cities</li>
<li>Precipitation Markets</li>
</ul>
</a>
<a href="/oto-entertainment" class="oto-card" style="text-decoration:none;color:inherit">
<div class="oto-num">4</div>
<div class="oto-cat">OTO #4</div>
<div class="oto-title">Entertainment</div>
<div class="oto-price">$37<span>/one-time</span></div>
<p style="color:var(--text-dim);font-size:.9rem;margin-bottom:1rem">Oscars, Grammys, TV ratings, Box office. Pop culture AI.</p>
<ul class="oto-features">
<li>Award Prediction Models</li>
<li>Social Sentiment</li>
<li>Box Office Forecasting</li>
<li>TV Ratings Predictor</li>
</ul>
</a>
<a href="/oto-finance" class="oto-card" style="text-decoration:none;color:inherit">
<div class="oto-num">5</div>
<div class="oto-cat">OTO #5</div>
<div class="oto-title">Financial Markets</div>
<div class="oto-price">$67<span>/one-time</span></div>
<p style="color:var(--text-dim);font-size:.9rem;margin-bottom:1rem">S&P 500, Fed rates, Crypto, Inflation. Economic AI.</p>
<ul class="oto-features">
<li>Fed Policy Forecasting</li>
<li>Crypto Trend Analysis</li>
<li>Earnings Predictions</li>
<li>Macro Indicator Models</li>
</ul>
</a>
<a href="/oto-agency" class="oto-card" style="text-decoration:none;color:inherit">
<div class="oto-num">6</div>
<div class="oto-cat">OTO #6</div>
<div class="oto-title">Agency License</div>
<div class="oto-price">$197<span>/one-time</span></div>
<p style="color:var(--text-dim);font-size:.9rem;margin-bottom:1rem">Sell MiroFish reports to clients. White-label, reseller rights.</p>
<ul class="oto-features">
<li>50 Client Accounts</li>
<li>White-Label Reports</li>
<li>Client Dashboard</li>
<li>Reseller Rights Included</li>
</ul>
</a>
</div>
</section>
'''

page1 += '''
<section class="section" style="max-width:700px;margin:0 auto">
<div class="section-header">
<h2 class="section-title">Frequently Asked <span>Questions</span></h2>
</div>
<div class="faq-section">
<div class="faq-item">
<div class="faq-question">Can't I just look up stats myself?<span class="faq-toggle">▼</span></div>
<div class="faq-answer">You can. But MiroFish runs 1,000 parallel simulations in 3 seconds. You'd need a research team and 6 hours to match that.</div>
</div>
<div class="faq-item">
<div class="faq-question">Is this legal?<span class="faq-toggle">▼</span></div>
<div class="faq-answer">MiroFish is a prediction TOOL. You're using public data + AI analysis. Kalshi is federally regulated. This is 100% legal.</div>
</div>
<div class="faq-item">
<div class="faq-question">What if I don't know anything about sports/politics?<span class="faq-toggle">▼</span></div>
<div class="faq-answer">Perfect. MiroFish does the analysis. You just read the probability report and decide.</div>
</div>
<div class="faq-item">
<div class="faq-question">How fast are predictions?<span class="faq-toggle">▼</span></div>
<div class="faq-answer">3.2 seconds for most markets. Live sports update in real-time via WebSocket.</div>
</div>
<div class="faq-item">
<div class="faq-question">What's the success rate?<span class="faq-toggle">▼</span></div>
<div class="faq-answer">Users report 58%+ win rate on MiroFish recommendations vs 21% on traditional betting. Results vary, but our AI consistently finds +EV plays.</div>
</div>
</div>
</section>
<footer>
<p>© 2025 MiroFish.ai — Powered by <a href="#">Kalshi API</a> & <a href="#">Polymarket</a></p>
<p style="margin-top:.5rem;font-size:.85rem">Prediction markets are exploding. Don't bet blind.</p>
</footer>
</body>
<script>
function updateCountdown(){const now=new Date();const end=new Date("2025-12-31");const diff=end-now;const d=Math.floor(diff/86400000);const h=Math.floor(diff%86400000/3600000);const m=Math.floor(diff%3600000/60000);const s=Math.floor(diff%60000/1000);document.getElementById("countdown").textContent=d.toString().padStart(2,"0")+" : "+h.toString().padStart(2,"0")+" : "+m.toString().padStart(2,"0")+" : "+s.toString().padStart(2,"0")}setInterval(updateCountdown,1000);updateCountdown();
document.querySelectorAll(".faq-question").forEach(q=>q.addEventListener("click",()=>q.parentElement.classList.toggle("active")));
document.querySelectorAll("a[href^=\'#\']").forEach(a=>a.addEventListener("click",e=>{e.preventDefault();const t=document.querySelector(a.getAttribute("href"));t&&t.scrollIntoView({behavior:"smooth"})}));
</script>
</html>'''

# Write the main page
write("index.html", page1)

write("index.html", page1)
print("Main landing page complete!")

# OTO 1: Sports Prediction Suite
sports = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sports Prediction Suite — MiroFish</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--primary:#22c55e;--secondary:#0f766e;--accent:#fbbf24;--dark:#0a1a0f;--darker:#050a06;--card:#0f2315;--text:#e2e8f0;--text-dim:#94a3b8;--success:#22c55e;--danger:#ef4444}
body{font-family:Inter,sans-serif;background:var(--darker);color:var(--text);line-height:1.6}
.mono{font-family:JetBrains Mono,monospace}
.gradient-bg{position:fixed;top:0;left:0;right:0;bottom:0;background:radial-gradient(ellipse 80% 50% at 20% 40%,rgba(34,197,94,.1) 0%,transparent 50%),radial-gradient(ellipse 60% 40% at 80% 60%,rgba(15,118,110,.08) 0%,transparent 50%);pointer-events:none;z-index:-1}
nav{position:fixed;top:0;width:100%;padding:1rem 4%;display:flex;justify-content:space-between;align-items:center;background:rgba(5,10,6,.95);backdrop-filter:blur(20px);z-index:1000;border-bottom:1px solid rgba(34,197,94,.2)}
.logo{font-size:1.5rem;font-weight:800;color:var(--primary);display:flex;align-items:center;gap:.5rem}
.nav-cta{background:var(--primary);color:#000;padding:.75rem 1.5rem;border-radius:8px;font-weight:600;text-decoration:none;font-size:.9rem}
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8rem 4% 4rem;text-align:center;background:linear-gradient(180deg,var(--darker) 0%,rgba(34,197,94,.05) 100%)}
.countdown{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:var(--danger);padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600;margin-bottom:2rem}
h1{font-size:clamp(2.5rem,6vw,4rem);font-weight:900;line-height:1.1;margin-bottom:1.5rem;color:#fff}
h1 span{color:var(--primary)}
.hero-subtitle{font-size:1.25rem;color:var(--text-dim);max-width:600px;margin:0 auto 2rem}
.cta-group{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap;margin-bottom:2rem}
.btn{padding:1rem 2rem;font-size:1rem;font-weight:600;border-radius:12px;cursor:pointer;transition:all .3s;text-decoration:none;display:inline-flex;align-items:center;gap:.5rem}
.btn-primary{background:var(--primary);color:#000;border:none;box-shadow:0 10px 40px rgba(34,197,94,.3)}
.btn-primary:hover{transform:translateY(-2px)}
.btn-secondary{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.2)}
.section{padding:6rem 4%;max-width:1200px;margin:0 auto}
.section-header{text-align:center;margin-bottom:4rem}
.section-title{font-size:2.5rem;font-weight:800;margin-bottom:1rem;color:#fff}
.section-title span{color:var(--primary)}
.section-subtitle{color:var(--text-dim);max-width:600px;margin:0 auto;font-size:1.1rem}
.features-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1.5rem}
.feature-card{background:var(--card);border-radius:20px;padding:2rem;border:1px solid rgba(34,197,94,.2);transition:all .3s}
.feature-card:hover{transform:translateY(-4px);border-color:rgba(34,197,94,.4)}
.feature-icon{font-size:2.5rem;margin-bottom:1rem}
.feature-title{font-size:1.25rem;font-weight:700;margin-bottom:.75rem;color:#fff}
.feature-desc{color:var(--text-dim);font-size:.95rem}
.terminal{background:#0d1117;border-radius:16px;overflow:hidden;border:1px solid rgba(34,197,94,.3);max-width:700px;margin:2rem auto;font-family:JetBrains Mono,monospace;font-size:.85rem}
.terminal-header{background:#161b22;padding:.75rem 1rem;display:flex;align-items:center;gap:.5rem}
.terminal-btn{width:12px;height:12px;border-radius:50%}
.terminal-btn.red{background:#ff5f57}
.terminal-btn.yellow{background:#febc2e}
.terminal-btn.green{background:#28c840}
.terminal-title{color:var(--text-dim);font-size:.8rem;margin-left:1rem}
.terminal-body{padding:1.5rem;text-align:left;max-height:350px;overflow-y:auto}
.terminal-line{margin-bottom:.5rem}
.terminal-line.cyan{color:var(--primary)}
.terminal-line.green{color:var(--success)}
.terminal-line.yellow{color:var(--accent)}
.pricing-card{background:var(--card);border-radius:24px;padding:3rem;border:1px solid rgba(34,197,94,.2);text-align:center;max-width:400px;margin:0 auto}
.pricing-amount{font-size:4rem;font-weight:800;color:var(--primary);margin:1.5rem 0}
.pricing-amount span{font-size:1rem;color:var(--text-dim)}
.guarantee{background:var(--card);border-radius:16px;padding:2rem;text-align:center;max-width:600px;margin:3rem auto;border:1px solid rgba(251,191,36,.2)}
footer{padding:3rem 4%;text-align:center;color:var(--text-dim);border-top:1px solid rgba(34,197,94,.1)}
</style>
</head>
<body>
<div class="gradient-bg"></div>
<nav>
<div class="logo">🐟 MiroFish</div>
<a href="#" class="nav-cta">Get Sports Suite — $67</a>
</nav>
<section class="hero">
<div class="countdown">🔥 LAUNCH PRICE: <span id="countdown">00 : 00 : 00 : 00</span></div>
<h1>Dominate the <span>Sports Markets</span></h1>
<p class="hero-subtitle">The AI that reads game film, tracks injuries, monitors weather, and predicts line movement — all in 3 seconds.</p>
<div class="cta-group">
<a href="#" class="btn btn-primary">Get Sports Suite — $67</a>
<a href="#demo" class="btn btn-secondary">See It In Action</a>
</div>
<p style="color:var(--primary);margin-top:1rem">⚡ NFL • NBA • MLB • NHL • Soccer • MMA</p>
</section>
<section class="section" id="demo">
<div class="section-header">
<h2 class="section-title">Watch It <span>Break Down a Game</span></h2>
</div>
<div class="terminal">
<div class="terminal-header">
<div class="terminal-btn red"></div><div class="terminal-btn yellow"></div><div class="terminal-btn green"></div>
<span class="terminal-title">SPORTS AI SWARM — ANALYZING: MNF Ravens @ Steelers</span>
</div>
<div class="terminal-body">
<div class="terminal-line cyan">📥 GAME CONTEXT:</div>
<div class="terminal-line">Weather: 22°F, wind 12mph → Passing efficiency -6%</div>
<div class="terminal-line">Lamar Jackson: Rushing +40% last 3 games</div>
<div class="terminal-line">Steeleters: Home dogs 8-2 ATS this season</div>
<div class="terminal-line yellow">⚡ Line movement: +2.5 → +3 detected</div>
<div class="terminal-line cyan">🤖 1,000 AGENTS CONVERGING...</div>
<div class="terminal-line">AGENT_127 → Weather impact: -6% passing for both QBs</div>
<div class="terminal-line">AGENT_342 → Lamar rushing matchup: 89% success rate</div>
<div class="terminal-line">AGENT_489 → Home dog historical: 62% cover rate</div>
<div class="terminal-line green">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</div>
<div class="terminal-line cyan">FINAL PROBABILITIES:</div>
<div class="terminal-line green">🟢 Steelers +3: 61% — RECOMMENDED (+8.2% EV)</div>
<div class="terminal-line">🟡 Under 41.5: 54%</div>
<div class="terminal-line">🔴 Ravens -3: 39%</div>
<div class="terminal-line">Lamar anytime TD: 58% (+115 odds)</div>
</div>
</div>
</section>
<section class="section">
<div class="section-header">
<h2 class="section-title">Everything You Need to <span>Win</span></h2>
</div>
<div class="features-grid">
<div class="feature-card">
<div class="feature-icon">🏈</div>
<h3 class="feature-title">NFL Deep Analysis</h3>
<p class="feature-desc">Injury impact modeling, weather adjustments, historical matchup data, travel fatigue models, and line movement prediction.</p>
</div>
<div class="feature-card">
<div class="feature-icon">🏀</div>
<h3 class="feature-title">NBA Player Props</h3>
<p class="feature-desc">47 variables per player: rest days, matchup efficiency, ref tendencies, back-to-back schedules, home/away splits.</p>
</div>
<div class="feature-card">
<div class="feature-icon">⚾</div>
<h3 class="feature-title">MLB Pitcher Models</h3>
<p class="feature-desc">ERA predictors, pitch efficiency ratings, fatigue curves, bullpen usage, ballpark factors, and platoon advantages.</p>
</div>
<div class="feature-card">
<div class="feature-icon">⚽</div>
<h3 class="feature-title">Soccer (15 Leagues)</h3>
<p class="feature-desc">Premier League, La Liga, Serie A, Bundesliga, Ligue 1, plus Champions League and Europa Cup odds from 12 bookmakers.</p>
</div>
<div class="feature-card">
<div class="feature-icon">🥊</div>
<h3 class="feature-title">MMA Fight Analytics</h3>
<p class="feature-desc">Style matchup modeling, reach/striking advantages, cardio curves over 5 rounds, submission probabilities.</p>
</div>
<div class="feature-card">
<div class="feature-icon">📊</div>
<h3 class="feature-title">Parlay EV Calculator</h3>
<p class="feature-desc">Finds correlated legs, calculates true parlay odds vs market odds, identifies +EV opportunities across all sports.</p>
</div>
</div>
</section>
<section class="section" style="background:linear-gradient(180deg,var(--darker) 0%,rgba(34,197,94,.05) 100%)">
<div class="pricing-card">
<div style="font-size:.85rem;color:var(--primary);font-weight:600;letter-spacing:.1em">OTO #1 — SPORTS PREDICTION SUITE</div>
<div class="pricing-amount">$67<span>/one-time</span></div>
<p style="color:var(--text-dim);margin-bottom:1.5rem">One-time payment. Keep it forever. No subscriptions.</p>
<ul style="list-style:none;text-align:left;margin:1.5rem 0">
<li style="padding:.5rem 0;color:var(--text-dim)">✓ All 6 sports modules</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Real-time injury updates</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Weather integration</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Line movement alerts</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Parlay EV calculator</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ WebSocket live data</li>
</ul>
<a href="#" class="btn btn-primary" style="width:100%;justify-content:center">Get Sports Suite — $67</a>
</div>
<div class="guarantee">
<div style="font-size:2rem">🛡️</div>
<h3 style="margin-bottom:.5rem">30-Day Money-Back Guarantee</h3>
<p style="color:var(--text-dim)">Win more or get your money back. No questions asked.</p>
</div>
</section>
<footer>
<p>© 2025 MiroFish.ai — Sports Suite Add-on</p>
</footer>
</body>
<script>
function updateCountdown(){const now=new Date();const end=new Date("2025-12-31");const diff=end-now;const d=Math.floor(diff/86400000);const h=Math.floor(diff%86400000/3600000);const m=Math.floor(diff%3600000/60000);const s=Math.floor(diff%60000/1000);document.getElementById("countdown").textContent=d.toString().padStart(2,"0")+" : "+h.toString().padStart(2,"0")+" : "+m.toString().padStart(2,"0")+" : "+s.toString().padStart(2,"0")}setInterval(updateCountdown,1000);updateCountdown();
</script>
</html>'''

write("oto-sports.html", sports)
print("Sports OTO page complete!")

# OTO 2: Elections & Politics
elections = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Elections & Politics Pack — MiroFish</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--primary:#ef4444;--secondary:#3b82f6;--accent:#fbbf24;--dark:#1a0a0a;--darker:#0a0505;--card:#1f1215;--text:#e2e8f0;--text-dim:#94a3b8}
body{font-family:Inter,sans-serif;background:var(--darker);color:var(--text);line-height:1.6}
.mono{font-family:JetBrains Mono,monospace}
.gradient-bg{position:fixed;top:0;left:0;right:0;bottom:0;background:radial-gradient(ellipse 80% 50% at 20% 40%,rgba(59,130,246,.08) 0%,transparent 50%),radial-gradient(ellipse 60% 40% at 80% 60%,rgba(239,68,68,.08) 0%,transparent 50%);pointer-events:none;z-index:-1}
nav{position:fixed;top:0;width:100%;padding:1rem 4%;display:flex;justify-content:space-between;align-items:center;background:rgba(10,5,5,.95);backdrop-filter:blur(20px);z-index:1000;border-bottom:1px solid rgba(59,130,246,.2)}
.logo{font-size:1.5rem;font-weight:800;color:var(--secondary);display:flex;align-items:center;gap:.5rem}
.nav-cta{background:var(--secondary);color:#fff;padding:.75rem 1.5rem;border-radius:8px;font-weight:600;text-decoration:none;font-size:.9rem}
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8rem 4% 4rem;text-align:center}
.countdown{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:#ef4444;padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600;margin-bottom:2rem}
h1{font-size:clamp(2.5rem,6vw,4rem);font-weight:900;line-height:1.1;margin-bottom:1.5rem;color:#fff}
h1 span{color:var(--secondary)}
.hero-subtitle{font-size:1.25rem;color:var(--text-dim);max-width:600px;margin:0 auto 2rem}
.cta-group{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap}
.btn{padding:1rem 2rem;font-size:1rem;font-weight:600;border-radius:12px;cursor:pointer;transition:all .3s;text-decoration:none}
.btn-primary{background:var(--secondary);color:#fff;border:none}
.btn-secondary{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.2)}
.section{padding:6rem 4%;max-width:1200px;margin:0 auto}
.section-header{text-align:center;margin-bottom:4rem}
.section-title{font-size:2.5rem;font-weight:800;margin-bottom:1rem;color:#fff}
.section-title span{color:var(--secondary)}
.section-subtitle{color:var(--text-dim);max-width:600px;margin:0 auto;font-size:1.1rem}
.electoral-map{background:var(--card);border-radius:20px;padding:2rem;border:1px solid rgba(59,130,246,.2);max-width:700px;margin:0 auto}
.map-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin:1.5rem 0}
.map-cell{background:rgba(0,0,0,.3);padding:1rem;border-radius:8px;text-align:center}
.map-cell.blue{background:rgba(59,130,246,.2);border:1px solid rgba(59,130,246,.4)}
.map-cell.red{background:rgba(239,68,68,.2);border:1px solid rgba(239,68,68,.4)}
.map-cell.yellow{background:rgba(251,191,36,.2);border:1px solid rgba(251,191,36,.4)}
.map-cell .num{font-size:1.5rem;font-weight:700}
.map-cell .label{font-size:.75rem;color:var(--text-dim)}
.features-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:1.5rem}
.feature-card{background:var(--card);border-radius:16px;padding:1.5rem;border:1px solid rgba(59,130,246,.2)}
.feature-title{font-size:1.1rem;font-weight:700;margin-bottom:.5rem;color:#fff}
.feature-desc{color:var(--text-dim);font-size:.9rem}
.pricing-card{background:var(--card);border-radius:24px;padding:3rem;border:1px solid rgba(59,130,246,.2);text-align:center;max-width:400px;margin:0 auto}
.pricing-amount{font-size:4rem;font-weight:800;color:var(--secondary);margin:1.5rem 0}
.pricing-amount span{font-size:1rem;color:var(--text-dim)}
footer{padding:3rem 4%;text-align:center;color:var(--text-dim);border-top:1px solid rgba(59,130,246,.1)}
</style>
</head>
<body>
<div class="gradient-bg"></div>
<nav>
<div class="logo">🐟 MiroFish</div>
<a href="#" class="nav-cta">Get Elections Pack — $47</a>
</nav>
<section class="hero">
<div class="countdown">🔥 LAUNCH PRICE: <span id="countdown">00 : 00 : 00 : 00</span></div>
<h1>Predict the <span>Unpredictable</span></h1>
<p class="hero-subtitle">The AI that called 2024 three weeks early. Now it's predicting 2028. Get the edge before the polls do.</p>
<div class="cta-group">
<a href="#" class="btn btn-primary">Get Elections Pack — $47</a>
<a href="#demo" class="btn btn-secondary">See Demo</a>
</div>
</section>
<section class="section" id="demo">
<div class="section-header">
<h2 class="section-title">2028 Electoral <span>Projection</span></h2>
</div>
<div class="electoral-map">
<div style="text-align:center;margin-bottom:1rem">
<span style="display:inline-block;width:12px;height:12px;background:var(--secondary);border-radius:2px;margin-right:.25rem"></span> Safe Dem: 187
<span style="display:inline-block;width:12px;height:12px;background:#ef4444;border-radius:2px;margin:0 .25rem"></span> Safe GOP: 169
<span style="display:inline-block;width:12px;height:12px;background:var(--accent);border-radius:2px;margin-left:.25rem"></span> Toss-up: 89
</div>
<div class="map-grid">
<div class="map-cell blue"><div class="num">187</div><div class="label">Safe Dem</div></div>
<div class="map-cell yellow"><div class="num">89</div><div class="label">Toss-up</div></div>
<div class="map-cell red"><div class="num">169</div><div class="label">Safe GOP</div></div>
</div>
<div style="margin-top:1.5rem;padding-top:1.5rem;border-top:1px solid rgba(255,255,255,.1)">
<h4 style="margin-bottom:1rem;color:var(--secondary)">🎯 BATTLEGROUND STATES</h4>
<div style="display:grid;gap:.75rem">
<div style="display:flex;justify-content:space-between"><span>🔵 Pennsylvania (19 EV)</span><span>Dem 52%</span></div>
<div style="display:flex;justify-content:space-between"><span>🟡 Michigan (15 EV)</span><span>Dem 49%</span></div>
<div style="display:flex;justify-content:space-between"><span>🔴 Georgia (16 EV)</span><span>GOP 51%</span></div>
<div style="display:flex;justify-content:space-between"><span>🟡 Arizona (11 EV)</span><span>Toss 50/50</span></div>
<div style="display:flex;justify-content:space-between"><span>🔵 Wisconsin (10 EV)</span><span>Dem 54%</span></div>
</div>
</div>
<div style="margin-top:1.5rem;padding:1rem;background:rgba(251,191,36,.1);border-radius:8px;text-align:center">
⚠️ <strong>TOO CLOSE TO CALL:</strong> Current projection: 264 Dem — 236 GOP<br>
<span style="font-size:.85rem;color:var(--text-dim)">270 needed to win. MiroFish advantage: 3 weeks earlier than mainstream models.</span>
</div>
</div>
</section>
<section class="section" style="background:linear-gradient(180deg,var(--darker) 0%,rgba(59,130,246,.05) 100%)">
<div class="section-header">
<h2 class="section-title">Everything You Need to <span>Predict Politics</span></h2>
</div>
<div class="features-grid">
<div class="feature-card">
<div class="feature-title">🗳️ Presidential Races</div>
<div class="feature-desc">Electoral map simulation, swing state analysis, convention bounce modeling, debate impact tracking.</div>
</div>
<div class="feature-card">
<div class="feature-title">🏛️ Senate Races</div>
<div class="feature-desc">35 seats tracked, polling aggregation from 12 sources, partisan lean adjustments, primary modeling.</div>
</div>
<div class="feature-card">
<div class="feature-title">🏠 House Predictions</div>
<div class="feature-desc">All 435 districts modeled, gerrymandering impact analysis, generic ballot tracking.</div>
</div>
<div class="feature-card">
<div class="feature-title">👔 Governor Races</div>
<div class="feature-desc">11 states tracked, coattail effects modeled, approval rating integration.</div>
</div>
<div class="feature-card">
<div class="feature-title">📅 Primary Timing</div>
<div class="feature-desc">Early state impact, momentum modeling, delegate allocation simulation.</div>
</div>
<div class="feature-card">
<div class="feature-title">📺 Debate Impact</div>
<div class="feature-desc">Real-time sentiment shift detection, post-debate polling correlation, gaffe impact modeling.</div>
</div>
</div>
</section>
<section class="section">
<div class="pricing-card">
<div style="font-size:.85rem;color:var(--secondary);font-weight:600;letter-spacing:.1em">OTO #2 — ELECTIONS & POLITICS PACK</div>
<div class="pricing-amount">$47<span>/one-time</span></div>
<p style="color:var(--text-dim);margin-bottom:1.5rem">One-time payment. Predict every race.</p>
<ul style="list-style:none;text-align:left;margin:1.5rem 0">
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Presidential, Senate, House, Governor</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ 12-poll aggregation</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Electoral map simulator</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Sentiment analysis</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Debate impact tracking</li>
</ul>
<a href="#" class="btn btn-primary" style="width:100%">Get Elections Pack — $47</a>
</div>
</section>
<footer>
<p>© 2025 MiroFish.ai — Elections & Politics Pack</p>
</footer>
</body>
<script>
function updateCountdown(){const now=new Date();const end=new Date("2025-12-31");const diff=end-now;const d=Math.floor(diff/86400000);const h=Math.floor(diff%86400000/3600000);const m=Math.floor(diff%3600000/60000);const s=Math.floor(diff%60000/1000);document.getElementById("countdown").textContent=d.toString().padStart(2,"0")+" : "+h.toString().padStart(2,"0")+" : "+m.toString().padStart(2,"0")+" : "+s.toString().padStart(2,"0")}setInterval(updateCountdown,1000);updateCountdown();
</script>
</html>'''

write("oto-elections.html", elections)
print("Elections OTO page complete!")

# OTO 3: Weather & Climate
weather = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Weather & Climate Pack — MiroFish</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--primary:#0ea5e9;--secondary:#0369a1;--accent:#fbbf24;--dark:#0a1520;--darker:#050a10;--card:#0f1f2a;--text:#e2e8f0;--text-dim:#94a3b8}
body{font-family:Inter,sans-serif;background:var(--darker);color:var(--text);line-height:1.6}
.gradient-bg{position:fixed;top:0;left:0;right:0;bottom:0;background:radial-gradient(ellipse 80% 50% at 20% 40%,rgba(14,165,233,.1) 0%,transparent 50%),radial-gradient(ellipse 60% 40% at 80% 60%,rgba(3,105,161,.08) 0%,transparent 50%);pointer-events:none;z-index:-1}
nav{position:fixed;top:0;width:100%;padding:1rem 4%;display:flex;justify-content:space-between;align-items:center;background:rgba(5,10,16,.95);backdrop-filter:blur(20px);z-index:1000;border-bottom:1px solid rgba(14,165,233,.2)}
.logo{font-size:1.5rem;font-weight:800;color:var(--primary);display:flex;align-items:center;gap:.5rem}
.nav-cta{background:var(--primary);color:#fff;padding:.75rem 1.5rem;border-radius:8px;font-weight:600;text-decoration:none;font-size:.9rem}
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8rem 4% 4rem;text-align:center}
.countdown{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:#ef4444;padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600;margin-bottom:2rem}
h1{font-size:clamp(2.5rem,6vw,4rem);font-weight:900;line-height:1.1;margin-bottom:1.5rem;color:#fff}
h1 span{color:var(--primary)}
.hero-subtitle{font-size:1.25rem;color:var(--text-dim);max-width:600px;margin:0 auto 2rem}
.cta-group{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap}
.btn{padding:1rem 2rem;font-size:1rem;font-weight:600;border-radius:12px;cursor:pointer;transition:all .3s;text-decoration:none}
.btn-primary{background:var(--primary);color:#fff;border:none}
.btn-secondary{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.2)}
.section{padding:6rem 4%;max-width:1200px;margin:0 auto}
.section-header{text-align:center;margin-bottom:4rem}
.section-title{font-size:2.5rem;font-weight:800;margin-bottom:1rem;color:#fff}
.section-title span{color:var(--primary)}
.section-subtitle{color:var(--text-dim);max-width:600px;margin:0 auto;font-size:1.1rem}
.forecast-table{background:var(--card);border-radius:16px;overflow:hidden;border:1px solid rgba(14,165,233,.2);max-width:600px;margin:0 auto}
.forecast-row{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;padding:1rem;border-bottom:1px solid rgba(255,255,255,.05)}
.forecast-row:last-child{border-bottom:none}
.forecast-header{background:rgba(14,165,233,.1);font-weight:600;font-size:.85rem;color:var(--primary)}
.forecast-cell{text-align:center;font-size:.9rem}
.forecast-cell.highlight{color:var(--accent);font-weight:600}
.features-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:1.5rem}
.feature-card{background:var(--card);border-radius:16px;padding:1.5rem;border:1px solid rgba(14,165,233,.2)}
.feature-title{font-size:1.1rem;font-weight:700;margin-bottom:.5rem;color:#fff}
.feature-desc{color:var(--text-dim);font-size:.9rem}
.pricing-card{background:var(--card);border-radius:24px;padding:3rem;border:1px solid rgba(14,165,233,.2);text-align:center;max-width:400px;margin:0 auto}
.pricing-amount{font-size:4rem;font-weight:800;color:var(--primary);margin:1.5rem 0}
.pricing-amount span{font-size:1rem;color:var(--text-dim)}
.opportunity{background:linear-gradient(135deg,rgba(251,191,36,.1),rgba(14,165,233,.1));border:1px solid rgba(251,191,36,.3);border-radius:16px;padding:1.5rem;max-width:600px;margin:2rem auto;text-align:center}
.opportunity h4{color:var(--accent);margin-bottom:.5rem}
.opportunity .big{font-size:2rem;font-weight:800;color:var(--primary)}
footer{padding:3rem 4%;text-align:center;color:var(--text-dim);border-top:1px solid rgba(14,165,233,.1)}
</style>
</head>
<body>
<div class="gradient-bg"></div>
<nav>
<div class="logo">🐟 MiroFish</div>
<a href="#" class="nav-cta">Get Weather Pack — $37</a>
</nav>
<section class="hero">
<div class="countdown">🔥 LAUNCH PRICE: <span id="countdown">00 : 00 : 00 : 00</span></div>
<h1>Bet on the <span>Sky</span></h1>
<p class="hero-subtitle">The AI that outperforms meteorologists. 5 models working in parallel to find edge in weather prediction markets.</p>
<div class="cta-group">
<a href="#" class="btn btn-primary">Get Weather Pack — $37</a>
<a href="#demo" class="btn btn-secondary">See Forecast</a>
</div>
</section>
<section class="section" id="demo">
<div class="section-header">
<h2 class="section-title">10-Day <span>Forecast</span></h2>
</div>
<div class="forecast-table">
<div class="forecast-row forecast-header">
<div class="forecast-cell">Date</div>
<div class="forecast-cell">High</div>
<div class="forecast-cell">Precip</div>
<div class="forecast-cell">Market Prob</div>
</div>
<div class="forecast-row">
<div class="forecast-cell">Dec 15</div>
<div class="forecast-cell">38°F</div>
<div class="forecast-cell">0%</div>
<div class="forecast-cell">—</div>
</div>
<div class="forecast-row">
<div class="forecast-cell">Dec 16</div>
<div class="forecast-cell">42°F</div>
<div class="forecast-cell">20%</div>
<div class="forecast-cell">Rain: 18%</div>
</div>
<div class="forecast-row">
<div class="forecast-cell">Dec 17</div>
<div class="forecast-cell">35°F</div>
<div class="forecast-cell">60%</div>
<div class="forecast-cell highlight">❄️ Snow: 54%</div>
</div>
<div class="forecast-row">
<div class="forecast-cell">Dec 18</div>
<div class="forecast-cell">28°F</div>
<div class="forecast-cell">40%</div>
<div class="forecast-cell">❄️ Snow: 41%</div>
</div>
<div class="forecast-row">
<div class="forecast-cell">Dec 19</div>
<div class="forecast-cell">31°F</div>
<div class="forecast-cell">10%</div>
<div class="forecast-cell">—</div>
</div>
<div class="forecast-row">
<div class="forecast-cell highlight">Dec 20</div>
<div class="forecast-cell">26°F</div>
<div class="forecast-cell">80%</div>
<div class="forecast-cell highlight">❄️ 4"+ : 41%</div>
</div>
<div class="forecast-row">
<div class="forecast-cell">Dec 21</div>
<div class="forecast-cell">29°F</div>
<div class="forecast-cell">30%</div>
<div class="forecast-cell">—</div>
</div>
<div class="forecast-row">
<div class="forecast-cell">Dec 25</div>
<div class="forecast-cell">48°F</div>
<div class="forecast-cell">10%</div>
<div class="forecast-cell">60°F+: 23%</div>
</div>
</div>
<div class="opportunity">
<h4>🎯 DETECTED OPPORTUNITY</h4>
<p>NYC Snow 4"+ on Dec 20</p>
<p style="color:var(--text-dim);font-size:.9rem">Market says 34% | MiroFish says 41%</p>
<div class="big">+13.8% EV</div>
<p style="color:var(--text-dim);font-size:.85rem;margin-top:.5rem">5 meteorological models used: GFS, ECMWF, NAM, Ensemble mean, Historical analogs</p>
</div>
</section>
<section class="section" style="background:linear-gradient(180deg,var(--darker) 0%,rgba(14,165,233,.05) 100%)">
<div class="section-header">
<h2 class="section-title">Everything You Need for <span>Weather Markets</span></h2>
</div>
<div class="features-grid">
<div class="feature-card">
<div class="feature-title">🌡️ Temperature Markets</div>
<div class="feature-desc">Daily highs/lows, seasonal records, city-specific predictions for 50 US cities.</div>
</div>
<div class="feature-card">
<div class="feature-title">🌧️ Precipitation</div>
<div class="feature-desc">Rain, snow, and hail predictions. Hour-by-hour accuracy within 48 hours.</div>
</div>
<div class="feature-card">
<div class="feature-title">🌀 Storm Tracking</div>
<div class="feature-desc">Hurricane landfall predictions, tornado season modeling, tropical storm paths.</div>
</div>
<div class="feature-card">
<div class="feature-title">❄️ Seasonal Forecasts</div>
<div class="feature-desc">Winter severity predictions, first/last snow dates, summer heat waves.</div>
</div>
<div class="feature-card">
<div class="feature-title">🌎 Climate Longshots</div>
<div class="feature-desc">Annual records, extreme weather events, climate anomaly predictions.</div>
</div>
<div class="feature-card">
<div class="feature-title">🏙️ City-Specific Models</div>
<div class="feature-desc">Custom training for major metros. Local microclimate adjustments.</div>
</div>
</div>
</section>
<section class="section">
<div class="pricing-card">
<div style="font-size:.85rem;color:var(--primary);font-weight:600;letter-spacing:.1em">OTO #3 — WEATHER & CLIMATE PACK</div>
<div class="pricing-amount">$37<span>/one-time</span></div>
<p style="color:var(--text-dim);margin-bottom:1.5rem">One-time payment. Predict the unpredictable.</p>
<ul style="list-style:none;text-align:left;margin:1.5rem 0">
<li style="padding:.5rem 0;color:var(--text-dim)">✓ 5 meteorological models</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ 50 US cities tracked</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ 10-day forecasts</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Storm tracking alerts</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Precipitation markets</li>
</ul>
<a href="#" class="btn btn-primary" style="width:100%">Get Weather Pack — $37</a>
</div>
</section>
<footer>
<p>© 2025 MiroFish.ai — Weather & Climate Pack</p>
</footer>
</body>
<script>
function updateCountdown(){const now=new Date();const end=new Date("2025-12-31");const diff=end-now;const d=Math.floor(diff/86400000);const h=Math.floor(diff%86400000/3600000);const m=Math.floor(diff%3600000/60000);const s=Math.floor(diff%60000/1000);document.getElementById("countdown").textContent=d.toString().padStart(2,"0")+" : "+h.toString().padStart(2,"0")+" : "+m.toString().padStart(2,"0")+" : "+s.toString().padStart(2,"0")}setInterval(updateCountdown,1000);updateCountdown();
</script>
</html>'''

write("oto-weather.html", weather)
print("Weather OTO page complete!")

# OTO 4: Entertainment
entertainment = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Entertainment Pack — MiroFish</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--primary:#8b5cf6;--secondary:#a855f7;--accent:#fbbf24;--dark:#1a1520;--darker:#0a0510;--card:#1f1525;--text:#e2e8f0;--text-dim:#94a3b8}
body{font-family:Inter,sans-serif;background:var(--darker);color:var(--text);line-height:1.6}
.gradient-bg{position:fixed;top:0;left:0;right:0;bottom:0;background:radial-gradient(ellipse 80% 50% at 20% 40%,rgba(139,92,246,.12) 0%,transparent 50%),radial-gradient(ellipse 60% 40% at 80% 60%,rgba(251,191,36,.05) 0%,transparent 50%);pointer-events:none;z-index:-1}
nav{position:fixed;top:0;width:100%;padding:1rem 4%;display:flex;justify-content:space-between;align-items:center;background:rgba(10,5,16,.95);backdrop-filter:blur(20px);z-index:1000;border-bottom:1px solid rgba(139,92,246,.2)}
.logo{font-size:1.5rem;font-weight:800;color:var(--primary);display:flex;align-items:center;gap:.5rem}
.nav-cta{background:var(--primary);color:#fff;padding:.75rem 1.5rem;border-radius:8px;font-weight:600;text-decoration:none;font-size:.9rem}
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8rem 4% 4rem;text-align:center}
.countdown{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:#ef4444;padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600;margin-bottom:2rem}
h1{font-size:clamp(2.5rem,6vw,4rem);font-weight:900;line-height:1.1;margin-bottom:1.5rem;color:#fff}
h1 span{color:var(--primary)}
.hero-subtitle{font-size:1.25rem;color:var(--text-dim);max-width:600px;margin:0 auto 2rem}
.cta-group{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap}
.btn{padding:1rem 2rem;font-size:1rem;font-weight:600;border-radius:12px;cursor:pointer;transition:all .3s;text-decoration:none}
.btn-primary{background:var(--primary);color:#fff;border:none}
.btn-secondary{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.2)}
.section{padding:6rem 4%;max-width:1200px;margin:0 auto}
.section-header{text-align:center;margin-bottom:4rem}
.section-title{font-size:2.5rem;font-weight:800;margin-bottom:1rem;color:#fff}
.section-title span{color:var(--primary)}
.section-subtitle{color:var(--text-dim);max-width:600px;margin:0 auto;font-size:1.1rem}
.award-board{background:var(--card);border-radius:20px;padding:2rem;border:1px solid rgba(139,92,246,.2);max-width:500px;margin:0 auto}
.award-row{display:flex;align-items:center;gap:1rem;padding:.75rem 0;border-bottom:1px solid rgba(255,255,255,.05)}
.award-row:last-child{border-bottom:none}
.award-rank{font-size:1.5rem;font-weight:700;width:40px;text-align:center}
.award-name{flex:1;font-weight:600}
.award-pct{font-size:1.25rem;font-weight:700;color:var(--primary);width:80px;text-align:right}
.features-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:1.5rem}
.feature-card{background:var(--card);border-radius:16px;padding:1.5rem;border:1px solid rgba(139,92,246,.2)}
.feature-title{font-size:1.1rem;font-weight:700;margin-bottom:.5rem;color:#fff}
.feature-desc{color:var(--text-dim);font-size:.9rem}
.pricing-card{background:var(--card);border-radius:24px;padding:3rem;border:1px solid rgba(139,92,246,.2);text-align:center;max-width:400px;margin:0 auto}
.pricing-amount{font-size:4rem;font-weight:800;color:var(--primary);margin:1.5rem 0}
.pricing-amount span{font-size:1rem;color:var(--text-dim)}
footer{padding:3rem 4%;text-align:center;color:var(--text-dim);border-top:1px solid rgba(139,92,246,.1)}
</style>
</head>
<body>
<div class="gradient-bg"></div>
<nav>
<div class="logo">🐟 MiroFish</div>
<a href="#" class="nav-cta">Get Entertainment Pack — $37</a>
</nav>
<section class="hero">
<div class="countdown">🔥 LAUNCH PRICE: <span id="countdown">00 : 00 : 00 : 00</span></div>
<h1>Predict <span>Pop Culture</span></h1>
<p class="hero-subtitle">From Oscars to reality TV — the AI that reads the room before the awards show.</p>
<div class="cta-group">
<a href="#" class="btn btn-primary">Get Entertainment Pack — $37</a>
<a href="#demo" class="btn btn-secondary">See Predictions</a>
</div>
</section>
<section class="section" id="demo">
<div class="section-header">
<h2 class="section-title">Oscars 2025 — <span>Best Picture</span></h2>
</div>
<div class="award-board">
<div style="display:flex;padding-bottom:1rem;border-bottom:1px solid rgba(255,255,255,.1);margin-bottom:1rem">
<div style="flex:1;color:var(--accent);font-weight:700">🏆 Best Picture Predictions</div>
<div style="color:var(--text-dim);font-size:.85rem">2,400 AI Agents</div>
</div>
<div class="award-row"><div class="award-rank" style="color:var(--accent)">🥇</div><div class="award-name">Anora</div><div class="award-pct">34%</div></div>
<div class="award-row"><div class="award-rank">🥈</div><div class="award-name">Conclave</div><div class="award-pct">28%</div></div>
<div class="award-row"><div class="award-rank">🥉</div><div class="award-name">Emilia Pérez</div><div class="award-pct">19%</div></div>
<div class="award-row"><div class="award-rank">4</div><div class="award-name">The Brutalist</div><div class="award-pct">12%</div></div>
<div class="award-row"><div class="award-rank">5</div><div class="award-name">A Complete Unknown</div><div class="award-pct">7%</div></div>
<div style="margin-top:1.5rem;padding-top:1.5rem;border-top:1px solid rgba(255,255,255,.1);font-size:.9rem;color:var(--text-dim)">
📊 Data: Critics RT 94%, Metacritic 86 | PGA Winner ✅ | Social: 47K posts analyzed
</div>
</div>
</section>
<section class="section" style="background:linear-gradient(180deg,var(--darker) 0%,rgba(139,92,246,.05) 100%)">
<div class="section-header">
<h2 class="section-title">Everything You Need for <span>Entertainment Markets</span></h2>
</div>
<div class="features-grid">
<div class="feature-card"><div class="feature-title">🏆 Academy Awards</div><div class="feature-desc">All 24 categories tracked. Critics, guilds, and social buzz in one dashboard.</div></div>
<div class="feature-card"><div class="feature-title">🎤 Grammy Predictions</div><div class="feature-desc">Genre breakdowns, nomination patterns, critical reception analysis.</div></div>
<div class="feature-card"><div class="feature-title">📺 TV Ratings</div><div class="feature-desc">Premiere forecasts, cancel/renew predictions, streaming viewership.</div></div>
<div class="feature-card"><div class="feature-title">🎬 Box Office</div><div class="feature-desc">Opening weekend predictions, sequel performance modeling.</div></div>
<div class="feature-card"><div class="feature-title">📱 Reality TV</div><div class="feature-desc">Survivor, Bachelor, competition shows. Voting bloc analysis.</div></div>
<div class="feature-card"><div class="feature-title">💬 Social Sentiment</div><div class="feature-desc">Real-time buzz tracking across Twitter, Reddit, and Instagram.</div></div>
</div>
</section>
<section class="section">
<div class="pricing-card">
<div style="font-size:.85rem;color:var(--primary);font-weight:600;letter-spacing:.1em">OTO #4 — ENTERTAINMENT PACK</div>
<div class="pricing-amount">$37<span>/one-time</span></div>
<p style="color:var(--text-dim);margin-bottom:1.5rem">Predict the winners. Have fun. Make money.</p>
<ul style="list-style:none;text-align:left;margin:1.5rem 0">
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Oscars, Grammys, Emmys</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ TV ratings predictions</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Box office forecasts</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Social sentiment analysis</li>
</ul>
<a href="#" class="btn btn-primary" style="width:100%">Get Entertainment Pack — $37</a>
</div>
</section>
<footer><p>© 2025 MiroFish.ai — Entertainment Pack</p></footer>
</body>
<script>
function updateCountdown(){const now=new Date();const end=new Date("2025-12-31");const diff=end-now;const d=Math.floor(diff/86400000);const h=Math.floor(diff%86400000/3600000);const m=Math.floor(diff%3600000/60000);const s=Math.floor(diff%60000/1000);document.getElementById("countdown").textContent=d.toString().padStart(2,"0")+" : "+h.toString().padStart(2,"0")+" : "+m.toString().padStart(2,"0")+" : "+s.toString().padStart(2,"0")}setInterval(updateCountdown,1000);updateCountdown();
</script>
</html>'''

write("oto-entertainment.html", entertainment)
print("Entertainment OTO page complete!")

# OTO 5: Financial Markets
finance = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Financial Markets Pack — MiroFish</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--primary:#eab308;--secondary:#15803d;--accent:#fbbf24;--dark:#1a1a0a;--darker:#0a0a05;--card:#1f1f0f;--text:#e2e8f0;--text-dim:#94a3b8}
body{font-family:Inter,sans-serif;background:var(--darker);color:var(--text);line-height:1.6}
.gradient-bg{position:fixed;top:0;left:0;right:0;bottom:0;background:radial-gradient(ellipse 80% 50% at 20% 40%,rgba(234,179,8,.08) 0%,transparent 50%),radial-gradient(ellipse 60% 40% at 80% 60%,rgba(21,128,61,.06) 0%,transparent 50%);pointer-events:none;z-index:-1}
nav{position:fixed;top:0;width:100%;padding:1rem 4%;display:flex;justify-content:space-between;align-items:center;background:rgba(10,10,5,.95);backdrop-filter:blur(20px);z-index:1000;border-bottom:1px solid rgba(234,179,8,.2)}
.logo{font-size:1.5rem;font-weight:800;color:var(--primary);display:flex;align-items:center;gap:.5rem}
.nav-cta{background:var(--primary);color:#000;padding:.75rem 1.5rem;border-radius:8px;font-weight:600;text-decoration:none;font-size:.9rem}
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8rem 4% 4rem;text-align:center}
.countdown{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:#ef4444;padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600;margin-bottom:2rem}
h1{font-size:clamp(2.5rem,6vw,4rem);font-weight:900;line-height:1.1;margin-bottom:1.5rem;color:#fff}
h1 span{color:var(--primary)}
.hero-subtitle{font-size:1.25rem;color:var(--text-dim);max-width:600px;margin:0 auto 2rem}
.cta-group{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap}
.btn{padding:1rem 2rem;font-size:1rem;font-weight:600;border-radius:12px;cursor:pointer;transition:all .3s;text-decoration:none}
.btn-primary{background:var(--primary);color:#000;border:none}
.btn-secondary{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.2)}
.section{padding:6rem 4%;max-width:1200px;margin:0 auto}
.section-header{text-align:center;margin-bottom:4rem}
.section-title{font-size:2.5rem;font-weight:800;margin-bottom:1rem;color:#fff}
.section-title span{color:var(--primary)}
.section-subtitle{color:var(--text-dim);max-width:600px;margin:0 auto;font-size:1.1rem}
.macro-box{background:var(--card);border-radius:20px;padding:2rem;border:1px solid rgba(234,179,8,.2);max-width:600px;margin:0 auto}
.macro-row{display:grid;grid-template-columns:1fr 1fr;gap:1rem;padding:1rem 0;border-bottom:1px solid rgba(255,255,255,.05)}
.macro-row:last-child{border-bottom:none}
.macro-label{color:var(--text-dim)}
.macro-value{font-weight:600;text-align:right}
.macro-value.up{color:#22c55e}
.macro-value.down{color:#ef4444}
.prob-display{background:rgba(0,0,0,.3);border-radius:12px;padding:1.5rem;margin:1.5rem 0}
.prob-bar{height:24px;background:rgba(255,255,255,.1);border-radius:8px;overflow:hidden;margin:.5rem 0}
.prob-fill{height:100%;background:linear-gradient(90deg,var(--secondary),var(--primary));border-radius:8px;transition:width 1s}
.features-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:1.5rem}
.feature-card{background:var(--card);border-radius:16px;padding:1.5rem;border:1px solid rgba(234,179,8,.2)}
.feature-title{font-size:1.1rem;font-weight:700;margin-bottom:.5rem;color:#fff}
.feature-desc{color:var(--text-dim);font-size:.9rem}
.pricing-card{background:var(--card);border-radius:24px;padding:3rem;border:1px solid rgba(234,179,8,.2);text-align:center;max-width:400px;margin:0 auto}
.pricing-amount{font-size:4rem;font-weight:800;color:var(--primary);margin:1.5rem 0}
.pricing-amount span{font-size:1rem;color:var(--text-dim)}
footer{padding:3rem 4%;text-align:center;color:var(--text-dim);border-top:1px solid rgba(234,179,8,.1)}
</style>
</head>
<body>
<div class="gradient-bg"></div>
<nav>
<div class="logo">🐟 MiroFish</div>
<a href="#" class="nav-cta">Get Finance Pack — $67</a>
</nav>
<section class="hero">
<div class="countdown">🔥 LAUNCH PRICE: <span id="countdown">00 : 00 : 00 : 00</span></div>
<h1>Trade the <span>Macro</span></h1>
<p class="hero-subtitle">Fed rate decisions, S&P targets, Bitcoin halving cycles — the AI that reads economic indicators.</p>
<div class="cta-group">
<a href="#" class="btn btn-primary">Get Finance Pack — $67</a>
<a href="#demo" class="btn btn-secondary">See Analysis</a>
</div>
</section>
<section class="section" id="demo">
<div class="section-header">
<h2 class="section-title">FOMC Meeting — <span>Rate Decision</span></h2>
</div>
<div class="macro-box">
<div style="text-align:center;margin-bottom:1.5rem">
<span style="font-size:.85rem;color:var(--primary);font-weight:600">MARCH 2025 FOMC MEETING</span>
</div>
<div class="macro-row"><span class="macro-label">CPI (Last)</span><span class="macro-value down">2.8% (-0.1%)</span></div>
<div class="macro-row"><span class="macro-label">Jobs Report</span><span class="macro-value up">+145K (below est)</span></div>
<div class="macro-row"><span class="macro-label">GDP Q4</span><span class="macro-value down">1.9% (slower)</span></div>
<div class="macro-row"><span class="macro-label">Futures Pricing</span><span class="macro-value">67% cut odds</span></div>
<div class="prob-display">
<div style="margin-bottom:.5rem;font-weight:600">MiroFish Multi-Model Consensus:</div>
<div style="margin-bottom:.5rem"><span style="color:#22c55e">Cut 25 bps:</span> 64%</div>
<div class="prob-bar"><div class="prob-fill" style="width:64%"></div></div>
<div style="margin:.5rem 0"><span style="color:var(--accent)">No change:</span> 31%</div>
<div class="prob-bar"><div class="prob-fill" style="width:31%"></div></div>
</div>
<div style="padding:1rem;background:rgba(234,179,8,.1);border-radius:8px;border:1px solid rgba(234,179,8,.3)">
💡 <strong>Market Inefficiency Detected:</strong><br>
<span style="font-size:.9rem;color:var(--text-dim)">Kalshi pricing 67% | MiroFish true: 64% | Slight overpricing = fade opportunity</span>
</div>
</div>
</section>
<section class="section" style="background:linear-gradient(180deg,var(--darker) 0%,rgba(234,179,8,.05) 100%)">
<div class="section-header">
<h2 class="section-title">Everything You Need for <span>Financial Markets</span></h2>
</div>
<div class="features-grid">
<div class="feature-card"><div class="feature-title">🏦 Fed Policy</div><div class="feature-desc">FOMC meeting predictions, rate decision forecasting, Fed speak analysis.</div></div>
<div class="feature-card"><div class="feature-title">📈 S&P 500</div><div class="feature-desc">Month-end targets, volatility forecasts, sector rotation signals.</div></div>
<div class="feature-card"><div class="feature-title">₿ Bitcoin/Ethereum</div><div class="feature-desc">Halving cycle models, on-chain analysis, whale wallet tracking.</div></div>
<div class="feature-card"><div class="feature-title">📊 Inflation (CPI)</div><div class="feature-desc">Monthly print predictions, core vs headline analysis.</div></div>
<div class="feature-card"><div class="feature-title">📉 GDP Growth</div><div class="feature-desc">Quarterly forecasts, recession odds, leading indicators.</div></div>
<div class="feature-card"><div class="feature-title">💰 Earnings</div><div class="feature-desc">Beat/miss predictions, guidance surprises, options pricing.</div></div>
</div>
</section>
<section class="section">
<div class="pricing-card">
<div style="font-size:.85rem;color:var(--primary);font-weight:600;letter-spacing:.1em">OTO #5 — FINANCIAL MARKETS PACK</div>
<div class="pricing-amount">$67<span>/one-time</span></div>
<p style="color:var(--text-dim);margin-bottom:1.5rem">Trade with an edge. One-time payment.</p>
<ul style="list-style:none;text-align:left;margin:1.5rem 0">
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Fed policy forecasting</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Crypto trend analysis</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ S&P 500 predictions</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Earnings forecasts</li>
</ul>
<a href="#" class="btn btn-primary" style="width:100%">Get Finance Pack — $67</a>
</div>
</section>
<footer><p>© 2025 MiroFish.ai — Financial Markets Pack</p></footer>
</body>
<script>
function updateCountdown(){const now=new Date();const end=new Date("2025-12-31");const diff=end-now;const d=Math.floor(diff/86400000);const h=Math.floor(diff%86400000/3600000);const m=Math.floor(diff%3600000/60000);const s=Math.floor(diff%60000/1000);document.getElementById("countdown").textContent=d.toString().padStart(2,"0")+" : "+h.toString().padStart(2,"0")+" : "+m.toString().padStart(2,"0")+" : "+s.toString().padStart(2,"0")}setInterval(updateCountdown,1000);updateCountdown();
</script>
</html>'''

write("oto-finance.html", finance)
print("Finance OTO page complete!")

# OTO 6: Agency License
agency = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Agency License — MiroFish</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--primary:#fbbf24;--secondary:#000;--accent:#f59e0b;--dark:#1a1a00;--darker:#0a0a00;--card:#1f1f05;--text:#e2e8f0;--text-dim:#94a3b8}
body{font-family:Inter,sans-serif;background:var(--darker);color:var(--text);line-height:1.6}
.gradient-bg{position:fixed;top:0;left:0;right:0;bottom:0;background:radial-gradient(ellipse 80% 50% at 20% 40%,rgba(251,191,36,.08) 0%,transparent 50%),radial-gradient(ellipse 60% 40% at 80% 60%,rgba(0,0,0,.1) 0%,transparent 50%);pointer-events:none;z-index:-1}
nav{position:fixed;top:0;width:100%;padding:1rem 4%;display:flex;justify-content:space-between;align-items:center;background:rgba(0,0,0,.95);backdrop-filter:blur(20px);z-index:1000;border-bottom:1px solid rgba(251,191,36,.3)}
.logo{font-size:1.5rem;font-weight:800;color:var(--primary);display:flex;align-items:center;gap:.5rem}
.nav-cta{background:var(--primary);color:#000;padding:.75rem 1.5rem;border-radius:8px;font-weight:600;text-decoration:none;font-size:.9rem}
.hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8rem 4% 4rem;text-align:center}
.countdown{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:#ef4444;padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600;margin-bottom:2rem}
h1{font-size:clamp(2.5rem,6vw,4rem);font-weight:900;line-height:1.1;margin-bottom:1.5rem;color:#fff}
h1 span{color:var(--primary)}
.hero-subtitle{font-size:1.25rem;color:var(--text-dim);max-width:600px;margin:0 auto 2rem}
.cta-group{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap}
.btn{padding:1rem 2rem;font-size:1rem;font-weight:600;border-radius:12px;cursor:pointer;transition:all .3s;text-decoration:none}
.btn-primary{background:var(--primary);color:#000;border:none}
.btn-secondary{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.2)}
.section{padding:6rem 4%;max-width:1200px;margin:0 auto}
.section-header{text-align:center;margin-bottom:4rem}
.section-title{font-size:2.5rem;font-weight:800;margin-bottom:1rem;color:#fff}
.section-title span{color:var(--primary)}
.section-subtitle{color:var(--text-dim);max-width:600px;margin:0 auto;font-size:1.1rem}
.calculator{background:var(--card);border-radius:20px;padding:2rem;border:1px solid rgba(251,191,36,.3);max-width:600px;margin:0 auto}
.calc-row{display:flex;justify-content:space-between;padding:1rem 0;border-bottom:1px solid rgba(255,255,255,.05)}
.calc-row:last-child{border-bottom:none}
.calc-label{color:var(--text-dim)}
.calc-value{font-weight:700;color:var(--primary)}
.calc-total{font-size:1.5rem;font-weight:800;color:var(--primary);padding:1.5rem 0;border-top:2px solid var(--primary);margin-top:1rem}
.features-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:1.5rem}
.feature-card{background:var(--card);border-radius:16px;padding:1.5rem;border:1px solid rgba(251,191,36,.2)}
.feature-title{font-size:1.1rem;font-weight:700;margin-bottom:.5rem;color:var(--primary)}
.feature-desc{color:var(--text-dim);font-size:.9rem}
.pricing-card{background:linear-gradient(135deg,var(--card),#1a1a00);border-radius:24px;padding:3rem;border:2px solid var(--primary);text-align:center;max-width:450px;margin:0 auto}
.pricing-amount{font-size:4rem;font-weight:800;color:var(--primary);margin:1.5rem 0}
.pricing-amount span{font-size:1rem;color:var(--text-dim)}
.testimonial{background:var(--card);border-radius:16px;padding:1.5rem;border:1px solid rgba(251,191,36,.2);max-width:500px;margin:2rem auto;text-align:center}
.testimonial-text{font-size:1.1rem;font-style:italic;margin-bottom:1rem;color:var(--text-dim)}
footer{padding:3rem 4%;text-align:center;color:var(--text-dim);border-top:1px solid rgba(251,191,36,.1)}
</style>
</head>
<body>
<div class="gradient-bg"></div>
<nav>
<div class="logo">🐟 MiroFish</div>
<a href="#" class="nav-cta">Get Agency License — $197</a>
</nav>
<section class="hero">
<div class="countdown">🔥 LIMITED SPOTS: <span id="countdown">47 / 100 REMAINING</span></div>
<h1>Sell <span>Intelligence</span></h1>
<p class="hero-subtitle">White-label MiroFish reports. Charge $500 per analysis. Build a prediction consulting business in weeks.</p>
<div class="cta-group">
<a href="#" class="btn btn-primary">Get Agency License — $197</a>
<a href="#calculator" class="btn btn-secondary">See Revenue Calc</a>
</div>
</section>
<section class="section" id="calculator">
<div class="section-header">
<h2 class="section-title">Agency <span>Revenue Calculator</span></h2>
</div>
<div class="calculator">
<div class="calc-row"><span class="calc-label">Per-Report Price</span><span class="calc-value">$500</span></div>
<div class="calc-row"><span class="calc-label">Reports/Week</span><span class="calc-value">5</span></div>
<div class="calc-row"><span class="calc-label">Weeks/Year</span><span class="calc-value">48</span></div>
<div class="calc-total"><span>Annual Revenue:</span> $120,000</div>
<div style="margin-top:1rem;padding:1rem;background:rgba(0,0,0,.3);border-radius:8px">
<div style="margin-bottom:.5rem">Your Costs:</div>
<div class="calc-row"><span class="calc-label">MiroFish Agency License</span><span class="calc-value">$197</span></div>
<div class="calc-row"><span class="calc-label">Your Time per Report</span><span class="calc-value">15 min</span></div>
</div>
<div style="margin-top:1rem;text-align:center;font-size:1.25rem;font-weight:700;color:var(--primary)">Your Effective Hourly Rate: $2,000/hour</div>
</div>
</section>
<section class="section" style="background:linear-gradient(180deg,var(--darker) 0%,rgba(251,191,36,.05) 100%)">
<div class="section-header">
<h2 class="section-title">Who Needs <span>This</span></h2>
</div>
<div class="features-grid">
<div class="feature-card"><div class="feature-title">🍺 Sports Bars</div><div class="feature-desc">Game day predictions for patrons. Sell weekly packages during football season.</div></div>
<div class="feature-card"><div class="feature-title">📊 Investment Clubs</div><div class="feature-desc">Market timing analysis for members. Monthly subscription model.</div></div>
<div class="feature-card"><div class="feature-title">🗳️ Political Consultants</div><div class="feature-desc">Campaign strategy reports for candidates. Election cycles = recurring revenue.</div></div>
<div class="feature-card"><div class="feature-title">🌤️ Event Planners</div><div class="feature-desc">Weather contingency reports for outdoor events. High-ticket one-offs.</div></div>
<div class="feature-card"><div class="feature-title">📺 Media Outlets</div><div class="feature-desc">Prediction content for sports media, news sites, and blogs.</div></div>
<div class="feature-card"><div class="feature-title">💼 Local Businesses</div><div class="feature-desc">Any business that makes decisions based on forecasts.</div></div>
</div>
</section>
<section class="section">
<div class="section-header">
<h2 class="section-title">Agency <span>Features</span></h2>
</div>
<div class="features-grid">
<div class="feature-card"><div class="feature-title">👥 50 Client Accounts</div><div class="feature-desc">Each with their own login, dashboard, and prediction history.</div></div>
<div class="feature-card"><div class="feature-title">📄 White-Label Reports</div><div class="feature-desc">Your logo, your branding. Clients think it is your product.</div></div>
<div class="feature-card"><div class="feature-title">📊 Client Dashboard</div><div class="feature-desc">They log in, see their predictions, and pay you monthly.</div></div>
<div class="feature-card"><div class="feature-title">💰 Reseller Rights</div><div class="feature-desc">Sell MiroFish as your own product. Set your own prices.</div></div>
<div class="feature-card"><div class="feature-title">🎓 Agency Training</div><div class="feature-desc">How to find clients, price your services, and close deals.</div></div>
<div class="feature-card"><div class="feature-title">🔄 Lifetime Updates</div><div class="feature-desc">All future features included. Pay once, benefit forever.</div></div>
</div>
</section>
<section class="section">
<div class="testimonial">
<div class="testimonial-text">"Sold a $1,500 weather prediction package to a wedding planner. Took me 20 minutes with MiroFish. She paid $1,500."</div>
<div style="color:var(--primary);font-weight:600">— Agency Owner, Florida</div>
</div>
<div class="pricing-card">
<div style="font-size:.85rem;color:var(--primary);font-weight:600;letter-spacing:.1em">OTO #6 — AGENCY LICENSE</div>
<div class="pricing-amount">$197<span>/one-time</span></div>
<p style="color:var(--text-dim);margin-bottom:1.5rem">Pay once. Build a $120K/year business.</p>
<ul style="list-style:none;text-align:left;margin:1.5rem 0">
<li style="padding:.5rem 0;color:var(--text-dim)">✓ 50 client accounts</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ White-label reports</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Your own pricing</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Reseller rights</li>
<li style="padding:.5rem 0;color:var(--text-dim)">✓ Agency training included</li>
</ul>
<a href="#" class="btn btn-primary" style="width:100%">Get Agency License — $197</a>
</div>
</section>
<footer><p>© 2025 MiroFish.ai — Agency License</p></footer>
</body>
<script>
function updateCountdown(){const now=new Date();const end=new Date("2025-12-31");const diff=end-now;const d=Math.floor(diff/86400000);const h=Math.floor(diff%86400000/3600000);const m=Math.floor(diff%3600000/60000);const s=Math.floor(diff%60000/1000);document.getElementById("countdown").textContent=d.toString().padStart(2,"0")+" : "+h.toString().padStart(2,"0")+" : "+m.toString().padStart(2,"0")+" : "+s.toString().padStart(2,"0")}setInterval(updateCountdown,1000);updateCountdown();
</script>
</html>'''

write("oto-agency.html", agency)
print("Agency OTO page complete!")
print("All pages generated!")
