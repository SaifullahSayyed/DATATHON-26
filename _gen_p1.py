
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'
c = r"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>DATATHON 2026 — Anti-Gravity Experience</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@400;500&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollTrigger.min.js"></script>
<style>
:root{--bg:#050508;--s:#0d0f18;--b:#161b2e;--a:#c8ff00;--i:#5c4ee8;--w:#f0eee4;--m:#3d4566;--c:#0b0d16;--a2:#4af7c4;--a3:#ff6b6b;}
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box;}
html{scroll-behavior:auto;}
body{background:var(--bg);color:var(--w);font-family:"Syne",sans-serif;overflow-x:hidden;cursor:none;min-height:100vh;}
::selection{background:var(--i);color:#fff;}
::-webkit-scrollbar{width:5px;}::-webkit-scrollbar-track{background:var(--bg);}::-webkit-scrollbar-thumb{background:var(--b);border-radius:3px;}
#cursor-dot{position:fixed;width:10px;height:10px;background:var(--a);border-radius:50%;pointer-events:none;z-index:9999;transform:translate(-50%,-50%);mix-blend-mode:difference;transition:width .2s,height .2s;}
#cursor-ring{position:fixed;width:36px;height:36px;border:1px solid rgba(200,255,0,.5);border-radius:50%;pointer-events:none;z-index:9998;transform:translate(-50%,-50%);transition:width .25s,height .25s,border-color .25s;}
body.clicking #cursor-dot{width:5px;height:5px;}
body.hovering #cursor-dot{background:var(--i);width:14px;height:14px;}
body.hovering #cursor-ring{border-color:rgba(92,78,232,.8);width:50px;height:50px;}
#bg-canvas{position:fixed;top:0;left:0;width:100%;height:100%;z-index:0;pointer-events:none;}
#reading-progress{position:fixed;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,var(--i),var(--a),var(--a2));transform-origin:left;transform:scaleX(0);z-index:1001;box-shadow:0 0 12px var(--a);}
.sidebar{position:fixed;left:0;top:0;bottom:0;width:220px;background:rgba(8,10,20,.88);backdrop-filter:blur(24px);border-right:1px solid var(--b);padding:28px 0;z-index:100;overflow-y:auto;will-change:transform;}
.sidebar-logo{padding:0 20px 22px;border-bottom:1px solid var(--b);margin-bottom:14px;}
.sidebar-logo span{display:block;font-size:10px;color:var(--m);letter-spacing:3px;text-transform:uppercase;margin-bottom:5px;font-family:"DM Mono",monospace;}
.sidebar-logo h2{font-size:14px;font-weight:800;color:var(--a);text-shadow:0 0 20px rgba(200,255,0,.3);}
.nav-item{display:flex;align-items:center;gap:10px;padding:11px 20px;cursor:none;border-left:2px solid transparent;font-size:12px;color:var(--m);font-weight:600;letter-spacing:.3px;transition:color .3s,background .3s,border-color .3s;will-change:transform;position:relative;overflow:hidden;}
.nav-item::before{content:"";position:absolute;left:0;top:0;bottom:0;width:0;background:linear-gradient(90deg,rgba(200,255,0,.07),transparent);transition:width .3s;}
.nav-item:hover::before,.nav-item.active::before{width:100%;}
.nav-item:hover{color:var(--w);}
.nav-item.active{color:var(--a);border-left-color:var(--a);}
.nav-num{font-family:"DM Mono",monospace;font-size:10px;color:var(--m);min-width:18px;}
.nav-item.active .nav-num{color:var(--a);}
.main{margin-left:220px;padding:48px 56px;position:relative;z-index:10;}
.page-header{margin-bottom:48px;padding-bottom:32px;border-bottom:1px solid var(--b);}
.badge{display:inline-flex;align-items:center;gap:6px;background:rgba(200,255,0,.07);border:1px solid rgba(200,255,0,.2);color:var(--a);font-family:"DM Mono",monospace;font-size:10px;padding:5px 14px;border-radius:20px;letter-spacing:1.5px;text-transform:uppercase;margin-bottom:18px;}
.badge-dot{width:6px;height:6px;border-radius:50%;background:var(--a);animation:pulse 2s infinite;box-shadow:0 0 8px var(--a);}
.page-header h1{font-size:40px;font-weight:800;line-height:1.05;margin-bottom:10px;letter-spacing:-1px;}
.page-header h1 em{font-family:"Instrument Serif",serif;font-style:italic;color:var(--a);text-shadow:0 0 30px rgba(200,255,0,.25);}
.page-header p{color:var(--m);font-size:13px;font-family:"DM Mono",monospace;letter-spacing:.5px;}
.howto{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:44px;}
.howto-card{background:var(--c);border:1px solid var(--b);border-radius:12px;padding:18px;transition:border-color .3s,transform .3s,box-shadow .3s;will-change:transform;}
.howto-card:hover{border-color:rgba(92,78,232,.4);transform:translateY(-4px);box-shadow:0 12px 40px rgba(92,78,232,.12);}
.howto-icon{font-size:20px;margin-bottom:10px;}
.howto-card strong{display:block;font-size:12px;font-weight:700;margin-bottom:4px;}
.howto-card p{color:var(--m);font-size:11.5px;line-height:1.6;}
.expand-btn{background:var(--s);border:1px solid var(--b);color:var(--w);font-family:"Syne",sans-serif;font-size:12px;font-weight:700;padding:10px 22px;border-radius:8px;cursor:none;letter-spacing:.5px;margin-bottom:28px;transition:all .3s;position:relative;overflow:hidden;}
.expand-btn:hover{border-color:var(--a);color:var(--a);box-shadow:0 0 20px rgba(200,255,0,.1);}
.section{margin-bottom:64px;scroll-margin-top:32px;}
.section-header{display:flex;align-items:center;gap:16px;margin-bottom:28px;}
.section-num{font-family:"DM Mono",monospace;font-size:10px;color:var(--m);background:var(--s);border:1px solid var(--b);padding:4px 10px;border-radius:6px;letter-spacing:1px;}
.section-title{font-size:20px;font-weight:800;letter-spacing:-.5px;}
.section-divider{flex:1;height:1px;background:linear-gradient(90deg,var(--b),transparent);}
.speech-card{background:var(--c);border:1px solid var(--b);border-radius:14px;overflow:hidden;margin-bottom:20px;transition:border-color .3s,box-shadow .3s,transform .3s;will-change:transform;}
.speech-card:hover{border-color:rgba(92,78,232,.25);box-shadow:0 0 40px rgba(92,78,232,.06);}
.speech-card.open{border-color:rgba(200,255,0,.12);box-shadow:0 4px 60px rgba(200,255,0,.04);}
.speech-card-header{display:flex;align-items:center;justify-content:space-between;padding:15px 22px;background:rgba(13,15,24,.6);border-bottom:1px solid transparent;cursor:none;user-select:none;transition:background .2s;}
.speech-card.open .speech-card-header{border-bottom-color:var(--b);}
.speech-card-header:hover{background:rgba(20,24,38,.7);}
.speech-tag{font-family:"DM Mono",monospace;font-size:10px;padding:3px 9px;border-radius:4px;font-weight:500;letter-spacing:.5px;}
.tag-open,.tag-close{background:rgba(74,247,196,.08);color:var(--a2);border:1px solid rgba(74,247,196,.2);}
.tag-concern{background:rgba(255,107,107,.08);color:var(--a3);border:1px solid rgba(255,107,107,.2);}
.tag-answer{background:rgba(200,255,0,.08);color:var(--a);border:1px solid rgba(200,255,0,.2);}
.tag-data{background:rgba(92,78,232,.1);color:#a89fff;border:1px solid rgba(92,78,232,.22);}
.speech-card-title{font-size:13.5px;font-weight:700;}
.speech-chevron{color:var(--m);font-size:11px;transition:transform .4s cubic-bezier(.34,1.56,.64,1);}
.speech-card.open .speech-chevron{transform:rotate(180deg);}
.speech-body{display:none;padding:26px 30px;}
.speech-card.open .speech-body{display:block;animation:slideDown .3s ease;}
@keyframes slideDown{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:translateY(0)}}
.speech-text{font-family:"Instrument Serif",serif;font-size:17px;line-height:1.88;color:#c0c6de;margin-bottom:18px;}
.speech-text strong{color:var(--a);font-style:italic;}
.speech-text em.red{color:var(--a3);font-style:normal;font-weight:600;}
.speech-text em.green{color:var(--a2);font-style:normal;font-weight:600;}
.coach-tip{display:flex;gap:12px;background:rgba(200,255,0,.03);border:1px solid rgba(200,255,0,.1);border-radius:8px;padding:14px 18px;margin-top:16px;}
.coach-tip-icon{font-size:15px;flex-shrink:0;margin-top:2px;}
.coach-tip-text{font-size:12px;color:#7a83a8;line-height:1.65;font-family:"DM Mono",monospace;}
.coach-tip-text strong{color:var(--a);}
.data-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin:20px 0;}
.data-stat{background:var(--s);border:1px solid var(--b);border-radius:12px;padding:18px 16px;text-align:center;position:relative;overflow:hidden;transition:transform .3s,border-color .3s;will-change:transform;}
.data-stat::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 0,rgba(200,255,0,.06),transparent);opacity:0;transition:opacity .3s;}
.data-stat:hover{transform:translateY(-3px);border-color:rgba(200,255,0,.2);}
.data-stat:hover::before{opacity:1;}
.data-stat-num{font-family:"DM Mono",monospace;font-size:20px;font-weight:700;color:var(--a);display:block;margin-bottom:4px;text-shadow:0 0 16px rgba(200,255,0,.25);}
.data-stat-label{font-size:10px;color:var(--m);letter-spacing:.5px;text-transform:uppercase;}
.progress-bar{height:3px;background:rgba(255,255,255,.05);border-radius:2px;margin-top:8px;overflow:hidden;}
.progress-fill{height:100%;background:linear-gradient(90deg,var(--i),var(--a));border-radius:2px;}
.objection-box{background:rgba(255,107,107,.04);border:1px solid rgba(255,107,107,.14);border-radius:12px;padding:22px 26px;margin-bottom:16px;transition:border-color .3s,transform .3s;}
.objection-box:hover{border-color:rgba(255,107,107,.28);transform:translateX(4px);}
.objection-q{font-size:12px;font-weight:700;color:var(--a3);font-family:"DM Mono",monospace;margin-bottom:12px;}
.objection-q::before{content:"? LIKELY Q: ";}
.objection-a{font-family:"Instrument Serif",serif;font-size:16px;line-height:1.82;color:#c0c6de;}
.objection-a strong{color:var(--a2);font-style:italic;}
.phase-list{list-style:none;position:relative;padding-left:24px;}
.phase-list::before{content:"";position:absolute;left:7px;top:0;bottom:0;width:1px;background:linear-gradient(180deg,var(--i),var(--a),transparent);}
.phase-item{position:relative;margin-bottom:20px;padding-left:20px;}
.phase-item::before{content:"";position:absolute;left:-17px;top:7px;width:10px;height:10px;border-radius:50%;background:var(--a);border:2px solid var(--bg);box-shadow:0 0 10px rgba(200,255,0,.5);}
.phase-name{font-size:13px;font-weight:700;margin-bottom:3px;}
.phase-desc{font-size:12px;color:var(--m);line-height:1.55;}
.sponsor-tier{margin-bottom:20px;}
.tier-label{font-family:"DM Mono",monospace;font-size:10px;letter-spacing:2px;text-transform:uppercase;color:var(--m);margin-bottom:10px;padding-bottom:8px;border-bottom:1px solid var(--b);}
.sponsor-chips{display:flex;flex-wrap:wrap;gap:8px;}
.sponsor-chip{background:var(--s);border:1px solid var(--b);border-radius:6px;padding:6px 13px;font-size:12px;font-weight:600;display:flex;align-items:center;gap:6px;transition:all .3s;cursor:none;}
.sponsor-chip:hover{border-color:rgba(200,255,0,.3);transform:translateY(-2px);box-shadow:0 4px 16px rgba(200,255,0,.08);}
.dot{width:6px;height:6px;border-radius:50%;}
.dot-t1{background:var(--a3);}.dot-t2{background:#ff9d4d;}.dot-t3{background:#ffd447;}.dot-t4{background:var(--a2);}.dot-t5{background:#a89fff;}
.checklist{list-style:none;}
.checklist li{display:flex;align-items:flex-start;gap:10px;padding:9px 0;border-bottom:1px solid rgba(255,255,255,.03);font-size:13px;line-height:1.5;color:#9aa0bc;}
.checklist li::before{content:"→";color:var(--a);font-weight:700;flex-shrink:0;}
.w1-box{margin-top:26px;padding:22px 26px;background:rgba(200,255,0,.04);border:1px solid rgba(200,255,0,.14);border-radius:12px;}
.w1-box-title{font-family:"DM Mono",monospace;font-size:11px;color:var(--a);letter-spacing:1px;text-transform:uppercase;margin-bottom:14px;}
.shockwave{position:fixed;width:0;height:0;border-radius:50%;pointer-events:none;z-index:9990;transform:translate(-50%,-50%);animation:ripple .7s ease-out forwards;}
.shockwave2{animation-delay:.1s;}
@keyframes ripple{0%{width:0;height:0;border:2px solid var(--a);opacity:.9}100%{width:400px;height:400px;border:1px solid rgba(200,255,0,.05);opacity:0}}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
@keyframes glow{0%,100%{text-shadow:0 0 20px rgba(200,255,0,.2)}50%{text-shadow:0 0 40px rgba(200,255,0,.5)}}
@keyframes fadeUp{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:translateY(0)}}
@keyframes letterOrbit{0%{opacity:0;transform:rotate(var(--r,0deg)) translateX(200px) scale(0)}70%{transform:rotate(var(--r,0deg)) translateX(-10px) scale(1.05)}100%{opacity:1;transform:rotate(0deg) translateX(0) scale(1)}}
.float-el{animation:float var(--dur,4s) ease-in-out infinite;animation-delay:var(--del,0s);}
@media(max-width:768px){.sidebar{display:none;}.main{margin-left:0;padding:24px 20px;}.howto{grid-template-columns:1fr;}.data-row{grid-template-columns:repeat(2,1fr);}.page-header h1{font-size:28px;}}
</style>
"""
with open(p,'a',encoding='utf-8') as f:
    f.write(c)
print('Part1 written')
