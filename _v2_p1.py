
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'
open(p,'w',encoding='utf-8').close()

css = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>DATATHON 2026 — Anti-Gravity 3D Experience</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:ital,wght@0,400;0,500;1,400&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
<style>
:root{--a:#c8ff00;--i:#5c4ee8;--w:#f0eee4;--bg:#020305;--m:#2a3050;--a2:#4af7c4;--a3:#ff6b6b;}
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box;}
body{background:var(--bg);color:var(--w);font-family:"Syne",sans-serif;overflow-x:hidden;cursor:none;}
::selection{background:var(--i);color:#fff;}
::-webkit-scrollbar{width:3px;}::-webkit-scrollbar-track{background:var(--bg);}::-webkit-scrollbar-thumb{background:var(--i);border-radius:2px;}
/* CURSOR */
#cx{position:fixed;width:10px;height:10px;background:var(--a);border-radius:50%;pointer-events:none;z-index:9999;transform:translate(-50%,-50%);mix-blend-mode:difference;}
#cr{position:fixed;width:36px;height:36px;border:1.5px solid rgba(200,255,0,.5);border-radius:50%;pointer-events:none;z-index:9998;transform:translate(-50%,-50%);transition:width .2s,height .2s,border-color .2s;}
body.hov #cr{width:52px;height:52px;border-color:rgba(92,78,232,.9);}
body.clk #cx{transform:translate(-50%,-50%) scale(.35);}
/* z-index STACK: canvas:0, content:100, overlays:200, hud:300, topbar:400, cursor:9999 */
#three-canvas{position:fixed;top:0;left:0;width:100%;height:100%;z-index:0;pointer-events:none;}
/* PROGRESS */
#rp{position:fixed;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,var(--i),var(--a),var(--a2));transform-origin:left;transform:scaleX(0);z-index:500;box-shadow:0 0 12px var(--a);}
/* VIGNETTE & SCANLINES — BELOW content panels */
#vig{position:fixed;inset:0;z-index:50;pointer-events:none;background:radial-gradient(ellipse at center,transparent 30%,rgba(0,0,0,.75) 100%);}
#scl{position:fixed;inset:0;z-index:51;pointer-events:none;background:repeating-linear-gradient(0deg,transparent,transparent 2px,rgba(0,0,0,.04) 2px,rgba(0,0,0,.04) 4px);opacity:.5;}
/* LOADER */
#loader{position:fixed;inset:0;z-index:9000;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;transition:opacity 1.2s .1s,visibility 1.2s .1s;}
#loader.gone{opacity:0;visibility:hidden;pointer-events:none;}
.ld-title{font-size:11px;font-family:"DM Mono",monospace;color:var(--a);letter-spacing:5px;text-transform:uppercase;}
.ld-num{font-size:64px;font-weight:800;color:var(--a);font-family:"DM Mono",monospace;line-height:1;text-shadow:0 0 40px rgba(200,255,0,.5);}
.ld-track{width:280px;height:1px;background:rgba(255,255,255,.07);overflow:hidden;}
.ld-fill{height:100%;width:0;background:var(--a);box-shadow:0 0 12px var(--a);transition:width .05s linear;}
.ld-msg{font-family:"DM Mono",monospace;font-size:9px;color:var(--m);letter-spacing:2px;text-transform:uppercase;}
/* TOPBAR */
.topbar{position:fixed;top:0;left:0;right:0;z-index:400;padding:18px 32px;display:flex;justify-content:space-between;align-items:center;pointer-events:none;background:linear-gradient(180deg,rgba(2,3,5,.96) 0%,transparent 100%);}
.tb-logo{font-size:11px;font-weight:800;color:var(--a);letter-spacing:4px;text-transform:uppercase;font-family:"DM Mono",monospace;text-shadow:0 0 20px rgba(200,255,0,.4);}
.tb-r{font-family:"DM Mono",monospace;font-size:9px;color:var(--m);letter-spacing:2px;display:flex;align-items:center;gap:8px;}
.sdot{width:5px;height:5px;border-radius:50%;background:var(--a);animation:pulse 2s infinite;box-shadow:0 0 6px var(--a);}
/* HUD */
.hud{position:fixed;z-index:300;font-family:"DM Mono",monospace;font-size:9px;color:rgba(255,255,255,.13);letter-spacing:1.5px;pointer-events:none;line-height:1.9;text-transform:uppercase;}
.hud.tl{top:64px;left:24px;}.hud.tr{top:64px;right:24px;text-align:right;}
.hud.bl{bottom:56px;left:24px;}.hud.br{bottom:56px;right:24px;text-align:right;}
/* CONTROLS */
.ctrl{position:fixed;bottom:22px;left:50%;transform:translateX(-50%);z-index:300;display:flex;gap:14px;align-items:center;font-family:"DM Mono",monospace;font-size:9px;color:rgba(255,255,255,.18);letter-spacing:1px;pointer-events:none;}
.key{border:1px solid rgba(255,255,255,.14);border-radius:3px;padding:2px 7px;font-size:9px;color:rgba(255,255,255,.28);}
/* CONTENT — z-index 100 (above vignette:50, below topbar:400) */
.cs{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);width:min(880px,94vw);z-index:100;opacity:0;pointer-events:none;will-change:opacity,transform;transition:none;}
/* GLASS PANEL */
.gp{background:rgba(3,4,14,.92);backdrop-filter:blur(32px) saturate(180%);-webkit-backdrop-filter:blur(32px) saturate(180%);border:1px solid rgba(255,255,255,.055);border-top:1px solid rgba(255,255,255,.14);border-radius:20px;padding:48px 56px;position:relative;overflow:hidden;box-shadow:0 0 120px rgba(92,78,232,.15),0 50px 100px rgba(0,0,0,.7),inset 0 1px 0 rgba(255,255,255,.05);}
.gp::before{content:"";position:absolute;inset:0;background:linear-gradient(135deg,rgba(92,78,232,.07) 0%,transparent 55%,rgba(200,255,0,.04) 100%);pointer-events:none;}
.gp::after{content:"";position:absolute;top:0;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,var(--i) 30%,var(--a) 70%,transparent);}
/* HERO */
.hero-gp{background:transparent;backdrop-filter:none;border:none;box-shadow:none;text-align:center;padding:40px;}
.hero-gp::before,.hero-gp::after{display:none;}
.eyebrow{font-family:"DM Mono",monospace;font-size:10px;color:var(--m);letter-spacing:5px;text-transform:uppercase;margin-bottom:22px;}
.badge{display:inline-flex;align-items:center;gap:8px;background:rgba(200,255,0,.07);border:1px solid rgba(200,255,0,.22);color:var(--a);font-family:"DM Mono",monospace;font-size:10px;padding:6px 20px;border-radius:30px;letter-spacing:2px;text-transform:uppercase;margin-bottom:34px;}
.htitle{font-size:clamp(60px,9vw,148px);font-weight:800;line-height:.88;letter-spacing:-4px;background:linear-gradient(140deg,#f0eee4 10%,#c8ff00 50%,#5c4ee8 90%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.hsub{font-family:"DM Mono",monospace;font-size:12px;color:var(--m);letter-spacing:5px;text-transform:uppercase;margin-top:26px;}
.hscroll{display:flex;flex-direction:column;align-items:center;gap:10px;margin-top:46px;color:rgba(255,255,255,.18);font-family:"DM Mono",monospace;font-size:9px;letter-spacing:3px;}
.hscroll-line{width:1px;height:50px;background:linear-gradient(180deg,transparent,var(--a));animation:scrollBob 2s ease-in-out infinite;}
/* CARD INTERNALS */
.ch{display:flex;align-items:center;gap:14px;margin-bottom:20px;}
.cn{font-family:"DM Mono",monospace;font-size:10px;color:var(--m);background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);padding:4px 12px;border-radius:5px;letter-spacing:2px;}
.ct{font-family:"DM Mono",monospace;font-size:10px;padding:4px 14px;border-radius:20px;letter-spacing:1px;font-weight:600;}
.to,.tcl{background:rgba(74,247,196,.08);color:var(--a2);border:1px solid rgba(74,247,196,.22);}
.td{background:rgba(92,78,232,.1);color:#a89fff;border:1px solid rgba(92,78,232,.25);}
.ta{background:rgba(200,255,0,.08);color:var(--a);border:1px solid rgba(200,255,0,.22);}
.tc{background:rgba(255,107,107,.08);color:var(--a3);border:1px solid rgba(255,107,107,.22);}
.ctitle{font-size:26px;font-weight:800;letter-spacing:-.7px;line-height:1.1;margin-bottom:20px;background:linear-gradient(135deg,var(--w),rgba(240,238,228,.65));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.div{height:1px;background:linear-gradient(90deg,rgba(92,78,232,.5),rgba(200,255,0,.3),transparent);margin:16px 0;}
.st{font-family:"Instrument Serif",serif;font-size:17px;line-height:1.9;color:rgba(196,202,226,.9);margin-bottom:16px;}
.st strong{color:var(--a);font-style:italic;}
.st em{color:var(--a3);font-style:normal;font-weight:600;}
.tip{display:flex;gap:12px;background:rgba(200,255,0,.03);border:1px solid rgba(200,255,0,.1);border-radius:10px;padding:14px 16px;margin-top:14px;}
.ti{font-size:14px;flex-shrink:0;}
.tt{font-size:11px;color:#5a6280;line-height:1.75;font-family:"DM Mono",monospace;}
.tt strong{color:var(--a);}
.sg{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:14px;margin:18px 0;}
.sb{background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.07);border-radius:14px;padding:18px 14px;text-align:center;transition:transform .4s cubic-bezier(.34,1.56,.64,1),border-color .3s;}
.sb:hover{transform:translateY(-5px);border-color:rgba(200,255,0,.25);}
.sn{font-family:"DM Mono",monospace;font-size:20px;font-weight:700;color:var(--a);display:block;margin-bottom:4px;text-shadow:0 0 16px rgba(200,255,0,.25);}
.sl{font-size:9px;color:var(--m);letter-spacing:1.5px;text-transform:uppercase;}
.tl{position:relative;padding-left:24px;margin:18px 0;}
.tl::before{content:"";position:absolute;left:7px;top:0;bottom:0;width:1px;background:linear-gradient(180deg,var(--i),var(--a),transparent);}
.ti-i{position:relative;margin-bottom:18px;padding-left:18px;}
.ti-i::before{content:"";position:absolute;left:-17px;top:7px;width:9px;height:9px;border-radius:50%;background:var(--a);border:2px solid var(--bg);box-shadow:0 0 10px rgba(200,255,0,.5);}
.tn{font-size:13px;font-weight:700;margin-bottom:3px;}
.tdesc{font-size:11.5px;color:var(--m);line-height:1.55;}
.stier{margin-bottom:18px;}
.slbl{font-family:"DM Mono",monospace;font-size:9px;letter-spacing:2px;text-transform:uppercase;color:var(--m);margin-bottom:8px;padding-bottom:6px;border-bottom:1px solid rgba(255,255,255,.05);}
.chips{display:flex;flex-wrap:wrap;gap:7px;}
.chip{background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.07);border-radius:7px;padding:5px 12px;font-size:11px;font-weight:600;display:flex;align-items:center;gap:6px;transition:all .3s;}
.chip:hover{border-color:rgba(200,255,0,.3);transform:translateY(-2px);}
.dp{width:5px;height:5px;border-radius:50%;}
.dr{background:var(--a3);}.do{background:#ff9d4d;}.dy{background:#ffd447;}.dg{background:var(--a2);}.dv{background:#a89fff;}
.obj{background:rgba(255,107,107,.04);border:1px solid rgba(255,107,107,.16);border-radius:12px;padding:18px 22px;margin-bottom:13px;transition:transform .3s,border-color .3s;}
.obj:hover{transform:translateX(5px);border-color:rgba(255,107,107,.3);}
.oq{font-size:11px;font-weight:700;color:var(--a3);font-family:"DM Mono",monospace;margin-bottom:9px;letter-spacing:.3px;}
.oa{font-family:"Instrument Serif",serif;font-size:15px;line-height:1.82;color:rgba(196,202,226,.9);}
.oa strong{color:var(--a2);font-style:italic;}
.cta{text-align:center;padding:16px 0;}
.cta-t{font-size:clamp(26px,3.5vw,44px);font-weight:800;letter-spacing:-1.2px;background:linear-gradient(135deg,var(--w),var(--a));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;line-height:1.1;margin-bottom:16px;}
.mbtn{display:inline-flex;align-items:center;gap:10px;background:var(--a);color:var(--bg);font-family:"Syne",sans-serif;font-size:14px;font-weight:800;padding:14px 36px;border-radius:60px;border:none;cursor:none;letter-spacing:.5px;box-shadow:0 0 50px rgba(200,255,0,.35),0 20px 50px rgba(0,0,0,.5);will-change:transform;transition:box-shadow .3s;}
.mbtn:hover{box-shadow:0 0 70px rgba(200,255,0,.55),0 20px 50px rgba(0,0,0,.5);}
.wk{background:rgba(200,255,0,.04);border:1px solid rgba(200,255,0,.13);border-radius:14px;padding:22px 26px;margin-top:18px;}
.wk-t{font-family:"DM Mono",monospace;font-size:10px;color:var(--a);letter-spacing:2px;text-transform:uppercase;margin-bottom:12px;}
.chk{list-style:none;}.chk li{display:flex;gap:10px;padding:8px 0;border-bottom:1px solid rgba(255,255,255,.03);font-size:12px;color:#707898;line-height:1.5;}
.chk li::before{content:"→";color:var(--a);font-weight:700;flex-shrink:0;}
/* SHOCKWAVE */
.sw{position:fixed;width:0;height:0;border-radius:50%;pointer-events:none;z-index:9990;transform:translate(-50%,-50%);animation:swR .9s ease-out forwards;}
@keyframes swR{0%{width:0;height:0;border:2px solid rgba(200,255,0,.9);opacity:1}100%{width:800px;height:800px;border:1px solid rgba(200,255,0,0);opacity:0}}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.2}}
@keyframes scrollBob{0%,100%{transform:translateY(0)}50%{transform:translateY(10px)}}
@media(max-width:768px){.gp{padding:24px 20px;}.ctitle{font-size:20px;}.ctrl{display:none;}.cs{width:95vw;}}
</style>
"""
with open(p,'a',encoding='utf-8') as f:
    f.write(css)
print('CSS done')
