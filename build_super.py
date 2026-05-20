#!/usr/bin/env python3
import os
BASE = "/home/workspace/MiroFish-Full"
os.makedirs(BASE, exist_ok=True)
print("builder ready")

html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MiroFish — AI Prediction Engine for Betting Markets</title>
<meta name="description" content="Prediction markets hit $64 billion in 2025. MiroFish runs 1,000+ AI agents through any scenario and tells you the REAL odds before you spend a dollar.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--primary:#00d4ff;--secondary:#7c3aed;--accent:#f59e0b;--success:#22c55e;--danger:#ef4444;--dark:#0a0a0f;--darker:#050508;--card:#12121a;--text:#e2e8f0;--text-dim:#94a3b8}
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
.countdown{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:#ef4444;padding:.5rem 1.5rem;border-radius:50px;font-size:.85rem;font-weight:600;margin-bottom:2rem;animation:pulse-red 2s infinite}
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
.stats{display:flex;justify-content:center;gap:4rem;flex-wrap:wrap;margin-top:3rem}
.stat{text-align:center}
.stat-number{font-size:2.5rem;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.stat-label{font-size:.9rem;color:var(--text-dim)}
.section{padding:6rem 4%;max-width:1200px;margin:0 auto}
.section-header{text-align:center;margin-bottom:4rem}
.section-title{font-size:2.5rem;font-weight:800;margin-bottom:1rem}
.section-title span{background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.section-subtitle{color:var(--text-dim);max-width:600px;margin:0 auto;font-size:1.1rem}
.live-stats{background:var(--card);border-radius:20px;padding:2rem;margin:3rem 0;border:1px solid rgba(255,255,255,.05);max-width:900px}
.live-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:1.5rem;text-align:center}
.live-stat{padding:1rem}
.live-stat .icon{font-size:2rem;margin-bottom:.5rem}
.live-stat .value{font-size:1.5rem;font-weight:700;color:var(--primary)}
.live-stat .label{font-size:.75rem;color:var(--text-dim);margin-top:.25rem}
.live-indicator{display:flex;align-items:center;justify-content:center;gap:.5rem;color:var(--success);font-size:.85rem;margin-bottom:1rem}
.live-dot{width:8px;height:8px;border-radius:50%;background:var(--success);animation:pulse 1s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.5}}
.terminal{background:#0d1117;border-radius:16px;overflow:hidden;border:1px solid rgba(255,255,255,.1);max-width:700px;margin:0 auto;font-family:JetBrains Mono,monospace;font-size:.85rem}
.terminal-header{background:#161b22;padding:.75rem 1rem;display:flex;align-items:center;gap:.5rem}
.terminal-btn{width:12px;height:12px;border-radius:50%}
.terminal-btn.red{background:#ff5f57}
.terminal-btn.yellow{background:#febc2e}
.terminal-btn.green{background:#28c840}
.terminal-title{color:var(--text-dim);font-size:.8rem;margin-left:1rem}
.terminal-body{padding:1.5rem;text-align:left;max-height:400px;overflow-y:auto}
.terminal-line{margin-bottom:.5rem}
.terminal-line.cyan{color:var(--primary)}
.terminal-line.green{color:var(--success)}
.terminal-line.yellow{color:var(--accent)}
.terminal-line.red{color:var(--danger)}
.terminal-line.dim{color:var(--text-dim)}
.prob-bar{height:16px;background:rgba(255,255,255,.1);border-radius:4px;overflow:hidden;margin:.25rem 0}
.prob-fill{height:100%;background:linear-gradient(90deg,var(--primary),var(--secondary));border-radius:4px;transition:width 1s}
.market-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1.5rem;margin-top:2rem}
.market-card{background:var(--card);border-radius:16px;padding:1.5rem;border:1px solid rgba(255,255,255,.05);transition:all .3s}
.market-card:hover{transform:translateY(-4px);border-color:rgba(0,212,255,.2)}
.market-icon{font-size:2.5rem;margin-bottom:1rem}
.market-name{font-size:1.25rem;font-weight:700;margin-bottom:.5rem}
.market-stats{display:flex;gap:1rem;margin:1rem 0}
.market-stat{text-align:center;flex:1;padding:.75rem;background:rgba(0,0,0,.3);border-radius:8px}
.market-stat .value{font-size:1.25rem;font-weight:700;color:var(--primary)}
.market-stat .label{font-size:.7rem;color:var(--text-dim)}
'''
html += '''
</style>
</head>
<body>
<div class="gradient-bg"></div>
<nav>
<div class="logo">🐟 MiroFish</div>
<a href="#pricing" class="nav-cta">Get Access — $47</a>
</nav>

<section class="hero">
<div class="countdown">🔥 OFFER EXPIRES IN: <span id="countdown">23 : 59 : 59</span></div>
<h1>Turn Any Bet Into a<br><span>Probability Report</span></h1>
<p class="hero-subtitle">The prediction markets hit <strong>$64 BILLION</strong> in 2025. MiroFish runs 1,000+ AI agents through any scenario and tells you the REAL odds before you spend a dollar.</p>
<div class="cta-group">
<a href="#pricing" class="btn btn-primary">🐟 Get MiroFish — $47</a>
<a href="#demo" class="btn btn-secondary">See How It Works</a>
</div>
<div class="coupon">Use Code <strong>AIWINS</strong> for $10 Off — First 50 Only!</div>
<div class="stats">
<div class="stat"><div class="stat-number">$64B</div><div class="stat-label">Market Volume 2025</div></div>
<div class="stat"><div class="stat-number">1,000+</div><div class="stat-label">AI Agents Running</div></div>
<div class="stat"><div class="stat-number">80%</div><div class="stat-label">Sports Prediction Accuracy</div></div>
</div>
</section>
'''
echo "Chunk 2 added - Hero section"
