
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'

js = r"""
<script>
// ======= LOADER =======
const msgs=['Building 3D environment...','Generating corridor geometry...','Placing 8,000 particles...','Calibrating DNA helix...','Activating scene lighting...','Anti-gravity field online...'];
let pct=0;const ldFill=document.getElementById('ld-fill'),ldNum=document.getElementById('ld-num'),ldMsg=document.getElementById('ld-msg');
function tickLoader(){pct=Math.min(100,pct+(Math.random()*3.5+0.8));ldFill.style.width=pct+'%';ldNum.textContent=Math.floor(pct);ldMsg.textContent=msgs[Math.floor(pct/17)]||msgs[5];if(pct<100)requestAnimationFrame(tickLoader);else setTimeout(()=>document.getElementById('loader').classList.add('gone'),800);}
requestAnimationFrame(tickLoader);

// ======= CURSOR (spring-based) =======
const CX=document.getElementById('cx'),CR=document.getElementById('cr');
let cxX=0,cxY=0,crX=0,crY=0,cxVx=0,cxVy=0,crVx=0,crVy=0;
const mouse={x:innerWidth/2,y:innerHeight/2};
document.addEventListener('mousemove',e=>{mouse.x=e.clientX;mouse.y=e.clientY;});
document.addEventListener('mousedown',()=>document.body.classList.add('clk'));
document.addEventListener('mouseup',()=>document.body.classList.remove('clk'));
document.querySelectorAll('.chip,.sb,.mbtn,.obj').forEach(el=>{
  el.addEventListener('mouseenter',()=>document.body.classList.add('hov'));
  el.addEventListener('mouseleave',()=>document.body.classList.remove('hov'));
});

// ======= THREE.JS — PROVEN SETUP =======
const canvas=document.getElementById('three-canvas');
const renderer=new THREE.WebGLRenderer({canvas,antialias:true});
renderer.setSize(innerWidth,innerHeight);
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.2;

const scene=new THREE.Scene();
scene.background=new THREE.Color(0x020305);
scene.fog=new THREE.FogExp2(0x020305,0.006);

const camera=new THREE.PerspectiveCamera(70,innerWidth/innerHeight,0.1,450);
camera.position.set(0,3.5,4);

// ---- FLOOR ----
const floorG=new THREE.PlaneGeometry(40,720);floorG.rotateX(-Math.PI/2);
const floor=new THREE.Mesh(floorG,new THREE.MeshPhongMaterial({color:0x04060f,shininess:30,specular:0x222244}));
scene.add(floor);
const grid=new THREE.GridHelper(720,220,0x111538,0x090c1e);grid.position.y=0.01;scene.add(grid);

// ---- WALLS ----
const wallM=new THREE.MeshPhongMaterial({color:0x050810,shininess:8,specular:0x111133,side:THREE.FrontSide});
function makeWall(x,ry){const w=new THREE.Mesh(new THREE.PlaneGeometry(720,28),wallM);w.position.set(x,7,-356);w.rotation.y=ry;scene.add(w);}
makeWall(-16,Math.PI/2);makeWall(16,-Math.PI/2);
const ceilM=new THREE.MeshPhongMaterial({color:0x030410});
const ceilG=new THREE.PlaneGeometry(9,720);ceilG.rotateX(Math.PI/2);
const ceil=new THREE.Mesh(ceilG,ceilM);ceil.position.set(0,20,-356);scene.add(ceil);

// ---- STATIONS ----
const NS=8,DEPTH=90;
const STCOLS=[0xc8ff00,0x5c4ee8,0x4af7c4,0x5c4ee8,0xc8ff00,0x4af7c4,0xff6b6b,0xc8ff00];
const orbs=[],frameMeshes=[];
for(let i=0;i<NS;i++){
  const z=-i*DEPTH,col=STCOLS[i],C=new THREE.Color(col);
  // Main station light
  const sl=new THREE.PointLight(col,i===0?180:130,120);sl.position.set(0,16,z);scene.add(sl);
  // Floor fill light
  const fl=new THREE.PointLight(col,50,60);fl.position.set(0,0.5,z);scene.add(fl);
  // Floor accent line
  const lp=[new THREE.Vector3(-16,0.02,z),new THREE.Vector3(16,0.02,z)];
  scene.add(Object.assign(new THREE.Line(new THREE.BufferGeometry().setFromPoints(lp),new THREE.LineBasicMaterial({color:col,transparent:true,opacity:0.35})),{}));

  if(i>0){
    // Large glowing frame on left wall (using EdgesGeometry for cleaner look)
    const fGeo=new THREE.BoxGeometry(18,10.5,0.15);
    const fMat=new THREE.MeshPhongMaterial({color:0x0a0c20,emissive:C.clone(),emissiveIntensity:0.5,shininess:80,specular:C.clone()});
    const frame=new THREE.Mesh(fGeo,fMat);frame.position.set(-14.85,7.5,z);frame.rotation.y=Math.PI/2;scene.add(frame);frameMeshes.push({mesh:frame,mat:fMat});
    // Wire frame edges for cool AT look
    const edges=new THREE.EdgesGeometry(new THREE.BoxGeometry(18.4,11,0.05));
    const wireM=new THREE.LineBasicMaterial({color:col,transparent:true,opacity:0.5});
    const edgeMesh=new THREE.LineSegments(edges,wireM);edgeMesh.position.set(-14.8,7.5,z);edgeMesh.rotation.y=Math.PI/2;scene.add(edgeMesh);
    // Small frame right wall
    const sfGeo=new THREE.BoxGeometry(7,4.5,0.1);
    const sf=new THREE.Mesh(sfGeo,new THREE.MeshPhongMaterial({color:0x06080f,emissive:C.clone(),emissiveIntensity:0.3}));
    sf.position.set(14.88,7.5,z);sf.rotation.y=-Math.PI/2;scene.add(sf);
    // Wireframe icosahedron orb
    const orbGeo=new THREE.IcosahedronGeometry(2.4,1);
    const orbM=new THREE.MeshBasicMaterial({color:col,wireframe:true,transparent:true,opacity:0.22});
    const orb=new THREE.Mesh(orbGeo,orbM);orb.position.set(10,7.5,z);scene.add(orb);orbs.push(orb);
    // Pillar accents
    [-15.5,15.5].forEach(x=>{
      const pM=new THREE.MeshPhongMaterial({color:0x05070f,emissive:C.clone(),emissiveIntensity:0.12});
      const pillar=new THREE.Mesh(new THREE.BoxGeometry(0.35,22,0.35),pM);pillar.position.set(x,0,z);scene.add(pillar);
    });
    // Station number plate (canvas texture)
    const nc=document.createElement('canvas');nc.width=128;nc.height=128;
    const ctx=nc.getContext('2d');ctx.font='bold 80px monospace';ctx.fillStyle='#'+C.getHexString();ctx.textAlign='center';ctx.fillText('0'+i,64,95);
    const nt=new THREE.CanvasTexture(nc);
    const numMesh=new THREE.Mesh(new THREE.PlaneGeometry(3.5,3.5),new THREE.MeshBasicMaterial({map:nt,transparent:true,side:THREE.DoubleSide}));
    numMesh.position.set(-14.6,7.5,z);numMesh.rotation.y=Math.PI/2;scene.add(numMesh);
  }

  // DNA HELIX to next station
  if(i<NS-1){
    const nexZ=-(i+1)*DEPTH,steps=100,pts1=[],pts2=[];
    for(let s=0;s<=steps;s++){const t=s/steps,zp=z+(nexZ-z)*t,a=t*Math.PI*4.5;
      pts1.push(new THREE.Vector3(Math.cos(a)*2.8,3.8+Math.sin(a*0.5)*0.7,zp));
      pts2.push(new THREE.Vector3(Math.cos(a+Math.PI)*2.8,3.8+Math.sin(a*0.5+Math.PI)*0.7,zp));}
    const lm=new THREE.LineBasicMaterial({color:col,transparent:true,opacity:0.35});
    const lm2=new THREE.LineBasicMaterial({color:STCOLS[i+1]||col,transparent:true,opacity:0.35});
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts1),lm));
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts2),lm2));
    for(let s=0;s<=20;s++){const t=s/20,zp=z+(nexZ-z)*t,a=t*Math.PI*4.5;
      const cpts=[new THREE.Vector3(Math.cos(a)*2.8,3.8,zp),new THREE.Vector3(Math.cos(a+Math.PI)*2.8,3.8,zp)];
      scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(cpts),new THREE.LineBasicMaterial({color:0xc8ff00,transparent:true,opacity:0.1})));}
  }
}

// ---- PARTICLES (standard PointsMaterial — proven to work) ----
const PC=8000;const pPos=new Float32Array(PC*3),pCol=new Float32Array(PC*3),pSpd=new Float32Array(PC);
const palC=[new THREE.Color(0x5c4ee8),new THREE.Color(0xc8ff00),new THREE.Color(0x4af7c4),new THREE.Color(0x08091e)];
for(let i=0;i<PC;i++){
  pPos[i*3]=(Math.random()-.5)*34;pPos[i*3+1]=Math.random()*20;pPos[i*3+2]=-Math.random()*NS*DEPTH;
  pSpd[i]=0.0005+Math.random()*0.0025;
  const c=palC[Math.floor(Math.random()*palC.length)];
  pCol[i*3]=c.r;pCol[i*3+1]=c.g;pCol[i*3+2]=c.b;}
const pGeo=new THREE.BufferGeometry();
pGeo.setAttribute('position',new THREE.BufferAttribute(pPos,3));
pGeo.setAttribute('color',new THREE.BufferAttribute(pCol,3));
const pMat=new THREE.PointsMaterial({size:0.08,vertexColors:true,transparent:true,opacity:0.7,depthWrite:false,blending:THREE.AdditiveBlending,sizeAttenuation:true});
scene.add(new THREE.Points(pGeo,pMat));

// ---- LIGHTS ----
scene.add(new THREE.AmbientLight(0x151836,5));
scene.add(new THREE.HemisphereLight(0x0e1030,0x000000,2.5));

// ---- SCROLL & CAMERA ----
let scrollProg=0,targetZ=4,camZ=4,mx=0.5,my=0.5,lastSY=0,scrollSpeed=0,curSec=0;
function updateUI(){
  const prog=scrollProg*(NS-1);curSec=Math.min(7,Math.round(prog));
  document.getElementById('hbl-st').textContent=curSec;
  document.getElementById('secdisp').textContent=curSec;
  document.getElementById('rp').style.transform='scaleX('+scrollProg+')';
  document.querySelectorAll('.cs').forEach((el,i)=>{
    const d=prog-i,a=Math.abs(d),op=Math.max(0,1-a*1.85),ty=d*-55,sc=0.9+op*0.1;
    el.style.opacity=op;el.style.transform='translate(-50%,-50%) translateY('+ty+'px) scale('+sc+')';el.style.pointerEvents=op>0.45?'all':'none';});
}
window.addEventListener('scroll',()=>{
  const ms=document.body.scrollHeight-innerHeight;
  if(ms>0){scrollProg=Math.min(1,scrollY/ms);scrollSpeed=Math.abs(scrollY-lastSY)/innerHeight*8;}
  lastSY=scrollY;targetZ=4-scrollProg*(NS-1)*DEPTH*0.96;updateUI();
},{passive:true});
document.addEventListener('mousemove',e=>{mx=e.clientX/innerWidth;my=e.clientY/innerHeight;});
document.addEventListener('keydown',e=>{
  const s=innerHeight*0.85;
  if(e.key==='ArrowDown'||e.key==='s'||e.key==='S')window.scrollBy({top:s,behavior:'smooth'});
  if(e.key==='ArrowUp'||e.key==='w'||e.key==='W')window.scrollBy({top:-s,behavior:'smooth'});
});

// ---- CLICK SHOCKWAVE ----
document.addEventListener('click',e=>{const d=document.createElement('div');d.className='sw';d.style.cssText='left:'+e.clientX+'px;top:'+e.clientY+'px;';document.body.appendChild(d);setTimeout(()=>d.remove(),1000);});

// ---- MAGNETIC BUTTON ----
const mb=document.getElementById('mbtn');if(mb){let bx=0,by=0,bvx=0,bvy=0;
  mb.addEventListener('mousemove',e=>{const r=mb.getBoundingClientRect();const dx=(e.clientX-r.left-r.width/2)*0.3,dy=(e.clientY-r.top-r.height/2)*0.3;bvx=(bvx+(dx-bx)*0.12)*0.72;bx+=bvx;bvy=(bvy+(dy-by)*0.12)*0.72;by+=bvy;mb.style.transform='translate('+bx+'px,'+by+'px)';});
  mb.addEventListener('mouseleave',()=>{bx=0;by=0;bvx=0;bvy=0;mb.style.transform='';});}

// ---- ANIMATE ----
const clock=new THREE.Clock();let sdecay=0;
function animate(){
  requestAnimationFrame(animate);const t=clock.getElapsedTime();
  // Cursor spring
  cxVx=(cxVx+(mouse.x-cxX)*0.16)*0.72;cxX+=cxVx;
  cxVy=(cxVy+(mouse.y-cxY)*0.16)*0.72;cxY+=cxVy;
  crVx=(crVx+(mouse.x-crX)*0.07)*0.78;crX+=crVx;
  crVy=(crVy+(mouse.y-crY)*0.07)*0.78;crY+=crVy;
  CX.style.left=cxX+'px';CX.style.top=cxY+'px';
  CR.style.left=crX+'px';CR.style.top=crY+'px';
  // Camera
  camZ+=(targetZ-camZ)*0.055;
  const tCX=(mx-0.5)*3,tCY=3.5+(my-0.5)*-2;
  camera.position.x+=(tCX-camera.position.x)*0.04;
  camera.position.y+=(tCY-camera.position.y)*0.04;
  camera.position.z=camZ;
  camera.lookAt(camera.position.x*0.25,camera.position.y*0.6+1.5,camera.position.z-26);
  // HUD cam Z
  if(Math.floor(t*5)%3===0)document.getElementById('hbl-z').textContent=camZ.toFixed(1);
  // Orbs rotate
  orbs.forEach((o,i)=>{o.rotation.x=t*0.12+i*0.4;o.rotation.y=t*0.18+i*0.2;});
  // Frame pulse
  sdecay=sdecay*0.9+scrollSpeed*0.1;scrollSpeed*=0.8;
  frameMeshes.forEach(({mat},i)=>{mat.emissiveIntensity=0.4+Math.sin(t*1.2+i*0.7)*0.2;});
  // Particles drift
  const pa=pGeo.attributes.position.array;
  for(let i=0;i<PC;i++){pa[i*3+1]+=pSpd[i];if(pa[i*3+1]>20)pa[i*3+1]=0;}
  pGeo.attributes.position.needsUpdate=true;
  renderer.render(scene,camera);
}
window.addEventListener('resize',()=>{renderer.setSize(innerWidth,innerHeight);camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();});
animate();updateUI();
</script>
</body></html>
"""
with open(p,'a',encoding='utf-8') as f:
    f.write(js)
print('JS done. Complete.')
