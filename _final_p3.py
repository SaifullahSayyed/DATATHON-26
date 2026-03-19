
p = r'c:\Users\Sayyed Saifullah\OneDrive\Desktop\DATATHON-26\index.html'
c = r"""
<script>
// ====================== CURSOR ======================
const cx=document.getElementById('cx'),cr=document.getElementById('cr');
let cxX=innerWidth/2,cxY=innerHeight/2,crX=innerWidth/2,crY=innerHeight/2;
let cxVX=0,cxVY=0,crVX=0,crVY=0;
const mouse={x:innerWidth/2,y:innerHeight/2};
document.addEventListener('mousemove',e=>{mouse.x=e.clientX;mouse.y=e.clientY;});
document.addEventListener('mousedown',()=>document.body.classList.add('clk'));
document.addEventListener('mouseup',()=>document.body.classList.remove('clk'));
document.querySelectorAll('.chip,.sb,.mag-btn,.obj').forEach(el=>{
  el.addEventListener('mouseenter',()=>document.body.classList.add('hov'));
  el.addEventListener('mouseleave',()=>document.body.classList.remove('hov'));
});
// Cursor spring
function spr(c,t,v,k=0.14,d=0.72){const f=(t-c)*k;v=(v+f)*d;return{val:c+v,vel:v};}

// ====================== THREE.JS SCENE ======================
const canvas=document.getElementById('three-canvas');
const W=()=>innerWidth,H=()=>innerHeight;
const renderer=new THREE.WebGLRenderer({canvas,antialias:true,alpha:false});
renderer.setSize(W(),H());
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.1;
renderer.shadowMap.enabled=true;

const scene=new THREE.Scene();
scene.background=new THREE.Color(0x020305);
scene.fog=new THREE.FogExp2(0x020305,0.007);

const camera=new THREE.PerspectiveCamera(68,W()/H(),0.1,500);
camera.position.set(0,3.5,4);

// ---- FLOOR ----
const floorGeo=new THREE.PlaneGeometry(38,700,1,1);
floorGeo.rotateX(-Math.PI/2);
const floorMat=new THREE.MeshStandardMaterial({color:0x040510,metalness:0.85,roughness:0.15,envMapIntensity:1});
const floor=new THREE.Mesh(floorGeo,floorMat);
floor.receiveShadow=true;
scene.add(floor);

// ---- GRID ----
const grid=new THREE.GridHelper(700,220,0x111630,0x0a0c1e);
grid.position.y=0.01;
scene.add(grid);

// ---- WALLS ----
function makeWall(xPos,rotY){
  const geo=new THREE.PlaneGeometry(700,28);
  const mat=new THREE.MeshStandardMaterial({color:0x05060f,metalness:0.4,roughness:0.85,side:THREE.FrontSide});
  const m=new THREE.Mesh(geo,mat);
  m.position.set(xPos,8,-346);
  m.rotation.y=rotY;
  m.receiveShadow=true;
  scene.add(m);
}
makeWall(-16,Math.PI/2);
makeWall(16,-Math.PI/2);

// ---- CEILING STRIP ----
const cGeo=new THREE.PlaneGeometry(9,700);
cGeo.rotateX(Math.PI/2);
const cMat=new THREE.MeshStandardMaterial({color:0x04050d});
const ceil=new THREE.Mesh(cGeo,cMat);
ceil.position.set(0,20,-346);
scene.add(ceil);

// ---- SECTION STATION DATA ----
const NUM_SECTIONS=8;
const DEPTH=90; // distance between stations
const stationColors=[0xc8ff00,0x5c4ee8,0x4af7c4,0x5c4ee8,0xc8ff00,0x4af7c4,0xff6b6b,0xc8ff00];

const frames=[];
for(let i=0;i<NUM_SECTIONS;i++){
  const z=-(i*DEPTH);

  // Station accent light
  const lCol=stationColors[i];
  const spotLight=new THREE.PointLight(lCol,i===0?80:50,70);
  spotLight.position.set(0,14,z);
  spotLight.castShadow=false;
  scene.add(spotLight);

  // Secondary fill light
  const fill=new THREE.PointLight(lCol,15,40);
  fill.position.set(0,0.5,z);
  scene.add(fill);

  // Floor glow accent line
  const pts=[new THREE.Vector3(-16,0.02,z),new THREE.Vector3(16,0.02,z)];
  const lGeo=new THREE.BufferGeometry().setFromPoints(pts);
  const lMat=new THREE.LineBasicMaterial({color:lCol,transparent:true,opacity:0.35});
  scene.add(new THREE.Line(lGeo,lMat));

  if(i>0){
    // Glowing frame on left wall
    const fW=18,fH=11;
    const fGeo=new THREE.BoxGeometry(fW,fH,0.12);
    const emissive=new THREE.Color(lCol).multiplyScalar(0.5);
    const fMat=new THREE.MeshStandardMaterial({
      color:0x0c0e20,emissive,emissiveIntensity:0.4,metalness:0.9,roughness:0.15
    });
    const frame=new THREE.Mesh(fGeo,fMat);
    frame.position.set(-14.8,8,z);
    frame.rotation.y=Math.PI/2;
    scene.add(frame);

    // Inner panel (slightly inset)
    const pGeo=new THREE.PlaneGeometry(fW-1,fH-1);
    const pMat=new THREE.MeshStandardMaterial({color:0x060812,emissive:new THREE.Color(lCol).multiplyScalar(0.12)});
    const panel=new THREE.Mesh(pGeo,pMat);
    panel.position.set(-14.7,8,z);
    panel.rotation.y=Math.PI/2;
    scene.add(panel);
    frames.push({frame,panel,light:spotLight,z});

    // Section number text (canvas texture)
    const numCanvas=document.createElement('canvas');
    numCanvas.width=256;numCanvas.height=256;
    const nc=numCanvas.getContext('2d');
    nc.fillStyle='transparent';
    nc.clearRect(0,0,256,256);
    nc.font='bold 120px monospace';
    nc.fillStyle=`#${new THREE.Color(lCol).getHexString()}`;
    nc.textAlign='center';
    nc.fillText(`0${i}`,128,160);
    const numTex=new THREE.CanvasTexture(numCanvas);
    const numGeo=new THREE.PlaneGeometry(4,4);
    const numMat=new THREE.MeshBasicMaterial({map:numTex,transparent:true,side:THREE.DoubleSide});
    const numMesh=new THREE.Mesh(numGeo,numMat);
    numMesh.position.set(-14.5,8,z);
    numMesh.rotation.y=Math.PI/2;
    scene.add(numMesh);

    // Mirror frame on right wall  
    const rfGeo=new THREE.BoxGeometry(fW*.4,fH*.4,0.1);
    const rfMat=new THREE.MeshStandardMaterial({color:0x080a18,emissive,emissiveIntensity:0.25,metalness:0.9,roughness:0.2});
    const rf=new THREE.Mesh(rfGeo,rfMat);
    rf.position.set(14.8,8,z);
    rf.rotation.y=-Math.PI/2;
    scene.add(rf);
  }

  // Corridor pillar accents
  [-14,14].forEach(x=>{
    const pGeo=new THREE.BoxGeometry(0.4,20,0.4);
    const pMat=new THREE.MeshStandardMaterial({color:0x080a16,emissive:new THREE.Color(lCol),emissiveIntensity:0.08,metalness:0.8,roughness:0.3});
    const pillar=new THREE.Mesh(pGeo,pMat);
    pillar.position.set(x,0,z);
    scene.add(pillar);
  });
}

// ---- AMBIENT PARTICLES ----
const pCount=4000;
const pPos=new Float32Array(pCount*3);
const pCol=new Float32Array(pCount*3);
const pSpeeds=new Float32Array(pCount);
for(let i=0;i<pCount;i++){
  pPos[i*3]=(Math.random()-.5)*34;
  pPos[i*3+1]=Math.random()*20;
  pPos[i*3+2]=-Math.random()*NUM_SECTIONS*DEPTH;
  pSpeeds[i]=0.001+Math.random()*0.003;
  const c=Math.random()>0.65?new THREE.Color(0x5c4ee8):Math.random()>0.5?new THREE.Color(0x0a0c20):new THREE.Color(0xc8ff00);
  pCol[i*3]=c.r;pCol[i*3+1]=c.g;pCol[i*3+2]=c.b;
}
const pGeo=new THREE.BufferGeometry();
pGeo.setAttribute('position',new THREE.BufferAttribute(pPos,3));
pGeo.setAttribute('color',new THREE.BufferAttribute(pCol,3));
const pMat=new THREE.PointsMaterial({size:0.07,vertexColors:true,transparent:true,opacity:0.65});
const particles=new THREE.Points(pGeo,pMat);
scene.add(particles);

// ---- AMBIENT LIGHT ----
scene.add(new THREE.AmbientLight(0x080a1a,3));
const hemi=new THREE.HemisphereLight(0x0a0c2a,0x000000,1.5);
scene.add(hemi);

// ---- CAMERA CONTROL ----
let scrollProg=0,camZ=4,targetCamZ=4;
let camRX=0,camRY=0;
let curSection=0;
const NUM_CS=8;

function getProgress(){
  const maxSc=document.body.scrollHeight-innerHeight;
  return maxSc>0?Math.min(1,window.scrollY/maxSc):0;
}

function updateSections(){
  const prog=scrollProg*(NUM_CS-1);
  curSection=Math.round(prog);
  document.getElementById('sc-cur').textContent=Math.min(7,curSection);

  document.querySelectorAll('.cs').forEach((sec,i)=>{
    const diff=prog-i;
    const absDiff=Math.abs(diff);
    const opacity=Math.max(0,1-absDiff*1.8);
    const ty=diff*-50;
    const scale=0.9+opacity*0.1;
    sec.style.opacity=opacity;
    sec.style.transform=`translate(-50%,-50%) translateY(${ty}px) scale(${scale})`;
    sec.style.pointerEvents=opacity>0.5?'all':'none';
  });

  // Update reading progress
  document.getElementById('rp').style.transform=`scaleX(${scrollProg})`;
}

window.addEventListener('scroll',()=>{
  scrollProg=getProgress();
  targetCamZ=4-scrollProg*(NUM_CS-1)*DEPTH*0.96;
  updateSections();
},{passive:true});

// Keyboard scroll
document.addEventListener('keydown',e=>{
  const step=innerHeight*.8;
  if(e.key==='ArrowDown'||e.key==='s'||e.key==='S') window.scrollBy({top:step,behavior:'smooth'});
  if(e.key==='ArrowUp'||e.key==='w'||e.key==='W') window.scrollBy({top:-step,behavior:'smooth'});
});

// ---- CLICK SHOCKWAVE ----
document.addEventListener('click',e=>{
  const sw=document.createElement('div');
  sw.className='sw';
  sw.style.cssText=`left:${e.clientX}px;top:${e.clientY}px;`;
  document.body.appendChild(sw);
  setTimeout(()=>sw.remove(),1000);
});

// ---- MAGNETIC BUTTON ----
const magBtn=document.getElementById('mag-btn');
if(magBtn){
  let bvx=0,bvy=0,bx=0,by=0;
  magBtn.addEventListener('mousemove',e=>{
    const r=magBtn.getBoundingClientRect();
    const cx=r.left+r.width/2,cy=r.top+r.height/2;
    const sdx=(e.clientX-cx)*.3,sdy=(e.clientY-cy)*.3;
    const s1=spr(bx,sdx,bvx,.12,.7);bx=s1.val;bvx=s1.vel;
    const s2=spr(by,sdy,bvy,.12,.7);by=s2.val;bvy=s2.vel;
    magBtn.style.transform=`translate(${bx}px,${by}px)`;
  });
  magBtn.addEventListener('mouseleave',()=>{
    bx=0;by=0;bvx=0;bvy=0;magBtn.style.transform='';
  });
}

// ---- MAIN ANIMATION LOOP ----
let mx=0,my=0,ox=0,oy=0;
document.addEventListener('mousemove',e=>{mx=e.clientX;my=e.clientY;});

const clock=new THREE.Clock();
function animate(){
  requestAnimationFrame(animate);
  const t=clock.getElapsedTime();

  // Cursor
  const sx=spr(cxX,mouse.x,cxVX,.16,.72);cxX=sx.val;cxVX=sx.vel;
  const sy=spr(cxY,mouse.y,cxVY,.16,.72);cxY=sy.val;cxVY=sy.vel;
  const rx=spr(crX,mouse.x,crVX,.07,.76);crX=rx.val;crVX=rx.vel;
  const ry=spr(crY,mouse.y,crVY,.07,.76);crY=ry.val;crVY=ry.vel;
  cx.style.left=cxX+'px';cx.style.top=cxY+'px';
  cr.style.left=crX+'px';cr.style.top=crY+'px';

  // Camera lerp
  camZ+=(targetCamZ-camZ)*0.055;
  const targetCamX=(mx/innerWidth-.5)*3;
  const targetCamY=3.5+(my/innerHeight-.5)*-1.5;
  camera.position.x+=(targetCamX-camera.position.x)*0.04;
  camera.position.y+=(targetCamY-camera.position.y)*0.04;
  camera.position.z=camZ;
  camera.lookAt(camera.position.x*.3,camera.position.y*.7+1,camera.position.z-25);

  // Animate frame emissive pulse
  frames.forEach(({frame,light},i)=>{
    const pulse=0.3+Math.sin(t*1.2+i*0.8)*0.15;
    frame.material.emissiveIntensity=pulse;
    light.intensity=45+Math.sin(t*1.5+i*0.6)*12;
  });

  // Animate particles drift
  const pPositions=pGeo.attributes.position.array;
  for(let i=0;i<pCount;i++){
    pPositions[i*3+1]+=pSpeeds[i];
    if(pPositions[i*3+1]>20) pPositions[i*3+1]=0;
  }
  pGeo.attributes.position.needsUpdate=true;

  renderer.render(scene,camera);
}

// Resize
window.addEventListener('resize',()=>{
  renderer.setSize(innerWidth,innerHeight);
  camera.aspect=innerWidth/innerHeight;
  camera.updateProjectionMatrix();
});

animate();
updateSections();
</script>
</body>
</html>
"""
with open(p,'a',encoding='utf-8') as f:
    f.write(c)
print('P3 done. File complete.')
