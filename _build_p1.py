
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'
# Clear the file first
open(p,'w',encoding='utf-8').close()

c = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>DATATHON 2026 — Anti-Gravity 3D Experience</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@400;500&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollTrigger.min.js"></script>
<style>
:root{--a:#c8ff00;--i:#5c4ee8;--w:#f0eee4;--bg:#050508;--m:#3d4566;--a2:#4af7c4;--a3:#ff6b6b;--card:rgba(8,10,22,0.82);}
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box;}
html{scroll-behavior:smooth;}
body{background:var(--bg);color:var(--w);font-family:"Syne",sans-serif;overflow-x:hidden;cursor:none;}
::selection{background:var(--i);color:#fff;}
::-webkit-scrollbar{width:4px;}::-webkit-scrollbar-track{background:var(--bg);}::-webkit-scrollbar-thumb{background:var(--i);border-radius:2px;}

/* CUSTOM CURSOR */
#cx{position:fixed;width:12px;height:12px;background:var(--a);border-radius:50%;pointer-events:none;z-index:9999;transform:translate(-50%,-50%);mix-blend-mode:difference;}
#cr{position:fixed;width:40px;height:40px;border:1.5px solid rgba(200,255,0,.5);border-radius:50%;pointer-events:none;z-index:9998;transform:translate(-50%,-50%);transition:width .25s,height .25s,border-color .25s,background .25s;}
body.hov #cr{width:56px;height:56px;border-color:rgba(92,78,232,.9);background:rgba(92,78,232,.08);}
body.clk #cx{transform:translate(-50%,-50%) scale(.5);}
body.clk #cr{width:60px;height:60px;background:rgba(200,255,0,.15);}

/* THREE.JS CANVAS */
#three-canvas{position:fixed;top:0;left:0;width:100%;height:100%;z-index:0;}

/* TOP NAV BAR */
.topbar{position:fixed;top:0;left:0;right:0;z-index:200;padding:20px 40px;display:flex;align-items:center;justify-content:space-between;background:linear-gradient(180deg,rgba(5,5,8,.9) 0%,transparent 100%);pointer-events:none;}
.topbar-logo{font-size:13px;font-weight:800;color:var(--a);letter-spacing:2px;text-transform:uppercase;font-family:"DM Mono",monospace;text-shadow:0 0 20px rgba(200,255,0,.4);}
.topbar-status{font-family:"DM Mono",monospace;font-size:11px;color:var(--m);letter-spacing:1px;display:flex;align-items:center;gap:8px;}
.status-dot{width:6px;height:6px;border-radius:50%;background:var(--a);animation:pulse 2s infinite;box-shadow:0 0 8px var(--a);}

/* DOT NAVIGATION */
.dotnav{position:fixed;right:32px;top:50%;transform:translateY(-50%);z-index:200;display:flex;flex-direction:column;gap:14px;align-items:center;}
.dn{width:8px;height:8px;border-radius:50%;border:1.5px solid rgba(255,255,255,.25);cursor:pointer;transition:all .35s cubic-bezier(.34,1.56,.64,1);pointer-events:all;}
.dn.on{background:var(--a);border-color:var(--a);box-shadow:0 0 12px var(--a);transform:scale(1.5);}
.dn:hover{border-color:var(--w);transform:scale(1.3);}
.dn-label{position:absolute;right:22px;top:50%;transform:translateY(-50%);font-family:"DM Mono",monospace;font-size:10px;color:var(--m);white-space:nowrap;opacity:0;transition:opacity .2s;letter-spacing:1px;pointer-events:none;}
.dn:hover .dn-label{opacity:1;}

/* READING PROGRESS */
#rp{position:fixed;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,var(--i),var(--a),var(--a2));transform-origin:left;transform:scaleX(0);z-index:300;box-shadow:0 0 10px var(--a);}

/* SECTIONS */
.panel{position:relative;min-height:100vh;display:flex;align-items:center;justify-content:center;z-index:10;padding:80px 40px;}
.panel-hero{align-items:center;overflow:hidden;}

/* HERO */
.hero-content{text-align:center;position:relative;z-index:10;}
.hero-eyebrow{font-family:"DM Mono",monospace;font-size:11px;color:var(--m);letter-spacing:3px;text-transform:uppercase;margin-bottom:28px;opacity:0;}
.hero-badge{display:inline-flex;align-items:center;gap:8px;background:rgba(200,255,0,.08);border:1px solid rgba(200,255,0,.25);color:var(--a);font-family:"DM Mono",monospace;font-size:10px;padding:6px 18px;border-radius:30px;letter-spacing:2px;text-transform:uppercase;margin-bottom:32px;opacity:0;}
.hero-title{font-size:clamp(72px,11vw,160px);font-weight:800;line-height:.9;letter-spacing:-4px;background:linear-gradient(135deg,#f0eee4 20%,#c8ff00 55%,#5c4ee8 90%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;margin-bottom:0;opacity:0;}
.hero-sub{font-size:clamp(13px,1.5vw,17px);font-family:"DM Mono",monospace;color:var(--m);letter-spacing:3px;text-transform:uppercase;margin-top:24px;margin-bottom:48px;opacity:0;}
.scroll-hint{display:inline-flex;flex-direction:column;align-items:center;gap:8px;color:var(--m);font-family:"DM Mono",monospace;font-size:11px;letter-spacing:2px;opacity:0;animation:scrollBounce 2s ease-in-out infinite;}
.scroll-line{width:1px;height:48px;background:linear-gradient(180deg,var(--a),transparent);animation:scrollBounce 2s ease-in-out infinite;}

/* GLASS CARD */
.glass-card{background:var(--card);backdrop-filter:blur(28px) saturate(160%);-webkit-backdrop-filter:blur(28px) saturate(160%);border:1px solid rgba(255,255,255,.07);border-top:1px solid rgba(255,255,255,.14);border-radius:24px;padding:52px 60px;max-width:920px;width:100%;position:relative;overflow:hidden;box-shadow:0 0 80px rgba(92,78,232,.12),0 40px 80px rgba(0,0,0,.6),inset 0 1px 0 rgba(255,255,255,.06);}
.glass-card::before{content:"";position:absolute;inset:0;background:linear-gradient(135deg,rgba(92,78,232,.08) 0%,transparent 50%,rgba(200,255,0,.05) 100%);pointer-events:none;}
.glass-card::after{content:"";position:absolute;top:0;left:-100%;width:200%;height:100%;background:linear-gradient(105deg,transparent 40%,rgba(255,255,255,.03) 50%,transparent 60%);transition:left .8s ease;pointer-events:none;}
.glass-card:hover::after{left:100%;}

/* CARD HEADER */
.card-header{display:flex;align-items:center;gap:14px;margin-bottom:24px;}
.card-num{font-family:"DM Mono",monospace;font-size:11px;color:var(--m);background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);padding:4px 12px;border-radius:6px;letter-spacing:2px;}
.card-tag{font-family:"DM Mono",monospace;font-size:10px;padding:4px 12px;border-radius:20px;letter-spacing:1px;font-weight:600;}
.t-open,.t-close{background:rgba(74,247,196,.1);color:var(--a2);border:1px solid rgba(74,247,196,.25);}
.t-data{background:rgba(92,78,232,.12);color:#a89fff;border:1px solid rgba(92,78,232,.3);}
.t-ans{background:rgba(200,255,0,.1);color:var(--a);border:1px solid rgba(200,255,0,.25);}
.t-concern{background:rgba(255,107,107,.1);color:var(--a3);border:1px solid rgba(255,107,107,.25);}
.card-title{font-size:30px;font-weight:800;letter-spacing:-.8px;line-height:1.1;margin-bottom:24px;background:linear-gradient(135deg,var(--w),rgba(240,238,228,.7));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.card-divider{height:1px;background:linear-gradient(90deg,rgba(92,78,232,.4),rgba(200,255,0,.3),transparent);margin:24px 0;}

/* SPEECH TEXT */
.stext{font-family:"Instrument Serif",serif;font-size:18px;line-height:1.9;color:rgba(200,204,222,.9);margin-bottom:20px;}
.stext strong{color:var(--a);font-style:italic;}
.stext em.red{color:var(--a3);font-style:normal;font-weight:600;}

/* COACH TIP */
.tip{display:flex;gap:14px;background:rgba(200,255,0,.04);border:1px solid rgba(200,255,0,.12);border-radius:12px;padding:16px 20px;margin-top:20px;}
.tip-ico{font-size:16px;flex-shrink:0;}
.tip-txt{font-size:12px;color:#7a83a8;line-height:1.7;font-family:"DM Mono",monospace;}
.tip-txt strong{color:var(--a);}

/* STATS GRID */
.stats-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:16px;margin:28px 0;}
.stat-box{background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.07);border-radius:16px;padding:20px 16px;text-align:center;position:relative;overflow:hidden;transition:transform .4s cubic-bezier(.34,1.56,.64,1),border-color .3s;cursor:default;}
.stat-box::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 0,rgba(200,255,0,.08),transparent 70%);opacity:0;transition:opacity .3s;}
.stat-box:hover{transform:translateY(-6px) scale(1.02);border-color:rgba(200,255,0,.25);}
.stat-box:hover::before{opacity:1;}
.stat-num{font-family:"DM Mono",monospace;font-size:22px;font-weight:700;color:var(--a);display:block;margin-bottom:6px;text-shadow:0 0 20px rgba(200,255,0,.3);}
.stat-lbl{font-size:10px;color:var(--m);letter-spacing:1px;text-transform:uppercase;}

/* PHASE TIMELINE */
.timeline{position:relative;padding-left:28px;margin:24px 0;}
.timeline::before{content:"";position:absolute;left:8px;top:0;bottom:0;width:1px;background:linear-gradient(180deg,var(--i),var(--a),transparent);}
.t-item{position:relative;margin-bottom:24px;padding-left:20px;}
.t-item::before{content:"";position:absolute;left:-20px;top:8px;width:10px;height:10px;border-radius:50%;background:var(--a);border:2px solid var(--bg);box-shadow:0 0 12px rgba(200,255,0,.6);}
.t-name{font-size:14px;font-weight:700;margin-bottom:4px;color:var(--w);}
.t-desc{font-size:12px;color:var(--m);line-height:1.6;}

/* SPONSOR CHIPS */
.stier{margin-bottom:22px;}
.stier-lbl{font-family:"DM Mono",monospace;font-size:10px;letter-spacing:2px;text-transform:uppercase;color:var(--m);margin-bottom:10px;padding-bottom:8px;border-bottom:1px solid rgba(255,255,255,.06);}
.chips{display:flex;flex-wrap:wrap;gap:8px;}
.chip{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:8px;padding:7px 15px;font-size:12px;font-weight:600;display:flex;align-items:center;gap:7px;transition:all .3s;cursor:default;}
.chip:hover{border-color:rgba(200,255,0,.35);background:rgba(200,255,0,.06);transform:translateY(-2px);}
.dot{width:6px;height:6px;border-radius:50%;}
.r{background:var(--a3);}.o{background:#ff9d4d;}.y{background:#ffd447;}.g{background:var(--a2);}.p{background:#a89fff;}

/* OBJECTION */
.obj{background:rgba(255,107,107,.05);border:1px solid rgba(255,107,107,.18);border-radius:14px;padding:24px 28px;margin-bottom:18px;transition:transform .3s,border-color .3s;}
.obj:hover{transform:translateX(6px);border-color:rgba(255,107,107,.35);}
.obj-q{font-size:12px;font-weight:700;color:var(--a3);font-family:"DM Mono",monospace;margin-bottom:12px;letter-spacing:.3px;}
.obj-a{font-family:"Instrument Serif",serif;font-size:16px;line-height:1.85;color:rgba(200,204,222,.9);}
.obj-a strong{color:var(--a2);font-style:italic;}

/* CHECKLIST */
.chk{list-style:none;margin-top:8px;}
.chk li{display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-bottom:1px solid rgba(255,255,255,.04);font-size:13px;line-height:1.5;color:#9aa0bc;}
.chk li::before{content:"→";color:var(--a);flex-shrink:0;font-weight:700;}

/* CTA BLOCK */
.cta-block{display:flex;flex-direction:column;align-items:center;text-align:center;gap:24px;padding:40px;}
.cta-title{font-size:clamp(32px,4vw,52px);font-weight:800;letter-spacing:-1.5px;background:linear-gradient(135deg,var(--w),var(--a));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;line-height:1.1;}
.mag-btn{position:relative;display:inline-flex;align-items:center;gap:10px;background:var(--a);color:var(--bg);font-family:"Syne",sans-serif;font-size:15px;font-weight:800;padding:16px 40px;border-radius:60px;border:none;cursor:none;letter-spacing:.5px;will-change:transform;box-shadow:0 0 40px rgba(200,255,0,.3),0 20px 60px rgba(0,0,0,.5);transition:box-shadow .3s;}
.mag-btn:hover{box-shadow:0 0 60px rgba(200,255,0,.5),0 20px 60px rgba(0,0,0,.5);}
.w1{background:rgba(200,255,0,.04);border:1px solid rgba(200,255,0,.15);border-radius:16px;padding:28px 32px;margin-top:28px;}
.w1-t{font-family:"DM Mono",monospace;font-size:11px;color:var(--a);letter-spacing:1.5px;text-transform:uppercase;margin-bottom:16px;}

/* SHOCKWAVE */
.sw{position:fixed;border-radius:50%;pointer-events:none;z-index:9990;transform:translate(-50%,-50%);animation:swAnim .8s ease-out forwards;}
@keyframes swAnim{0%{width:0;height:0;border:2px solid rgba(200,255,0,.8);opacity:1}100%{width:500px;height:500px;border:1px solid rgba(200,255,0,0);opacity:0}}
.sw2{animation-delay:.1s;}

/* KEYFRAMES */
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}}
@keyframes scrollBounce{0%,100%{transform:translateY(0)}50%{transform:translateY(8px)}}
@keyframes fadeUp{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:translateY(0)}}
@keyframes fadeLeft{from{opacity:0;transform:translateX(-60px)}to{opacity:1;transform:translateX(0)}}
@keyframes fadeRight{from{opacity:0;transform:translateX(60px)}to{opacity:1;transform:translateX(0)}}
@keyframes scaleIn{from{opacity:0;transform:scale(.85)}to{opacity:1;transform:scale(1)}}

/* SECTION REVEAL — hidden initially */
.glass-card{opacity:0;transform:translateY(60px);}

@media(max-width:768px){
.glass-card{padding:28px 24px;border-radius:16px;}
.panel{padding:60px 16px;}
.card-title{font-size:22px;}
.hero-title{letter-spacing:-2px;}
.dotnav{right:12px;}
}
</style>
"""
with open(p,'a',encoding='utf-8') as f:
    f.write(c)
print('P1 done')
