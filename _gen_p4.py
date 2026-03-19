
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'
c = r"""
<script>
// ============ SPRING PHYSICS ============
function spring(curr,target,vel,k=0.08,d=0.75){
  const f=(target-curr)*k;
  vel=(vel+f)*d;
  return{val:curr+vel,vel};
}
function lerp(a,b,t){return a+(b-a)*t;}

// ============ GLOBAL STATE ============
const mouse={x:innerWidth/2,y:innerHeight/2,px:innerWidth/2,py:innerHeight/2};
let dotX=innerWidth/2,dotY=innerHeight/2,dotVX=0,dotVY=0;
let ringX=innerWidth/2,ringY=innerHeight/2,ringVX=0,ringVY=0;
let scrollY=0,lastScrollY=0,scrollVel=0;
const dot=document.getElementById('cursor-dot');
const ring=document.getElementById('cursor-ring');

document.addEventListener('mousemove',e=>{
  mouse.px=mouse.x; mouse.py=mouse.y;
  mouse.x=e.clientX; mouse.y=e.clientY;
});
document.addEventListener('mousedown',()=>document.body.classList.add('clicking'));
document.addEventListener('mouseup',()=>document.body.classList.remove('clicking'));
document.querySelectorAll('a,button,.nav-item,.speech-card-header,.howto-card,.expand-btn,.sponsor-chip').forEach(el=>{
  el.addEventListener('mouseenter',()=>document.body.classList.add('hovering'));
  el.addEventListener('mouseleave',()=>document.body.classList.remove('hovering'));
});

// ============ CANVAS PARTICLE SYSTEM ============
const canvas=document.getElementById('bg-canvas');
const ctx=canvas.getContext('2d');
canvas.width=innerWidth; canvas.height=innerHeight;
window.addEventListener('resize',()=>{canvas.width=innerWidth;canvas.height=innerHeight;initStars();});

// Stars
let stars=[];
function initStars(){
  stars=[];
  const n=Math.min(1200,innerWidth*innerHeight/1200);
  for(let i=0;i<n;i++){
    stars.push({
      x:Math.random()*canvas.width,
      y:Math.random()*canvas.height,
      r:Math.random()*1.5+.2,
      alpha:Math.random()*.7+.1,
      speed:Math.random()*.015+.005,
      phase:Math.random()*Math.PI*2,
      px:Math.random()*canvas.width,
      py:Math.random()*canvas.height
    });
  }
}
initStars();

// Cursor particles
const PCOUNT=70;
const parts=Array.from({length:PCOUNT},()=>({
  x:innerWidth/2,y:innerHeight/2,vx:0,vy:0,
  size:Math.random()*3+.5,
  alpha:0,life:0,maxLife:20+Math.random()*40,
  hue:Math.random()>0.5?200:80
}));
let pIdx=0,frameCount=0;

function spawnParticle(){
  const p=parts[pIdx%PCOUNT];
  pIdx++;
  p.x=mouse.x; p.y=mouse.y;
  p.vx=(Math.random()-.5)*2+(mouse.x-mouse.px)*.3;
  p.vy=(Math.random()-.5)*2+(mouse.y-mouse.py)*.3;
  p.alpha=1; p.life=0;
  p.maxLife=25+Math.random()*30;
  p.size=Math.random()*3+.5;
  p.hue=Math.random()>0.6?80:200; // lime or indigo
}

// ============ NAV PHYSICS ============
const navItems=document.querySelectorAll('.nav-item');
const navPhysics=[...navItems].map(()=>({ox:0,oy:0,vx:0,vy:0,fx:0,fy:0}));
navItems.forEach((item,i)=>{
  const ph=navPhysics[i];
  // Sinusoidal drift unique per element
  ph.freq=0.0008+Math.random()*0.0006;
  ph.amp=1.5+Math.random()*2;
  ph.phase=Math.random()*Math.PI*2;
  ph.phase2=Math.random()*Math.PI*2;
});

// ============ FLOAT ELEMENTS ============
const floatEls=document.querySelectorAll('.data-stat,.speech-card,.objection-box,.phase-item');
const floatPhysics=[...floatEls].map(()=>({
  vy:0,freq:0.0006+Math.random()*0.0008,amp:2+Math.random()*4,phase:Math.random()*Math.PI*2
}));
let shockwaves=[];

// ============ CLICK SHOCKWAVE ============
document.addEventListener('click',e=>{
  if(e.target.closest('[data-toggle]')||e.target.id==='expand-btn') return;
  shockwaves.push({x:e.clientX,y:e.clientY,t:0,maxT:60});
  const s=document.createElement('div');
  s.className='shockwave'; s.style.cssText=`left:${e.clientX}px;top:${e.clientY}px`;
  document.body.appendChild(s);
  const s2=document.createElement('div');
  s2.className='shockwave shockwave2'; s2.style.cssText=`left:${e.clientX}px;top:${e.clientY}px`;
  document.body.appendChild(s2);
  setTimeout(()=>{s.remove();s2.remove();},900);
});

// ============ CARD TOGGLES ============
document.querySelectorAll('[data-toggle]').forEach(header=>{
  header.addEventListener('click',()=>{
    const card=header.closest('.speech-card');
    card.classList.toggle('open');
  });
});

// ============ EXPAND ALL ============
document.getElementById('expand-btn').addEventListener('click',()=>{
  document.querySelectorAll('.speech-card').forEach(c=>c.classList.add('open'));
});

// ============ NAV CLICKS ============
navItems.forEach(item=>{
  item.addEventListener('click',()=>{
    const id=item.dataset.target;
    const el=document.getElementById(id);
    if(el) el.scrollIntoView({behavior:'smooth',block:'start'});
  });
});

// ============ 3D TILT CARDS ============
document.querySelectorAll('.howto-card,.speech-card').forEach(card=>{
  card.addEventListener('mousemove',e=>{
    const r=card.getBoundingClientRect();
    const cx=r.left+r.width/2,cy=r.top+r.height/2;
    const dx=(e.clientX-cx)/r.width*2,dy=(e.clientY-cy)/r.height*2;
    card.style.transform=`perspective(800px) rotateX(${-dy*6}deg) rotateY(${dx*6}deg) translateY(-3px)`;
  });
  card.addEventListener('mouseleave',()=>{
    card.style.transform='perspective(800px) rotateX(0) rotateY(0) translateY(0)';
  });
});

// ============ READING PROGRESS ============
const prog=document.getElementById('reading-progress');
window.addEventListener('scroll',()=>{ scrollY=window.scrollY; });

// Nav active state
function updateNav(){
  const ids=['intro','overview','phases','money','sponsors','objections','closing'];
  let current='intro';
  ids.forEach(id=>{
    const el=document.getElementById(id);
    if(el&&window.scrollY>=el.offsetTop-120) current=id;
  });
  navItems.forEach(item=>{
    item.classList.toggle('active',item.dataset.target===current);
  });
}
window.addEventListener('scroll',()=>{
  const docH=document.body.scrollHeight-innerHeight;
  prog.style.transform=`scaleX(${Math.min(1,window.scrollY/docH)})`;
  updateNav();
},{ passive:true });

// ============ INTERSECTION OBSERVER (reveal) ============
const io=new IntersectionObserver(entries=>{
  entries.forEach(e=>{
    if(e.isIntersecting){
      e.target.style.animation='fadeUp .6s ease forwards';
      io.unobserve(e.target);
    }
  });
},{threshold:0.1});
document.querySelectorAll('.section').forEach(s=>{
  s.style.opacity='0';
  io.observe(s);
});

// ============ GSAP HERO SETUP ============
if(typeof gsap!=='undefined'){
  gsap.registerPlugin(ScrollTrigger);
  const title=document.getElementById('hero-title');
  const html=title.innerHTML;
  // Split letters for animation, preserve <br> and <em>
  const wrap=title;
  gsap.from(wrap,{duration:1.2,opacity:0,y:60,ease:'elastic.out(1,0.6)',delay:.3});
  // Animate badge
  gsap.from('.badge',{duration:.8,opacity:0,scale:.8,ease:'back.out(2)',delay:.1});
  // Animate howto cards
  gsap.from('.howto-card',{duration:.8,opacity:0,y:40,stagger:.15,ease:'back.out(1.7)',delay:.6});
  // Sidebar
  gsap.from('.nav-item',{duration:.6,x:-30,opacity:0,stagger:.08,ease:'power3.out',delay:.4});
  // Sidebar logo
  gsap.from('.sidebar-logo',{duration:.7,x:-40,opacity:0,ease:'power3.out',delay:.2});
  // ScrollTrigger for sections
  document.querySelectorAll('.speech-card').forEach((card)=>{
    gsap.from(card,{scrollTrigger:{trigger:card,start:'top 88%'},
      duration:.7,y:30,opacity:0,ease:'power3.out'});
  });
  document.querySelectorAll('.data-stat').forEach((stat,i)=>{
    gsap.from(stat,{scrollTrigger:{trigger:stat,start:'top 90%'},
      duration:.5,scale:.9,opacity:0,delay:i*.06,ease:'back.out(2)'});
  });
}

// ============ MAIN RAF LOOP ============
function tick(t){
  requestAnimationFrame(tick);
  frameCount++;

  // --- CURSOR ---
  const sp=spring(dotX,mouse.x,dotVX,.18,.72);
  dotX=sp.val; dotVX=sp.vel;
  const sp2=spring(dotY,mouse.y,dotVY,.18,.72);
  dotY=sp2.val; dotVY=sp2.vel;
  dot.style.left=dotX+'px'; dot.style.top=dotY+'px';

  const rsp=spring(ringX,mouse.x,ringVX,.07,.78);
  ringX=rsp.val; ringVX=rsp.vel;
  const rsp2=spring(ringY,mouse.y,ringVY,.07,.78);
  ringY=rsp2.val; ringVY=rsp2.vel;
  ring.style.left=ringX+'px'; ring.style.top=ringY+'px';

  // --- NAV ITEM PHYSICS ---
  navItems.forEach((item,i)=>{
    const ph=navPhysics[i];
    const rect=item.getBoundingClientRect();
    const cx=rect.left+rect.width/2,cy=rect.top+rect.height/2;
    const dx=mouse.x-cx,dy=mouse.y-cy;
    const dist=Math.sqrt(dx*dx+dy*dy);
    const drift=Math.sin(t*ph.freq+ph.phase)*ph.amp;
    let tx=0,ty=drift;
    if(dist<120){
      const force=(1-dist/120)*8;
      tx+=dx/dist*force; ty+=dy/dist*force;
    }
    const sx=spring(ph.fx,tx,ph.vx,.09,.76);
    ph.fx=sx.val; ph.vx=sx.vel;
    const sy=spring(ph.fy,ty,ph.vy,.09,.76);
    ph.fy=sy.val; ph.vy=sy.vel;
    item.style.transform=`translate(${ph.fx}px,${ph.fy}px)`;
  });

  // --- CANVAS CLEAR ---
  ctx.clearRect(0,0,canvas.width,canvas.height);

  // --- NEBULA GRADIENT BG ---
  if(frameCount%2===0){
    const g=ctx.createRadialGradient(mouse.x,mouse.y,0,mouse.x,mouse.y,Math.max(canvas.width,canvas.height)*.7);
    g.addColorStop(0,'rgba(92,78,232,.03)');
    g.addColorStop(.4,'rgba(200,255,0,.01)');
    g.addColorStop(1,'transparent');
    ctx.fillStyle=g;
    ctx.fillRect(0,0,canvas.width,canvas.height);
  }

  // --- STARS ---
  stars.forEach(s=>{
    const tw=Math.sin(t*s.speed+s.phase)*.5+.5;
    const alpha=s.alpha*(0.4+tw*.6);
    // Subtle parallax to mouse
    const px=s.x+(mouse.x-innerWidth/2)*0.008;
    const py=s.y+(mouse.y-innerHeight/2)*0.008;
    ctx.beginPath();
    ctx.arc(px,py,s.r,0,Math.PI*2);
    // Color: mostly white, sometimes tinted
    if(s.r>1){ctx.fillStyle=`rgba(200,210,255,${alpha})`;}
    else{ctx.fillStyle=`rgba(255,255,255,${alpha})`;}
    ctx.fill();
  });

  // --- CURSOR PARTICLES ---
  if(frameCount%2===0) spawnParticle();
  parts.forEach(p=>{
    if(p.alpha<=0) return;
    p.life++;
    const progress=p.life/p.maxLife;
    p.alpha=1-progress;
    p.size=Math.max(0,p.size-0.05);
    p.vx*=0.96; p.vy*=0.96;
    p.vy-=.02; // float up
    p.x+=p.vx; p.y+=p.vy;
    ctx.beginPath();
    ctx.arc(p.x,p.y,p.size,0,Math.PI*2);
    const col=p.hue===80?`rgba(200,255,0,${p.alpha*.7})`:`rgba(92,78,232,${p.alpha*.7})`;
    ctx.fillStyle=col;
    ctx.fill();
  });

  // --- FLOAT ELEMENTS ---
  floatEls.forEach((el,i)=>{
    const ph=floatPhysics[i];
    const dy=Math.sin(t*ph.freq+ph.phase)*ph.amp;
    el.style.transform=`translateY(${dy}px)`;
  });

  // --- SCROLL VEL ---
  scrollVel=lerp(scrollVel,(scrollY-lastScrollY)*.3,.2);
  lastScrollY=scrollY;
}
requestAnimationFrame(tick);

// ============ COUNTER SPRING ANIMATION ============
function animateCounter(el,target,prefix='',suffix=''){
  let val=0,vel=0;
  function step(){
    const s=spring(val,target,vel,.04,.82);
    val=s.val; vel=s.vel;
    el.textContent=prefix+Math.round(val).toLocaleString()+suffix;
    if(Math.abs(target-val)>.5||Math.abs(vel)>.5) requestAnimationFrame(step);
    else el.textContent=prefix+target.toLocaleString()+suffix;
  }
  step();
}
const cio=new IntersectionObserver(entries=>{
  entries.forEach(e=>{
    if(!e.isIntersecting) return;
    const el=e.target;
    const target=parseInt(el.dataset.count||'0');
    if(!isNaN(target)&&target>0) animateCounter(el,target);
    cio.unobserve(el);
  });
},{threshold:.5});
document.querySelectorAll('[data-count]').forEach(el=>cio.observe(el));

// ============ MAGNETIC EXPAND BTN ============
const btn=document.getElementById('expand-btn');
if(btn){
  let bvx=0,bvy=0,bx=0,by=0;
  btn.addEventListener('mousemove',e=>{
    const r=btn.getBoundingClientRect();
    const cx=r.left+r.width/2,cy=r.top+r.height/2;
    const dx=(e.clientX-cx)*.25,dy=(e.clientY-cy)*.25;
    const sb=spring(bx,dx,bvx,.12,.7);
    bx=sb.val; bvx=sb.vel;
    const sb2=spring(by,dy,bvy,.12,.7);
    by=sb2.val; bvy=sb2.vel;
    btn.style.transform=`translate(${bx}px,${by}px)`;
  });
  btn.addEventListener('mouseleave',()=>{
    bx=0;by=0;bvx=0;bvy=0;
    btn.style.transform='';
  });
}
</script>
</body>
</html>
"""
with open(p,'a',encoding='utf-8') as f:
    f.write(c)
print('Part4 written')
