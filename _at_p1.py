
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'
open(p,'w',encoding='utf-8').close()
c = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>DATATHON 2026 — Anti-Gravity Experience</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@400;500&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
<style>
:root{--a:#c8ff00;--i:#5c4ee8;--w:#f0eee4;--bg:#020306;--m:#2e3554;--a2:#4af7c4;--a3:#ff6b6b;}
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box;}
body{background:var(--bg);color:var(--w);font-family:"Syne",sans-serif;overflow-x:hidden;cursor:none;}
::selection{background:var(--i);color:#fff;}
::-webkit-scrollbar{width:3px;}::-webkit-scrollbar-track{background:var(--bg);}::-webkit-scrollbar-thumb{background:var(--i);border-radius:2px;}

/* CURSOR */
#cx{position:fixed;width:10px;height:10px;background:var(--a);border-radius:50%;pointer-events:none;z-index:9999;transform:translate(-50%,-50%);mix-blend-mode:difference;transition:width .15s,height .15s;}
#cr{position:fixed;width:36px;height:36px;border:1.5px solid rgba(200,255,0,.5);border-radius:50%;pointer-events:none;z-index:9998;transform:translate(-50%,-50%);transition:width .25s,height .25s,border-color .25s;}
body.hov #cx{width:15px;height:15px;}body.hov #cr{width:52px;height:52px;border-color:rgba(92,78,232,.9);}
body.clk #cx{transform:translate(-50%,-50%) scale(.3);}body.clk #cr{width:64px;height:64px;}

/* CANVAS */
#three-canvas{position:fixed;top:0;left:0;width:100%;height:100%;z-index:0;}

/* LOADER */
#loader{position:fixed;inset:0;z-index:10000;background:var(--bg);display:flex;align-items:center;justify-content:center;flex-direction:column;gap:24px;transition:opacity 1.4s .2s,visibility 1.4s .2s;}
#loader.gone{opacity:0;visibility:hidden;pointer-events:none;}
.ld-logo{font-size:11px;font-family:"DM Mono",monospace;color:var(--a);letter-spacing:6px;text-transform:uppercase;}
.ld-pct{font-size:56px;font-weight:800;color:var(--a);text-shadow:0 0 40px rgba(200,255,0,.6);line-height:1;font-family:"DM Mono",monospace;}
.ld-bar{width:260px;height:1px;background:rgba(255,255,255,.07);position:relative;overflow:hidden;}
.ld-fill{position:absolute;left:0;top:0;height:100%;background:var(--a);width:0;box-shadow:0 0 14px var(--a);}
.ld-status{font-family:"DM Mono",monospace;font-size:9px;color:var(--m);letter-spacing:2px;text-transform:uppercase;}

/* OVERLAYS */
#scanlines{position:fixed;inset:0;z-index:90;pointer-events:none;background:repeating-linear-gradient(0deg,transparent,transparent 2px,rgba(0,0,0,.05) 2px,rgba(0,0,0,.05) 4px);opacity:.6;}
#vignette{position:fixed;inset:0;z-index:91;pointer-events:none;background:radial-gradient(ellipse at center,transparent 35%,rgba(0,0,0,.8) 100%);}

/* HUD */
.hud{position:fixed;z-index:150;font-family:"DM Mono",monospace;font-size:9px;color:rgba(255,255,255,.11);letter-spacing:1.5px;pointer-events:none;line-height:1.9;text-transform:uppercase;}
.hud-tl{top:66px;left:24px;}
.hud-tr{top:66px;right:24px;text-align:right;}
.hud-bl{bottom:60px;left:24px;}
.hud-br{bottom:60px;right:24px;text-align:right;}

/* TOPBAR */
.topbar{position:fixed;top:0;left:0;right:0;z-index:200;padding:18px 32px;display:flex;align-items:center;justify-content:space-between;pointer-events:none;}
.topbar::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(2,3,6,.97) 0%,transparent 100%);z-index:-1;}
.tb-logo{font-size:11px;font-weight:800;color:var(--a);letter-spacing:4px;text-transform:uppercase;font-family:"DM Mono",monospace;text-shadow:0 0 24px rgba(200,255,0,.5);}
.tb-info{font-family:"DM Mono",monospace;font-size:9px;color:var(--m);letter-spacing:2px;display:flex;align-items:center;gap:8px;}
.sdot{width:5px;height:5px;border-radius:50%;background:var(--a);animation:pulse 1.8s infinite;box-shadow:0 0 6px var(--a);}

/* CONTROLS */
.controls{position:fixed;bottom:24px;left:50%;transform:translateX(-50%);z-index:200;display:flex;align-items:center;gap:16px;font-family:"DM Mono",monospace;font-size:9px;color:rgba(255,255,255,.2);letter-spacing:1.5px;}
.key{display:inline-flex;align-items:center;justify-content:center;border:1px solid rgba(255,255,255,.12);border-radius:3px;padding:2px 7px;font-size:9px;color:rgba(255,255,255,.3);min-width:20px;}

/* READING PROGRESS */
#rp{position:fixed;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,var(--i),var(--a),var(--a2));transform-origin:left;transform:scaleX(0);z-index:300;box-shadow:0 0 12px var(--a);}

/* SECTION COUNTER */
.sec-counter{position:fixed;right:28px;bottom:24px;z-index:200;font-family:"DM Mono",monospace;font-size:10px;color:rgba(255,255,255,.18);letter-spacing:2px;}
.sec-counter span{color:var(--a);}

/* CONTENT SECTIONS */
.cs{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);width:min(860px,93vw);z-index:10;opacity:0;pointer-events:none;will-change:opacity,transform;}

/* GLASS PANEL */
.gp{background:rgba(3,4,14,.9);backdrop-filter:blur(36px) saturate(200%);-webkit-backdrop-filter:blur(36px) saturate(200%);border:1px solid rgba(255,255,255,.055);border-top:1px solid rgba(255,255,255,.13);border-radius:20px;padding:48px 58px;position:relative;overflow:hidden;box-shadow:0 0 120px rgba(92,78,232,.18),0 50px 100px rgba(0,0,0,.75),inset 0 1px 0 rgba(255,255,255,.06);}
.gp::before{content:"";position:absolute;inset:0;background:linear-gradient(135deg,rgba(92,78,232,.08) 0%,transparent 55%,rgba(200,255,0,.04) 100%);pointer-events:none;}
.gp::after{content:"";position:absolute;top:0;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent 0%,var(--i) 30%,var(--a) 70%,transparent 100%);}

/* HERO */
.hero-gp{background:transparent;backdrop-filter:none;border:none;box-shadow:none;text-align:center;padding:40px;}
.hero-gp::before,.hero-gp::after{display:none;}
.hero-eyebrow{font-family:"DM Mono",monospace;font-size:10px;color:var(--m);letter-spacing:5px;text-transform:uppercase;margin-bottom:22px;}
.hero-badge{display:inline-flex;align-items:center;gap:8px;background:rgba(200,255,0,.07);border:1px solid rgba(200,255,0,.22);color:var(--a);font-family:"DM Mono",monospace;font-size:10px;padding:6px 20px;border-radius:30px;letter-spacing:2px;text-transform:uppercase;margin-bottom:32px;}
.hero-title{font-size:clamp(60px,9.5vw,148px);font-weight:800;line-height:.88;letter-spacing:-4px;background:linear-gradient(135deg,#f0eee4 5%,#c8ff00 45%,#5c4ee8 88%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;position:relative;}
.hero-sub{font-family:"DM Mono",monospace;font-size:12px;color:var(--m);letter-spacing:5px;text-transform:uppercase;margin-top:26px;}
.hero-scroll{display:flex;flex-direction:column;align-items:center;gap:10px;margin-top:48px;color:rgba(255,255,255,.2);font-family:"DM Mono",monospace;font-size:9px;letter-spacing:3px;animation:sh 2.4s ease-in-out infinite;}
.hero-scroll-line{width:1px;height:48px;background:linear-gradient(180deg,transparent,var(--a));animation:sh 2.4s ease-in-out infinite;}

/* CARD */
.card-head{display:flex;align-items:center;gap:14px;margin-bottom:20px;}
.c-num{font-family:"DM Mono",monospace;font-size:10px;color:var(--m);background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);padding:4px 12px;border-radius:5px;letter-spacing:2px;}
.c-tag{font-family:"DM Mono",monospace;font-size:10px;padding:4px 14px;border-radius:20px;letter-spacing:1px;font-weight:600;}
.t-o,.t-cl{background:rgba(74,247,196,.09);color:var(--a2);border:1px solid rgba(74,247,196,.22);}
.t-d{background:rgba(92,78,232,.1);color:#a89fff;border:1px solid rgba(92,78,232,.25);}
.t-a{background:rgba(200,255,0,.09);color:var(--a);border:1px solid rgba(200,255,0,.22);}
.t-c{background:rgba(255,107,107,.09);color:var(--a3);border:1px solid rgba(255,107,107,.22);}
.card-title{font-size:27px;font-weight:800;letter-spacing:-.7px;line-height:1.1;margin-bottom:20px;background:linear-gradient(135deg,var(--w),rgba(240,238,228,.6));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.divider{height:1px;background:linear-gradient(90deg,rgba(92,78,232,.5),rgba(200,255,0,.3),transparent);margin:16px 0;}
.st{font-family:"Instrument Serif",serif;font-size:17px;line-height:1.9;color:rgba(196,202,225,.88);margin-bottom:16px;}
.st strong{color:var(--a);font-style:italic;}
.st em.r{color:var(--a3);font-style:normal;font-weight:600;}
.tip{display:flex;gap:12px;background:rgba(200,255,0,.03);border:1px solid rgba(200,255,0,.1);border-radius:10px;padding:14px 16px;margin-top:14px;}
.ti{font-size:14px;flex-shrink:0;}
.tt{font-size:11px;color:#606880;line-height:1.75;font-family:"DM Mono",monospace;}
.tt strong{color:var(--a);}
.sg{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:14px;margin:18px 0;}
.sb{background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.06);border-radius:14px;padding:18px 14px;text-align:center;transition:all .4s cubic-bezier(.34,1.56,.64,1);}
.sb:hover{transform:translateY(-5px) scale(1.03);border-color:rgba(200,255,0,.25);}
.sn{font-family:"DM Mono",monospace;font-size:20px;font-weight:700;color:var(--a);display:block;margin-bottom:4px;text-shadow:0 0 18px rgba(200,255,0,.3);}
.sl{font-size:9px;color:var(--m);letter-spacing:1.5px;text-transform:uppercase;}
.tl{position:relative;padding-left:24px;margin:18px 0;}
.tl::before{content:"";position:absolute;left:7px;top:0;bottom:0;width:1px;background:linear-gradient(180deg,var(--i),var(--a),transparent);}
.ti-x{position:relative;margin-bottom:18px;padding-left:18px;}
.ti-x::before{content:"";position:absolute;left:-17px;top:7px;width:9px;height:9px;border-radius:50%;background:var(--a);border:2px solid var(--bg);box-shadow:0 0 12px rgba(200,255,0,.5);}
.tn{font-size:13px;font-weight:700;margin-bottom:3px;}
.td{font-size:11.5px;color:var(--m);line-height:1.55;}
.st-tier{margin-bottom:18px;}
.st-lbl{font-family:"DM Mono",monospace;font-size:9px;letter-spacing:2px;text-transform:uppercase;color:var(--m);margin-bottom:8px;padding-bottom:6px;border-bottom:1px solid rgba(255,255,255,.05);}
.chips{display:flex;flex-wrap:wrap;gap:7px;}
.chip{background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.07);border-radius:7px;padding:5px 12px;font-size:11px;font-weight:600;display:flex;align-items:center;gap:6px;transition:all .3s;}
.chip:hover{border-color:rgba(200,255,0,.3);transform:translateY(-2px);background:rgba(200,255,0,.05);}
.dot{width:5px;height:5px;border-radius:50%;}
.r{background:var(--a3);}.o{background:#ff9d4d;}.y{background:#ffd447;}.g{background:var(--a2);}.p{background:#a89fff;}
.obj{background:rgba(255,107,107,.04);border:1px solid rgba(255,107,107,.16);border-radius:12px;padding:18px 22px;margin-bottom:13px;transition:transform .3s;}
.obj:hover{transform:translateX(5px);}
.oq{font-size:11px;font-weight:700;color:var(--a3);font-family:"DM Mono",monospace;margin-bottom:9px;letter-spacing:.3px;}
.oa{font-family:"Instrument Serif",serif;font-size:15px;line-height:1.82;color:rgba(196,202,225,.88);}
.oa strong{color:var(--a2);font-style:italic;}
.cta{text-align:center;padding:16px 0;}
.cta-t{font-size:clamp(26px,3.5vw,42px);font-weight:800;letter-spacing:-1px;background:linear-gradient(135deg,var(--w),var(--a));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;line-height:1.1;margin-bottom:14px;}
.mag-btn{position:relative;display:inline-flex;align-items:center;gap:10px;background:var(--a);color:var(--bg);font-family:"Syne",sans-serif;font-size:14px;font-weight:800;padding:14px 36px;border-radius:60px;border:none;cursor:none;letter-spacing:.5px;box-shadow:0 0 50px rgba(200,255,0,.35),0 20px 50px rgba(0,0,0,.5);will-change:transform;transition:box-shadow .3s;}
.mag-btn:hover{box-shadow:0 0 70px rgba(200,255,0,.55),0 20px 50px rgba(0,0,0,.5);}
.chk{list-style:none;margin-top:10px;}
.chk li{display:flex;gap:10px;padding:8px 0;border-bottom:1px solid rgba(255,255,255,.03);font-size:12px;line-height:1.5;color:#7880a0;}
.chk li::before{content:"→";color:var(--a);flex-shrink:0;font-weight:700;}
.wb{background:rgba(200,255,0,.04);border:1px solid rgba(200,255,0,.13);border-radius:14px;padding:22px 26px;margin-top:18px;}
.wb-t{font-family:"DM Mono",monospace;font-size:10px;color:var(--a);letter-spacing:2px;text-transform:uppercase;margin-bottom:12px;}

/* SHOCKWAVE */
.sw{position:fixed;width:0;height:0;border-radius:50%;pointer-events:none;z-index:9990;transform:translate(-50%,-50%);animation:swR .9s ease-out forwards;}
@keyframes swR{0%{width:0;height:0;border:2px solid rgba(200,255,0,.9);opacity:1}100%{width:700px;height:700px;border:1px solid rgba(200,255,0,0);opacity:0}}

/* KEYFRAMES */
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.2}}
@keyframes sh{0%,100%{transform:translateY(0)}50%{transform:translateY(10px)}}
@keyframes fadeUp{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:translateY(0)}}
@keyframes glA{0%{clip-path:polygon(0 15%,100% 15%,100% 20%,0 20%);transform:translate(-10px)}50%{clip-path:polygon(0 65%,100% 65%,100% 70%,0 70%);transform:translate(6px)}100%{clip-path:polygon(0 15%,100% 15%,100% 20%,0 20%);transform:translate(0)}}
@keyframes glB{0%{clip-path:polygon(0 80%,100% 80%,100% 86%,0 86%);transform:translate(8px)}50%{clip-path:polygon(0 40%,100% 40%,100% 46%,0 46%);transform:translate(-6px)}100%{clip-path:polygon(0 80%,100% 80%,100% 86%,0 86%);transform:translate(0)}}
.gt{position:relative;display:inline-block;}
.gt::before{content:attr(data-t);position:absolute;inset:0;color:rgba(92,78,232,.8);animation:glA 3.5s linear infinite;animation-play-state:paused;-webkit-background-clip:text;-webkit-text-fill-color:rgba(92,78,232,.8);background-clip:text;}
.gt::after{content:attr(data-t);position:absolute;inset:0;color:rgba(200,255,0,.7);animation:glB 3.5s linear infinite;animation-delay:.18s;animation-play-state:paused;-webkit-background-clip:text;-webkit-text-fill-color:rgba(200,255,0,.7);background-clip:text;}
.gt.gon::before,.gt.gon::after{animation-play-state:running;}

@media(max-width:768px){.gp{padding:24px 20px;border-radius:14px;}.card-title{font-size:20px;}.controls{display:none;}.cs{width:96vw;}}
</style>
"""
with open(p,'a',encoding='utf-8') as f:
    f.write(c)
print('AT-P1 done')
