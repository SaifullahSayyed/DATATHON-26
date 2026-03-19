
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'

# ---- SHADER STRINGS ----
PP_VERT = """varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position,1.0);}"""

PP_FRAG = """
uniform sampler2D tD;uniform float uT;uniform vec2 uR;uniform float uSp;
varying vec2 vUv;
float rng(vec2 s){return fract(sin(dot(s,vec2(12.9898,78.233)))*43758.5453);}
void main(){
  vec2 uv=vUv;vec2 c=uv-.5;
  float ca=.002+uSp*.007;vec2 d=normalize(c+.001)*length(c);
  vec4 r=texture2D(tD,uv+d*ca*1.6);vec4 g=texture2D(tD,uv+d*ca*.5);vec4 b=texture2D(tD,uv-d*ca);
  vec4 col=vec4(r.r,g.g,b.b,1.);
  for(int i=1;i<=6;i++){float s=float(i)*.005;
    vec4 s1=max(texture2D(tD,uv+vec2(s,0.))-vec4(.3),vec4(0.));
    vec4 s2=max(texture2D(tD,uv-vec2(s,0.))-vec4(.3),vec4(0.));
    vec4 s3=max(texture2D(tD,uv+vec2(0.,s))-vec4(.3),vec4(0.));
    vec4 s4=max(texture2D(tD,uv-vec2(0.,s))-vec4(.3),vec4(0.));
    col+=(s1+s2+s3+s4)*.09/float(i);}
  if(uSp>.15){float bl=uSp*.014;
    for(int i=1;i<=6;i++){float st=float(i)*bl;
      col+=texture2D(tD,uv+vec2(0.,st))*.1/float(i);
      col+=texture2D(tD,uv-vec2(0.,st))*.1/float(i);}}
  col.rgb+=rng(uv+uT*.3)*.04-.018;
  col.rgb-=abs(sin(uv.y*uR.y*.75))*.025;
  float vig=1.-dot(c*1.4,c*1.4);col.rgb*=max(0.,vig*.75+.28);
  gl_FragColor=vec4(col.rgb,1.);}"""

P_VERT = """
attribute float aSize;attribute vec3 aColor;varying vec3 vC;varying float vA;
void main(){vC=aColor;vec4 mv=modelViewMatrix*vec4(position,1.);
  gl_PointSize=clamp(aSize*(220./-mv.z),1.,12.);
  gl_Position=projectionMatrix*mv;vA=clamp(1.-(-mv.z-5.)/160.,0.,1.);}"""

P_FRAG = """
varying vec3 vC;varying float vA;
void main(){vec2 uv=gl_PointCoord-.5;float r=length(uv);if(r>.5)discard;
  float g=pow(1.-r*2.,2.);gl_FragColor=vec4(vC,vA*g*.9);}"""

H_VERT = """varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}"""

H_FRAG = """
uniform float uT;uniform vec3 uC;varying vec2 vUv;
float rng(vec2 s){return fract(sin(dot(s,vec2(12.9898,78.233)))*43758.5453);}
void main(){float bw=.04;float bx=min(vUv.x,1.-vUv.x)/bw;float by=min(vUv.y,1.-vUv.y)/bw;
  float bg=1.-pow(clamp(min(bx,by),0.,1.),.35);
  float sc=pow(sin(vUv.y*80.+uT*5.)*.5+.5,3.)*.22;
  float sw=max(0.,sin((vUv.x-vUv.y)*9.-uT*3.5))*.18;
  float ls=step(.97,fract(vUv.y*14.+uT*.4))*.55;
  float cx=max(step(.97,vUv.x),step(.97,1.-vUv.x));
  float cy=max(step(.96,vUv.y),step(.96,1.-vUv.y));
  vec3 c=uC*(.35+sw*2.5)+bg*uC*2.8;c+=ls*vec3(1.,1.,.5)*.6;c+=cx*cy*vec3(1.,1.,.3)*2.;
  float a=bg*.8+sc+sw+ls*.35;gl_FragColor=vec4(c,clamp(a,0.,.95));}"""

js = r"""
<script>
// ====== SPRING & LERP ======
function spr(c,t,v,k=.1,d=.75){const f=(t-c)*k;v=(v+f)*d;return{val:c+v,vel:v};}
function lerp(a,b,t){return a+(b-a)*t;}

// ====== LOADER SIMULATION ======
let ldPct=0;
const ldFill=document.getElementById('ld-fill');
const ldPctEl=document.getElementById('ld-pct');
const ldStatus=document.getElementById('ld-status');
const statuses=['Building 3D environment...','Loading particle engine...','Compiling shaders...','Generating corridor geometry...','Calibrating post-processing...','Activating anti-gravity field...'];
function tickLoader(){
  ldPct=Math.min(100,ldPct+(Math.random()*3+1));
  ldFill.style.width=ldPct+'%';
  ldPctEl.textContent=Math.floor(ldPct);
  ldStatus.textContent=statuses[Math.floor(ldPct/17)]||statuses[5];
  if(ldPct<100) requestAnimationFrame(tickLoader);
  else setTimeout(()=>{document.getElementById('loader').classList.add('gone');initGlitch();},600);
}
requestAnimationFrame(tickLoader);

function initGlitch(){
  document.querySelectorAll('.gt').forEach(el=>{
    el.classList.add('gon');
    setTimeout(()=>el.classList.remove('gon'),3000);
  });
}

// ====== CURSOR ======
const cxEl=document.getElementById('cx'),crEl=document.getElementById('cr');
let cxX=innerWidth/2,cxY=innerHeight/2,crX=innerWidth/2,crY=innerHeight/2;
let cxVx=0,cxVy=0,crVx=0,crVy=0;
const mouse={x:innerWidth/2,y:innerHeight/2};
document.addEventListener('mousemove',e=>{mouse.x=e.clientX;mouse.y=e.clientY;});
document.addEventListener('mousedown',()=>document.body.classList.add('clk'));
document.addEventListener('mouseup',()=>document.body.classList.remove('clk'));
document.querySelectorAll('.chip,.sb,.mag-btn,.obj').forEach(el=>{
  el.addEventListener('mouseenter',()=>document.body.classList.add('hov'));
  el.addEventListener('mouseleave',()=>document.body.classList.remove('hov'));
});

// ====== THREE.JS SETUP ======
const canvas=document.getElementById('three-canvas');
const renderer=new THREE.WebGLRenderer({canvas,antialias:true,alpha:false,powerPreference:'high-performance'});
renderer.setSize(innerWidth,innerHeight);
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.15;
renderer.outputEncoding=THREE.sRGBEncoding||THREE.LinearSRGBColorSpace;

const scene=new THREE.Scene();
scene.background=new THREE.Color(0x020305);
scene.fog=new THREE.FogExp2(0x020305,.0065);

const camera=new THREE.PerspectiveCamera(68,innerWidth/innerHeight,.1,500);
camera.position.set(0,3.5,4);

// ====== POST-PROCESSING ======
const RT=new THREE.WebGLRenderTarget(innerWidth,innerHeight,{minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,format:THREE.RGBAFormat,type:THREE.HalfFloatType});
const ppScene=new THREE.Scene();
const ppCam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const ppMat=new THREE.ShaderMaterial({
  uniforms:{tD:{value:RT.texture},uT:{value:0},uR:{value:new THREE.Vector2(innerWidth,innerHeight)},uSp:{value:0}},
  vertexShader:PP_VERT_PLACEHOLDER,
  fragmentShader:PP_FRAG_PLACEHOLDER
});
const ppMesh=new THREE.Mesh(new THREE.PlaneGeometry(2,2),ppMat);
ppScene.add(ppMesh);

// ====== SCENE GEOMETRY ======
// Floor
const floorG=new THREE.PlaneGeometry(40,720,1,1);floorG.rotateX(-Math.PI/2);
const floorM=new THREE.MeshStandardMaterial({color:0x030410,metalness:.9,roughness:.12});
const floor=new THREE.Mesh(floorG,floorM);floor.receiveShadow=true;scene.add(floor);
// Grid
const grid=new THREE.GridHelper(720,230,0x0f1330,0x080a1c);grid.position.y=.01;scene.add(grid);
// Walls
function wall(x,ry){const g=new THREE.PlaneGeometry(720,30);const m=new THREE.MeshStandardMaterial({color:0x040510,metalness:.4,roughness:.85});const w=new THREE.Mesh(g,m);w.position.set(x,8,-356);w.rotation.y=ry;scene.add(w);}
wall(-17,Math.PI/2);wall(17,-Math.PI/2);
// Ceiling strip
const cg=new THREE.PlaneGeometry(10,720);cg.rotateX(Math.PI/2);const ceil=new THREE.Mesh(cg,new THREE.MeshStandardMaterial({color:0x030410}));ceil.position.set(0,21,-356);scene.add(ceil);

// ====== STATIONS ======
const NS=8,DEPTH=90;
const COLS=[0xc8ff00,0x5c4ee8,0x4af7c4,0x5c4ee8,0xc8ff00,0x4af7c4,0xff6b6b,0xc8ff00];
const holoMeshes=[],stationLights=[];
for(let i=0;i<NS;i++){
  const z=-i*DEPTH,col=COLS[i],C=new THREE.Color(col);
  // Station light
  const sl=new THREE.PointLight(col,i===0?100:60,80);sl.position.set(0,15,z);scene.add(sl);stationLights.push(sl);
  // Fill light
  const fl2=new THREE.PointLight(col,20,45);fl2.position.set(0,1,z);scene.add(fl2);
  // Floor line
  const lp=[new THREE.Vector3(-17,.02,z),new THREE.Vector3(17,.02,z)];
  const lg=new THREE.BufferGeometry().setFromPoints(lp);
  scene.add(new THREE.Line(lg,new THREE.LineBasicMaterial({color:col,transparent:true,opacity:.3})));
  if(i>0){
    // Holographic panel (left wall)
    const hg=new THREE.PlaneGeometry(18,11);
    const hm=new THREE.ShaderMaterial({uniforms:{uT:{value:0},uC:{value:C.clone()}},vertexShader:H_VERT_PLACEHOLDER,fragmentShader:H_FRAG_PLACEHOLDER,transparent:true,side:THREE.DoubleSide,depthWrite:false,blending:THREE.AdditiveBlending});
    const hMesh=new THREE.Mesh(hg,hm);hMesh.position.set(-14.82,8,z);hMesh.rotation.y=Math.PI/2;scene.add(hMesh);holoMeshes.push(hMesh);
    // Frame border
    const fg=new THREE.BoxGeometry(18.4,11.4,.1);
    const fm=new THREE.MeshStandardMaterial({color:0x080a18,emissive:C.clone().multiplyScalar(.6),emissiveIntensity:.5,metalness:.95,roughness:.1});
    const fr=new THREE.Mesh(fg,fm);fr.position.set(-14.92,8,z);fr.rotation.y=Math.PI/2;scene.add(fr);
    // Small mirror right
    const sr=new THREE.Mesh(new THREE.BoxGeometry(6,4,.08),new THREE.MeshStandardMaterial({color:0x060812,emissive:C.clone(),emissiveIntensity:.25,metalness:.9,roughness:.2}));
    sr.position.set(14.87,8,z);sr.rotation.y=-Math.PI/2;scene.add(sr);
    // Wireframe icosahedron orb
    const og=new THREE.IcosahedronGeometry(2.2,1);
    const om=new THREE.MeshBasicMaterial({color:col,wireframe:true,transparent:true,opacity:.25});
    const orb=new THREE.Mesh(og,om);orb.position.set(10,8,z);scene.add(orb);
    // Pillar accents
    [-16,16].forEach(x=>{
      const pg=new THREE.BoxGeometry(.35,22,.35);
      const pm=new THREE.MeshStandardMaterial({color:0x06081a,emissive:C.clone(),emissiveIntensity:.1,metalness:.85,roughness:.25});
      scene.add(Object.assign(new THREE.Mesh(pg,pm),{position:new THREE.Vector3(x,0,z)}));
    });
  }
  // DNA Helix segment to next station
  if(i<NS-1){
    const steps=80,nexZ=-(i+1)*DEPTH,pts1=[],pts2=[];
    for(let s=0;s<=steps;s++){const t=s/steps,zp=z+(nexZ-z)*t,a=t*Math.PI*4;
      pts1.push(new THREE.Vector3(Math.cos(a)*2.5,3.5+Math.sin(a*.5)*.8,zp));
      pts2.push(new THREE.Vector3(Math.cos(a+Math.PI)*2.5,3.5+Math.sin(a*.5+Math.PI)*.8,zp));
    }
    const lm1=new THREE.LineBasicMaterial({color:col,transparent:true,opacity:.3});
    const lm2=new THREE.LineBasicMaterial({color:COLS[Math.min(i+1,NS-1)],transparent:true,opacity:.3});
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts1),lm1));
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts2),lm2));
    // Cross strands
    for(let s=0;s<=16;s++){const t=s/16,zp=z+(nexZ-z)*t,a=t*Math.PI*4;
      const cpts=[new THREE.Vector3(Math.cos(a)*2.5,3.5,zp),new THREE.Vector3(Math.cos(a+Math.PI)*2.5,3.5,zp)];
      scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(cpts),new THREE.LineBasicMaterial({color:0xc8ff00,transparent:true,opacity:.12})));
    }
  }
}

// ====== GLOW PARTICLE SYSTEM ======
const PC=8000;
const pPos=new Float32Array(PC*3),pCol=new Float32Array(PC*3),pSz=new Float32Array(PC),pSpd=new Float32Array(PC);
const palette=[new THREE.Color(0x5c4ee8),new THREE.Color(0xc8ff00),new THREE.Color(0x4af7c4),new THREE.Color(0x0a0c22)];
for(let i=0;i<PC;i++){
  pPos[i*3]=(Math.random()-.5)*36;pPos[i*3+1]=Math.random()*22;pPos[i*3+2]=-Math.random()*NS*DEPTH;
  const c=palette[Math.floor(Math.random()*palette.length)];
  pCol[i*3]=c.r;pCol[i*3+1]=c.g;pCol[i*3+2]=c.b;
  pSz[i]=Math.random()*3+.5;pSpd[i]=.0005+Math.random()*0.002;
}
const pGeo=new THREE.BufferGeometry();
pGeo.setAttribute('position',new THREE.BufferAttribute(pPos,3));
pGeo.setAttribute('aColor',new THREE.BufferAttribute(pCol,3));
pGeo.setAttribute('aSize',new THREE.BufferAttribute(pSz,1));
const pMat=new THREE.ShaderMaterial({vertexShader:P_VERT_PLACEHOLDER,fragmentShader:P_FRAG_PLACEHOLDER,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending});
scene.add(new THREE.Points(pGeo,pMat));

// ====== LIGHTS ======
scene.add(new THREE.AmbientLight(0x08091c,3));
scene.add(new THREE.HemisphereLight(0x0a0c28,0x000000,2));

// ====== CAMERA CONTROL ======
let scrollProg=0,camZ=4,targetCamZ=4,lastScroll=0,scrollSpeed=0,currentSec=0;

function updateSecs(){
  const prog=scrollProg*(NS-1);
  currentSec=Math.min(7,Math.round(prog));
  document.getElementById('sc-cur').textContent=currentSec;
  document.getElementById('sc-disp').textContent=currentSec;
  document.querySelectorAll('.cs').forEach((el,i)=>{
    const diff=prog-i,abs=Math.abs(diff),op=Math.max(0,1-abs*1.9),ty=diff*-55,sc=.9+op*.1;
    el.style.opacity=op;
    el.style.transform=`translate(-50%,-50%) translateY(${ty}px) scale(${sc})`;
    el.style.pointerEvents=op>.45?'all':'none';
  });
  document.getElementById('rp').style.transform=`scaleX(${scrollProg})`;
}
window.addEventListener('scroll',()=>{
  const ms=document.body.scrollHeight-innerHeight;
  scrollProg=ms>0?Math.min(1,scrollY/ms):0;
  scrollSpeed=Math.abs(scrollY-lastScroll)/innerHeight;
  lastScroll=scrollY;
  targetCamZ=4-scrollProg*(NS-1)*DEPTH*.97;
  updateSecs();
},{passive:true});
document.addEventListener('keydown',e=>{
  const s=innerHeight*.85;
  if(e.key==='ArrowDown'||e.key==='s'||e.key==='S') scrollBy({top:s,behavior:'smooth'});
  if(e.key==='ArrowUp'||e.key==='w'||e.key==='W') scrollBy({top:-s,behavior:'smooth'});
});

// ====== CLICK SHOCKWAVE ======
document.addEventListener('click',e=>{
  const d=document.createElement('div');d.className='sw';d.style.cssText=`left:${e.clientX}px;top:${e.clientY}px;`;document.body.appendChild(d);setTimeout(()=>d.remove(),1000);
});

// ====== MAGNETIC BUTTON ======
const mbtn=document.getElementById('mag-btn');if(mbtn){let bx=0,by=0,bvx=0,bvy=0;mbtn.addEventListener('mousemove',e=>{const r=mbtn.getBoundingClientRect();const dx=(e.clientX-r.left-r.width/2)*.3,dy=(e.clientY-r.top-r.height/2)*.3;const s1=spr(bx,dx,bvx,.12,.7);bx=s1.val;bvx=s1.vel;const s2=spr(by,dy,bvy,.12,.7);by=s2.val;bvy=s2.vel;mbtn.style.transform=`translate(${bx}px,${by}px)`;});mbtn.addEventListener('mouseleave',()=>{bx=0;by=0;bvx=0;bvy=0;mbtn.style.transform='';});}

// ====== ANIMATION LOOP ======
const clock=new THREE.Clock();let speedVal=0;
function animate(){
  requestAnimationFrame(animate);
  const t=clock.getElapsedTime();

  // Cursor spring
  const sx=spr(cxX,mouse.x,cxVx,.16,.72);cxX=sx.val;cxVx=sx.vel;
  const sy=spr(cxY,mouse.y,cxVy,.16,.72);cxY=sy.val;cxVy=sy.vel;
  const rx=spr(crX,mouse.x,crVx,.07,.78);crX=rx.val;crVx=rx.vel;
  const ry=spr(crY,mouse.y,crVy,.07,.78);crY=ry.val;crVy=ry.vel;
  cxEl.style.left=cxX+'px';cxEl.style.top=cxY+'px';
  crEl.style.left=crX+'px';crEl.style.top=crY+'px';

  // Camera
  camZ+=(targetCamZ-camZ)*.055;
  const tx=(mouse.x/innerWidth-.5)*2.8;const ty=3.5+(mouse.y/innerHeight-.5)*-2;
  camera.position.x+=(tx-camera.position.x)*.04;
  camera.position.y+=(ty-camera.position.y)*.04;
  camera.position.z=camZ;
  camera.lookAt(camera.position.x*.25,camera.position.y*.6+1.5,camera.position.z-28);

  // Speed decay
  speedVal=lerp(speedVal,scrollSpeed*6,.1);
  scrollSpeed*=.85;

  // Holo panels
  holoMeshes.forEach(m=>{if(m.material.uniforms)m.material.uniforms.uT.value=t;});

  // Station light pulse
  stationLights.forEach((l,i)=>{l.intensity=60+Math.sin(t*1.3+i*.9)*18;});

  // Orb rotation — find all icosahedra
  scene.children.forEach(c=>{if(c.isMesh&&c.material&&c.material.wireframe&&c.position.x>5){c.rotation.x=t*.15;c.rotation.y=t*.22;}});

  // Particle drift
  const pa=pGeo.attributes.position.array;
  for(let i=0;i<PC;i++){pa[i*3+1]+=pSpd[i];if(pa[i*3+1]>22)pa[i*3+1]=0;}
  pGeo.attributes.position.needsUpdate=true;

  // HUD updates
  if(t%0.1<0.016){document.getElementById('hud-camz').textContent=camZ.toFixed(1);document.getElementById('hud-speed').textContent=(speedVal*.1).toFixed(2);}

  // Post-processing uniforms
  ppMat.uniforms.uT.value=t;
  ppMat.uniforms.uSp.value=Math.min(1,speedVal);

  // Render
  renderer.setRenderTarget(RT);renderer.render(scene,camera);
  renderer.setRenderTarget(null);renderer.render(ppScene,ppCam);
}

// ====== RESIZE ======
window.addEventListener('resize',()=>{
  renderer.setSize(innerWidth,innerHeight);
  RT.setSize(innerWidth,innerHeight);
  camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();
  ppMat.uniforms.uR.value.set(innerWidth,innerHeight);
});

animate();updateSecs();
</script>
</body>
</html>
"""

# Substitute shader placeholders with actual shader code
js = js.replace('PP_VERT_PLACEHOLDER', repr(PP_VERT))
js = js.replace('PP_FRAG_PLACEHOLDER', repr(PP_FRAG))
js = js.replace('P_VERT_PLACEHOLDER', repr(P_VERT))
js = js.replace('P_FRAG_PLACEHOLDER', repr(P_FRAG))
js = js.replace('H_VERT_PLACEHOLDER', repr(H_VERT))
js = js.replace('H_FRAG_PLACEHOLDER', repr(H_FRAG))

with open(p,'a',encoding='utf-8') as f:
    f.write(js)
print('AT-P3 done. Full site complete.')
