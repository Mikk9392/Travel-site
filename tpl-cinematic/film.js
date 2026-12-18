// Lyria 4 – the film: one continuous camera through the studio; sound itself is the connecting element.
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),seg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,x)=>a+(b-a)*x;
const smooth=x=>x*x*(3-2*x),ss=(t,a,b)=>smooth(seg(t,a,b));
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
// captions = narration (word times spread over the measured speech of each line)
const LINES=[
 {t:[.27,2.77],eb:'Google · Lyria 4',w:"Google's new AI turns your *humming* into a full song."},
 {t:[3.61,5.57],eb:'Google · Lyria 4',w:"It's called *Lyria 4,* and it just dropped."},
 {t:[6.54,10.4],eb:'01 — Hum it',w:"One: hum a tune or play a *riff,* and it builds a track up to *five minutes* long."},
 {t:[11.29,14.77],eb:'02 — Edit one part',w:"Two: rewrite just *one verse,* or swap *one instrument.* The rest stays."},
 {t:[15.86,19.18],eb:'03 — Flow Music',w:"Three: there's a *free plan* in Flow Music, if you're eighteen or older."},
 {t:[20.14,24.38],eb:'The twist',w:"The twist? Every song carries a hidden *AI watermark* you can check in Gemini."},
 {t:[25.32,28.48],eb:'My take',w:"My take? Amazing for demos. Just be *honest* that it's AI."},
 {t:[29.38,31.82],eb:'Your turn',w:"Which would you try first? Comment one, two, or three."}];
export class Film{
 constructor(scene,camera,S,THREE){this.S=S;this.T=THREE;this.scene=scene;this.camera=camera;const V=(x,y,z)=>new THREE.Vector3(x,y,z);this.V=V;
  scene.updateMatrixWorld(true);
  this.head=new THREE.Vector3();S.mic.localToWorld(this.head.set(0,.062,0));
  this.strLines=S.strings.map(s=>{const m=s.grp[0];m.updateWorldMatrix(true,false);return [m.localToWorld(V(0,-.43,0)),m.localToWorld(V(0,.43,0))]});
  this.spk=S.cones.map(c=>c.getWorldPosition(V()));
  this.phoneW=S.phone.getWorldPosition(V());
  const h=this.head,d2=V(Math.sin(1.4),0,Math.cos(1.4));
  // camera keyframes [t, pos, target, focusDist, aperture]
  const K=[[0,h.clone().addScaledVector(d2,.5).add(V(0,.07,0)),h.clone().add(V(0,.075,0)),.5,.012,30],
   [3.2,h.clone().addScaledVector(d2,.36).add(V(0,.06,0)),h.clone().add(V(.01,.07,0)),.36,.014,30],
   [4.5,V(-.3,1.55,-.45),V(-.15,1.3,-2.6),2.0,.005,40],
   [6.3,V(1.1,1.5,.9),V(.2,1.15,-2.6),3.5,.003,46],
   [8.1,V(1.33,.86,-1.72),V(1.63,.72,-2.24),.58,.012],
   [9.5,V(1.28,.92,-1.8),V(1.58,.86,-2.26),.5,.012],
   [10.9,V(.55,1.0,-1.7),V(.98,.88,-2.48),.85,.009],
   [12.0,V(.0,1.04,-1.86),V(.15,.84,-2.36),.6,.011],
   [15.3,V(.32,1.0,-1.9),V(.28,.84,-2.36),.58,.011],
   [16.6,V(.78,1.12,-2.0),V(.82,.86,-2.24),.33,.011],
   [19.6,V(.85,1.09,-2.02),V(.82,.86,-2.25),.31,.011],
   [21.0,V(.02,1.0,-2.0),V(.2,.93,-2.31),.36,.016],
   [22.4,V(.3,.99,-2.0),V(.36,.93,-2.31),.34,.016],
   [23.4,V(.78,1.12,-2.0),V(.82,.86,-2.24),.33,.011],
   [24.8,V(.83,1.1,-2.02),V(.82,.86,-2.25),.31,.011],
   [26.2,V(1.35,1.55,1.1),V(.05,1.2,-2.6),3.8,.003,48],
   [29.0,V(.85,1.5,.75),V(.1,1.15,-2.6),3.4,.003,46],
   [30.6,V(1.03,.97,-1.97),V(.83,.775,-2.29),.42,.011,34],
   [34.6,V(.97,.93,-2.03),V(.83,.772,-2.29),.36,.011,34]];
  this.K=K;
  this.pc=new THREE.CatmullRomCurve3(K.map(k=>k[1]),false,'centripetal',.5);this.tc=new THREE.CatmullRomCurve3(K.map(k=>k[2]),false,'centripetal',.5);
  this.N=140;this.strands=[];
  const cols=[0xfff3df,0xf6f1ea,0xffe2b2,0xe7c88d,0xdfe9ff,0xffeed6];
  for(let i=0;i<6;i++){const m=new THREE.Mesh(new THREE.TubeGeometry(new THREE.LineCurve3(V(0,0,0),V(0,1,0)),8,.001,6),new THREE.MeshStandardMaterial({color:cols[i],emissive:cols[i],emissiveIntensity:2.2,roughness:.4,transparent:true,opacity:.9,depthWrite:false}));
    m.frustumCulled=false;m.renderOrder=5;scene.add(m);this.strands.push(m)}
  this.beads=new THREE.InstancedMesh(new THREE.SphereGeometry(1,10,8),new THREE.MeshStandardMaterial({color:0xffffff,emissive:0x9fd7ff,emissiveIntensity:2.2,transparent:true,opacity:0,depthWrite:false}),240);this.beads.frustumCulled=false;this.beads.renderOrder=6;scene.add(this.beads);
  const tx=document.createElement('canvas');tx.width=2048;tx.height=600;const g=tx.getContext('2d');g.fillStyle='#2a2622';g.font='italic 500 330px SF';g.textAlign='center';g.textBaseline='middle';g.fillText('Lyria 4',1024,310);
  const ttex=new THREE.CanvasTexture(tx);ttex.colorSpace=THREE.SRGBColorSpace;
  this.decal=new THREE.Mesh(new THREE.PlaneGeometry(1.35,1.35*600/2048),new THREE.MeshStandardMaterial({map:ttex,transparent:true,opacity:0,roughness:.9,depthWrite:false}));this.decal.position.set(-.05,1.47,-2.885);this.decal.receiveShadow=true;scene.add(this.decal);
  const gc=document.createElement('canvas');gc.width=1024;gc.height=256;this.gcv=gc;this.gtex=new THREE.CanvasTexture(gc);this.gtex.colorSpace=THREE.SRGBColorSpace;
  const glass=new THREE.Mesh(new THREE.PlaneGeometry(.34,.085),new THREE.MeshPhysicalMaterial({color:0xffffff,roughness:.18,transmission:1,thickness:.01,ior:1.35,transparent:true,opacity:0,clearcoat:1,clearcoatRoughness:.05}));
  const face=new THREE.Mesh(new THREE.PlaneGeometry(.34,.085),new THREE.MeshBasicMaterial({map:this.gtex,transparent:true,opacity:0,depthWrite:false,toneMapped:false}));face.position.z=.001;
  this.gcap=new THREE.Group();this.gcap.add(glass,face);this.gcap.position.set(.9,.85,-2.3);this.gcap.rotation.y=-.5;this.gcap.scale.setScalar(.5);scene.add(this.gcap);this.gglass=glass;this.gface=face;
  this.scr=S.screenTex;this.cap=document.getElementById('cap');this.sub=document.getElementById('sub');this.lastLine=-2;
  this.melody=[14,16,18,21,18,16,14,11,14,18,21,23,21,18,16,14];
 }
 cam(t){const K=this.K;let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[i],b=K[i+1];const s=cl((t-a[0])/(b[0]-a[0]));
  const dur=b[0]-a[0];const e=dur>2.2?L(s,eio(s),.55):eio(s);const u=(i+e)/(K.length-1);
  return {pos:this.pc.getPoint(u),target:this.tc.getPoint(u),focus:L(a[3],b[3],e),aperture:L(a[4],b[4],e),fov:L(a[5]??34,b[5]??34,e)}}
 shapeMic(i,t){const V=this.V,h=this.head,N=this.N,out=[];const dir=V(.7,-.05,.72).normalize();const up=V(0,1,0),side=V().crossVectors(dir,up).normalize();
  for(let k=0;k<N;k++){const s=k/(N-1);const p=h.clone().addScaledVector(dir,.03+s*.62);const amp=(.004+.03*s)*(1+i*.18);const f=9+i*2.3;
   p.addScaledVector(up,Math.sin(s*f*Math.PI-t*5.2+i*1.7)*amp+(i-2.5)*.012*s);p.addScaledVector(side,Math.cos(s*f*.7*Math.PI-t*3.1+i)*amp*.5);out.push(p)}return out}
 shapeRoom(i,t){const V=this.V,N=this.N,h=this.head;const sl=this.strLines[i];const mid=sl[0].clone().lerp(sl[1],.45);
  const c=new this.T.CatmullRomCurve3([h.clone().add(V(.03,0,.01)),V(-.2,1.62,-1.55),V(.7,1.48,-1.75),V(1.35,1.05,-1.95),mid]);
  const out=[];for(let k=0;k<N;k++){const s=k/(N-1);const p=c.getPoint(s);const amp=.025*Math.sin(s*Math.PI);p.y+=Math.sin(s*22+t*4+i*1.1)*amp*(1+i*.15);p.z+=Math.cos(s*17+t*3+i)*amp*.6+(i-2.5)*.018*Math.sin(s*Math.PI);out.push(p)}return out}
 shapeString(i,t){const sl=this.strLines[i];const out=[];for(let k=0;k<this.N;k++){out.push(sl[0].clone().lerp(sl[1],k/(this.N-1)))}return out}
 shapeStem(i,t){const V=this.V,N=this.N,out=[];const y0=.862+i*.016,z=-2.31-i*.01;
  for(let k=0;k<N;k++){const s=k/(N-1);const x=L(-.36,.66,s);const f=[7,11,4.5,9,6,13][i];const amp=[.005,.004,.006,.0045,.004,.0035][i];
   let y=y0+Math.sin(s*f*Math.PI+t*(2.2+i*.4))*amp*(.6+.4*Math.sin(s*Math.PI));
   if(i===3){const v=ss(t,12.0,12.8)*(1-ss(t,13.6,14.2)),inV=s>.25&&s<.5?Math.sin((s-.25)/.25*Math.PI):0;y+=inV*v*.012*Math.sin(s*60+t*6)}
   out.push(V(x,y,z))}return out}
 shapeLoop(i,t){const V=this.V,N=this.N;const sp=this.spk[i%2];const x0=L(-.3,.6,i/5);const c=new this.T.CatmullRomCurve3([V(x0,.9+i*.015,-2.33),V((x0+sp.x)/2,1.12+i*.03,-2.38),sp.clone().add(V(0,.02,.06))]);
  const out=[];for(let k=0;k<N;k++){const s=k/(N-1);const p=c.getPoint(s);p.y+=Math.sin(s*6+t*1.5+i)*.015*Math.sin(s*Math.PI);out.push(p)}return out}
 shapePhone(i,t){const V=this.V,N=this.N,ph=this.phoneW.clone().add(V(0,.006,0));const out=[];
  const st=V(L(-.3,.6,i/5),.93+i*.02,-2.35);for(let k=0;k<N;k++){const s=k/(N-1);const p=st.clone().lerp(ph,smooth(s));p.y+=Math.sin(s*Math.PI)*.12+Math.sin(s*12+t*3+i)*.01*(1-s);out.push(p)}return out}
 strandsAt(t){const R=[];const mix=(A,B,w)=>A.map((p,k)=>p.clone().lerp(B[k],w));const up=y=>p=>p.clone().add(this.V(0,y,0));
  for(let i=0;i<6;i++){let P,op=1,rad=.0012,frac=1;
   if(t<3.4){P=this.shapeMic(i,t);const born=[1.35,2.2,2.35,9,9,9][i];op=ss(t,born,born+.5);frac=cl((t-born)/1.6);rad=.00045}
   else if(t<7.0){const w=ss(t,3.4,5.6);P=mix(this.shapeMic(i,t),this.shapeRoom(i,t),w);const born=[0,0,0,4.6,5.0,5.4][i];op=i<3?1:ss(t,born,born+.6);frac=i<3?1:cl((t-born)/1.2);rad=L(.00045,.003,w)}
   else if(t<8.6){const w=ss(t,7.0,8.3);P=mix(this.shapeRoom(i,t),this.shapeString(i,t),w);rad=L(.003,.0007,w);op=1-ss(t,7.85,8.3)}
   else if(t<11.2){const w=ss(t,9.2,11.0);P=mix(this.shapeString(i,t),this.shapeStem(i,t),w);op=ss(t,9.4,10.0)*(i<4?1:0);rad=.0008}
   else if(t<20.0){P=this.shapeStem(i,t);op=i<4?1:0;rad=.0008;
     if(i===2)op=1-ss(t,13.0,13.7);
     if(i===4){op=ss(t,13.4,14.3);const w=ss(t,13.4,14.4);P=P.map(p=>p.clone().setY(L(.835,p.y,w)))}
     if(t>15.6)op*=1-ss(t,15.6,16.4)*.85}
   else if(t<25.2){const base=this.shapeStem(i,t).map(up(.06*ss(t,20.0,21.2)));P=base;op=(i===0||i===1||i===3||i===4)?ss(t,20.0,20.8):0;rad=.0008}
   else if(t<29.8){const w=ss(t,25.2,27.4);P=mix(this.shapeStem(i,t).map(up(.06)),this.shapeLoop(i,t),w);op=(i<4&&i!==2?1:0)*L(1,.7,w)*(1-ss(t,28.9,29.7));rad=L(.0008,.0018,w)}
   else {P=this.shapeLoop(i,t);op=0}
   R.push({P,op,rad,frac})}return R}
 at(t){const S=this.S,T=this.T,V=this.V;
  const R=this.strandsAt(t);this.R=R;
  R.forEach((r,i)=>{const m=this.strands[i];m.visible=r.op>.01&&r.frac>.01;if(!m.visible)return;const n=Math.max(4,Math.floor(this.N*r.frac));
   const c=new T.CatmullRomCurve3(r.P.slice(0,n));m.geometry.dispose();m.geometry=new T.TubeGeometry(c,Math.max(8,n*2),r.rad,6,false);m.material.opacity=r.op});
  const vib=t>7.7&&t<11?Math.exp(-((t-7.8)%0.55)*3.2)*(t<10.4?1:1-seg(t,10.4,11)):0;
  S.strings.forEach((s,i)=>{const a=vib*(.0011-.00008*i);s.grp.forEach((m,k)=>{m.position.x=s.x+(k===0?0:(k===1?a:-a));m.material.opacity=k===0?1:(a>.00005?.35:0)})});
  const beat=t>9?(Math.exp(-((t-9)%0.6)*9)*.0045+Math.sin(t*31)*.0006):0;S.cones.forEach(c=>c.position.z=.121+beat);
  S.keys.forEach(k=>k.rotation.x=0);
  if(t>11.4&&t<15.6){const n=Math.floor((t-11.4)/.26);const kk=this.melody[n%this.melody.length];const ph=((t-11.4)%.26)/.26;if(S.keys[kk])S.keys[kk].rotation.x=.065*Math.sin(cl(ph*1.6)*Math.PI)}
  const sa=L(0,.11,seg(t,0,34.6));S.sun.position.set(-9.5*Math.cos(sa),4.2-1.2*sa,1.6+9.5*Math.sin(sa));
  this.decal.material.opacity=ss(t,3.7,4.6)*(1-ss(t,6.2,7.0));
  const go=ss(t,9.0,9.6)*(1-ss(t,11.2,11.8));this.gglass.material.opacity=go*.9;this.gface.material.opacity=go;this.gcap.visible=go>.01;
  if(this.gcap.visible){const g=this.gcv.getContext('2d');g.clearRect(0,0,1024,256);g.fillStyle='rgba(255,255,255,.16)';g.beginPath();g.roundRect(4,4,1016,248,124);g.fill();
   const p=eio(seg(t,9.4,10.5));g.textAlign='left';g.fillStyle='#1d1d1f';g.font='600 58px AF';g.fillText('Track length',70,108);g.fillStyle='rgba(29,29,31,.55)';g.font='500 46px AF';g.textAlign='right';const sec=Math.round(45+p*255);g.fillText(Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0'),955,108);g.textAlign='left';
   g.fillStyle='rgba(29,29,31,.15)';g.beginPath();g.roundRect(70,160,885,14,7);g.fill();g.fillStyle='#0a84ff';g.beginPath();g.roundRect(70,160,885*(.15+.85*p),14,7);g.fill();this.gtex.needsUpdate=true}
  const bo=ss(t,21.2,21.6)*(1-ss(t,22.6,23.1));this.beads.material.opacity=bo;this.beads.visible=bo>.01;
  if(this.beads.visible){const M=new T.Matrix4(),q=new T.Quaternion();let n=0;const sweep=L(-.4,.7,seg(t,21.3,22.6));
   [0,1,3,4].forEach(si=>{const P=R[si].P;for(let k=4;k<this.N;k+=5){const p=P[k];const lit=cl(1-Math.abs(p.x-sweep)*7)+(p.x<sweep?.55:0);const s=.0011*lit*((k*7+si*3)%4===0?1.6:1);M.compose(p,q,V(s,s,s));this.beads.setMatrixAt(n++,M)}});
   this.beads.count=n;this.beads.instanceMatrix.needsUpdate=true}
  this.screen(t);
  return this.cam(t)}
 screen(t){const tx=this.scr,g=tx.userData.g,w=720,h=1560;g.textAlign='left';g.fillStyle='#f6f4f1';g.fillRect(0,0,w,h);
  g.fillStyle='#1d1d1f';g.font='600 34px AF';g.fillText('9:41',70,84);g.fillStyle='#111';g.beginPath();g.roundRect(270,40,180,54,27);g.fill();
  const card=(y,hh)=>{g.fillStyle='#ffffff';g.beginPath();g.roundRect(44,y,632,hh,44);g.fill();g.strokeStyle='rgba(0,0,0,.05)';g.lineWidth=2;g.stroke()};
  const wave=(y,amp,prog,col)=>{for(let k=0;k<56;k++){const x=72+k*10.5;const a=amp*(.25+.75*Math.abs(Math.sin(k*.7)*Math.cos(k*.23+1)));g.fillStyle=x<72+588*prog?col:'#d1d1d6';g.fillRect(x,y-a,5,a*2)}};
  if(t<25){g.fillStyle='#1d1d1f';g.font='700 64px AF';g.fillText('Flow Music',60,230);g.fillStyle='#8e8e93';g.font='500 32px AF';g.fillText('Powered by Lyria 4',62,282);
   card(340,300);g.fillStyle='#1d1d1f';g.font='600 40px AF';g.fillText('Hum to song',90,420);g.fillStyle='#8e8e93';g.font='500 30px AF';g.fillText('Hum a tune or upload a riff',90,470);wave(560,34,cl((t-15)/6),'#0a84ff');
   card(680,250);g.fillStyle='#1d1d1f';g.font='600 40px AF';g.fillText('Free plan',90,770);g.fillStyle='#8e8e93';g.font='500 30px AF';g.fillText('Daily credits · 18+',90,820);
   const p=ss(t,17.0,17.45),sq=Math.max(0,Math.sin(seg(t,17.0,17.35)*Math.PI));g.fillStyle=`rgb(${L(229,52,p)|0},${L(229,199,p)|0},${L(234,89,p)|0})`;g.beginPath();g.roundRect(520,745,124,74,37);g.fill();
   g.fillStyle='#fff';g.shadowColor='rgba(0,0,0,.25)';g.shadowBlur=8;g.beginPath();g.roundRect(526+p*50-sq*8,751,62+sq*16,62,31);g.fill();g.shadowBlur=0;
   if(t>22.8){const c=ss(t,23.0,23.5);g.globalAlpha=c;card(980,220);g.fillStyle='#34c759';g.beginPath();g.arc(120,1090,30,0,7);g.fill();g.strokeStyle='#fff';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(106,1091);g.lineTo(117,1102);g.lineTo(136,1080);g.stroke();
    g.fillStyle='#1d1d1f';g.font='600 38px AF';g.fillText('SynthID watermark found',170,1080);g.fillStyle='#8e8e93';g.font='500 30px AF';g.fillText('This track was made with AI',170,1125);g.globalAlpha=1}
  } else {const grd=g.createLinearGradient(60,340,660,980);grd.addColorStop(0,'#f2d9b1');grd.addColorStop(1,'#b98e66');g.fillStyle=grd;g.beginPath();g.roundRect(60,160,600,600,48);g.fill();
   for(let k=0;k<6;k++){g.strokeStyle=`rgba(255,255,255,${.25+k*.08})`;g.lineWidth=3;g.beginPath();for(let x=0;x<=600;x+=6){const y=460+Math.sin(x*.025+k+t*1.2)*(40+k*14)*Math.sin(x/600*Math.PI);x?g.lineTo(60+x,y):g.moveTo(60+x,y)}g.stroke()}
   g.fillStyle='#1d1d1f';g.font='700 48px AF';g.fillText('Your hum, as a song',60,860);g.fillStyle='#8e8e93';g.font='500 32px AF';g.fillText('Example · made with Lyria 4',60,910);
   wave(1040,26,cl((t-30)/8),'#1d1d1f');g.fillStyle='#1d1d1f';g.beginPath();g.arc(360,1220,64,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(342,1185);g.lineTo(342,1255);g.lineTo(398,1220);g.fill()}
  tx.needsUpdate=true}
 ui(t){let li=-1;for(let i=0;i<LINES.length;i++){if(t>=LINES[i].t[0]-.12)li=i}
  if(t>=33.2)li=-1;
  const cap=this.cap,sub=this.sub;
  if(li!==this.lastLine){this.lastLine=li;if(li>=0){let k=false;cap.innerHTML=LINES[li].w.split(' ').map(w=>{const st=w.startsWith('*');const en=/\*[,.?]?$/.test(w);if(st)k=true;const isk=k;if(en)k=false;return `<span class="w"><span class="${isk?'k':''}">${w.replace(/\*/g,'')}</span></span>`}).join(' ');
   this.cw=[...cap.querySelectorAll('.w>span')];sub.textContent=LINES[li].eb}else{cap.innerHTML='';this.cw=[];sub.textContent=''}}
  {const D=[[0,6.5],[11.0,15.55],[20.0,22.85],[25.0,29.6]];const dk=D.some(r=>t>=r[0]&&t<r[1]);if(dk!==this.dk){this.dk=dk;cap.style.color=dk?'#241d17':'#fffaf2';cap.style.textShadow=dk?'0 0 26px rgba(255,248,238,.75),0 1px 2px rgba(255,248,238,.6)':'0 2px 24px rgba(30,20,10,.5),0 1px 3px rgba(30,20,10,.4)';sub.style.color=dk?'rgba(36,29,23,.8)':'rgba(255,248,236,.88)';cap.dataset.dark=dk?1:0}}
  if(li>=0){const Ln=LINES[li];const n=this.cw.length;const dur=Ln.t[1]-Ln.t[0];
   this.cw.forEach((w,i)=>{const t0=Ln.t[0]+dur*i/n-.05;const p=smooth(seg(t,t0,t0+.42));w.style.transform=`translateY(${(1-p)*36}px)`;w.style.opacity=p;w.style.filter=p<1?`blur(${(1-p)*6}px)`:''});
   const out=li<LINES.length-1?ss(t,LINES[li+1].t[0]-.5,LINES[li+1].t[0]-.12):ss(t,32.6,33.2);cap.style.opacity=1-out;sub.style.opacity=(1-out)*smooth(seg(t,Ln.t[0]-.1,Ln.t[0]+.4));sub.style.top='150px'}
  else{cap.style.opacity=0;sub.style.opacity=0}
  const cta=document.getElementById('cta');const c=smooth(seg(t,30.6,31.4))*(1-ss(t,33.0,33.6));cta.style.opacity=c;cta.style.transform=`translateX(-50%) translateY(${(1-c)*20}px)`;
  document.getElementById('fade').style.opacity=ss(t,33.0,33.9)*.86;document.getElementById('handle').style.opacity=ss(t,33.4,34.0)}
}
