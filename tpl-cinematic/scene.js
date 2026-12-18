// Lyria 4 – cinematic studio set (CC0 assets from Poly Haven + procedural PBR instruments)
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {RGBELoader} from 'three/addons/loaders/RGBELoader.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RectAreaLightUniformsLib} from 'three/addons/lights/RectAreaLightUniformsLib.js';

export const V=(x,y,z)=>new THREE.Vector3(x,y,z);
let seed=11;export const rnd=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646};
const TL=new THREE.TextureLoader();
function tex(path,rep=[1,1],srgb=false){const t=TL.load(path);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...rep);t.anisotropy=8;if(srgb)t.colorSpace=THREE.SRGBColorSpace;return t}
function pbr(name,rep,extra={}){return new THREE.MeshStandardMaterial(Object.assign({map:tex(`assets/${name}/diff.jpg`,rep,true),normalMap:tex(`assets/${name}/nor.jpg`,rep),roughnessMap:tex(`assets/${name}/rough.jpg`,rep),roughness:1},extra))}
export function canvasTex(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.userData={c,g,draw};return t}
const shadowAll=o=>{o.traverse(m=>{if(m.isMesh){m.castShadow=true;m.receiveShadow=true}});return o};

export async function buildSet(scene,renderer){
  RectAreaLightUniformsLib.init();
  const S={};
  // environment light (interior HDRI, used for reflections + soft ambient)
  const pm=new THREE.PMREMGenerator(renderer);const hdr=await new RGBELoader().loadAsync('assets/art_studio.hdr');
  scene.environment=pm.fromEquirectangular(hdr).texture;scene.environmentIntensity=.55;hdr.dispose();
  scene.background=new THREE.Color(0xf4efe8);
  // ---------- room
  const room=new THREE.Group();scene.add(room);
  const floor=new THREE.Mesh(new THREE.PlaneGeometry(14,14),pbr('herringbone_parquet',[5,5],{envMapIntensity:.7}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;room.add(floor);
  const plaster=new THREE.MeshStandardMaterial({color:0xeae2d6,roughness:.92,normalMap:tex('assets/grey_plaster_02/nor.jpg',[6,3]),normalScale:new THREE.Vector2(.25,.25)});
  const wallBox=(w,h,d,x,y,z,m=plaster)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);b.castShadow=true;b.receiveShadow=true;room.add(b);return b};
  // back wall (warm plaster, the "canvas" for window light) at z=-3; left wall with tall window; oak slats on the right
  const WZ=-3;
  wallBox(9,3.4,.2,0,1.7,WZ);
  const LX=-2.7; // left wall with window opening z -2.7..-0.5, y .45..2.85
  wallBox(.2,3.4,4,LX,1.7,1.5);wallBox(.2,.45,2.2,LX,.225,-1.6);wallBox(.2,.55,2.2,LX,3.125,-1.6);wallBox(.2,3.4,.3,LX,1.7,-2.85);
  const frameM=new THREE.MeshStandardMaterial({color:0x2d2a27,roughness:.5,metalness:.5});
  [[.06,2.4,.06,-2.7,1.65,-2.68],[.06,2.4,.06,-2.7,1.65,-.52],[.05,2.4,.05,-2.7,1.65,-1.6],[.06,.05,2.2,-2.7,.47,-1.6],[.06,.05,2.2,-2.7,2.83,-1.6],[.05,.04,2.2,-2.7,2.05,-1.6]].forEach(([w,h,d,x,y,z])=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),frameM);m.position.set(x,y,z);m.castShadow=true;room.add(m)});
  const outside=new THREE.Mesh(new THREE.PlaneGeometry(10,8),new THREE.MeshBasicMaterial({toneMapped:false,map:canvasTex(1024,600,(g,w,h)=>{
    const lg=g.createLinearGradient(0,0,0,h);lg.addColorStop(0,'#fff6e6');lg.addColorStop(.5,'#f2ead8');lg.addColorStop(1,'#c9c3a8');g.fillStyle=lg;g.fillRect(0,0,w,h);
    g.filter='blur(22px)';for(let i=0;i<70;i++){const x=rnd()*w,y=h*.4+rnd()*h*.6,r=30+rnd()*90;g.fillStyle=`rgba(${110+rnd()*40|0},${130+rnd()*40|0},${90+rnd()*30|0},${.25+rnd()*.3})`;g.beginPath();g.arc(x,y,r,0,7);g.fill()}g.filter='none'})}));
  outside.position.set(LX-3,1.8,-1.6);outside.rotation.y=Math.PI/2;room.add(outside);
  const oak=pbr('grey_oak_veneer_01',[.4,2],{color:0xcbb293,roughness:1});
  const felt=new THREE.MeshStandardMaterial({color:0x2f2d2b,roughness:1,map:tex('assets/jersey_melange/diff.jpg',[6,6],true),normalMap:tex('assets/jersey_melange/nor.jpg',[6,6])});
  const slats=new THREE.Group();room.add(slats);
  const back=new THREE.Mesh(new THREE.BoxGeometry(2.0,2.7,.02),felt);back.position.set(2.35,1.6,WZ+.11);back.receiveShadow=true;slats.add(back);
  const slatGeo=new THREE.BoxGeometry(.035,2.7,.025);for(let i=0;i<29;i++){const s=new THREE.Mesh(slatGeo,oak);s.position.set(1.39+i*.0686,1.6,WZ+.135);s.castShadow=true;s.receiveShadow=true;slats.add(s)}
  const ceil=new THREE.Mesh(new THREE.PlaneGeometry(14,14),new THREE.MeshStandardMaterial({color:0xf1ece4,roughness:.9}));ceil.rotation.x=Math.PI/2;ceil.position.y=3.4;room.add(ceil);
  const rug=new THREE.Mesh(new THREE.BoxGeometry(3.0,.012,2.2),new THREE.MeshStandardMaterial({color:0xcdbfa8,roughness:1,normalMap:tex('assets/jersey_melange/nor.jpg',[10,7]),normalScale:new THREE.Vector2(1.5,1.5)}));rug.position.set(.1,.006,-1.4);rug.receiveShadow=true;room.add(rug);
  // ---------- light: low warm sun through the side window (window + leaf shadows on the back wall), window area light, dim fill
  const sun=new THREE.DirectionalLight(0xffd9a8,5.2);sun.position.set(-9.5,4.2,1.6);sun.target.position.set(.6,1.0,-2.6);scene.add(sun.target);
  sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);Object.assign(sun.shadow.camera,{left:-4,right:4,top:4,bottom:-4,near:1,far:25});sun.shadow.bias=-.0004;sun.shadow.normalBias=.02;sun.shadow.radius=4;scene.add(sun);S.sun=sun;
  const win=new THREE.RectAreaLight(0xfff1dd,3.2,2.2,2.4);win.position.set(LX+.15,1.65,-1.6);win.lookAt(2,1.2,-1.6);scene.add(win);
  const fill=new THREE.HemisphereLight(0xfff4e8,0x8a735c,.22);scene.add(fill);
  // ---------- desk (walnut top, thin satin legs)
  const walnut=pbr('black_walnut_veneer_01',[1.4,.6],{color:0x8a6a52});
  const desk=new THREE.Group();desk.position.set(.2,0,-2.45);room.add(desk);S.desk=desk;
  const top=new THREE.Mesh(new RoundedBoxGeometry(2.2,.04,.8,4,.012),walnut);top.position.y=.74;desk.add(top);
  const legM=new THREE.MeshStandardMaterial({color:0xd9d7d3,metalness:.85,roughness:.32});
  [[-1.02,-.34],[1.02,-.34],[-1.02,.34],[1.02,.34]].forEach(([x,z])=>{const l=new THREE.Mesh(new THREE.CylinderGeometry(.016,.016,.72,16),legM);l.position.set(x,.36,z);desk.add(l)});
  shadowAll(desk);
  // ---------- keyboard (61 keys) – satin aluminium chassis, glossy keys
  const kb=new THREE.Group();kb.position.set(-.05,.76,.12);desk.add(kb);S.kb=kb;
  const chassis=new THREE.Mesh(new RoundedBoxGeometry(1.0,.05,.26,4,.012),new THREE.MeshStandardMaterial({color:0xc9c9cc,metalness:.8,roughness:.38}));chassis.position.y=.025;kb.add(chassis);
  const keyW=new THREE.MeshPhysicalMaterial({color:0xfbfaf7,roughness:.22,clearcoat:.8,clearcoatRoughness:.12});
  const keyB=new THREE.MeshPhysicalMaterial({color:0x151515,roughness:.3,clearcoat:.7,clearcoatRoughness:.2});
  S.keys=[];const nW=36,ww=.0255,x0=-nW*ww/2+ww/2;
  for(let i=0;i<nW;i++){const p=new THREE.Group();p.position.set(x0+i*ww,.05,-.08);kb.add(p);const k=new THREE.Mesh(new RoundedBoxGeometry(ww-.0015,.018,.15,2,.003),keyW);k.position.set(0,.009,.075);p.add(k);S.keys.push(p)}
  const pat=[1,1,0,1,1,1,0];for(let i=0;i<nW-1;i++){if(!pat[i%7])continue;const p=new THREE.Group();p.position.set(x0+i*ww+ww/2,.068,-.08);kb.add(p);const k=new THREE.Mesh(new RoundedBoxGeometry(.014,.014,.095,2,.003),keyB);k.position.set(0,.007,.047);p.add(k);S.keys.push(p)}
  const panel=new THREE.Mesh(new THREE.BoxGeometry(.98,.003,.08),new THREE.MeshStandardMaterial({color:0x2a2a2c,roughness:.4,metalness:.3}));panel.position.set(0,.051,-.11);kb.add(panel);
  shadowAll(kb);
  // ---------- studio monitors (white cabinets, silver woofers that move)
  S.cones=[];
  const cab=new THREE.MeshPhysicalMaterial({color:0xf2f0ec,roughness:.55,clearcoat:.2});
  const coneM=new THREE.MeshStandardMaterial({color:0xb7b8bb,metalness:.6,roughness:.42});
  const surM=new THREE.MeshStandardMaterial({color:0x2b2b2d,roughness:.85});
  for(const sx of [-.88,.88]){const m=new THREE.Group();m.position.set(sx,.76,-.12);m.rotation.y=-Math.sign(sx)*.22;desk.add(m);
    const b=new THREE.Mesh(new RoundedBoxGeometry(.2,.31,.24,6,.025),cab);b.position.y=.155;m.add(b);
    const prof=[];for(let i=0;i<=12;i++){const r=.012+.058*i/12;prof.push(new THREE.Vector2(r,-.018*Math.pow(1-i/12,1.4)))}
    const cone=new THREE.Group();cone.position.set(0,.1,.121);m.add(cone);
    const c=new THREE.Mesh(new THREE.LatheGeometry(prof,64),coneM);c.rotation.x=Math.PI/2;cone.add(c);
    const cap=new THREE.Mesh(new THREE.SphereGeometry(.014,32,16,0,Math.PI*2,0,Math.PI/2),coneM);cap.rotation.x=Math.PI/2;cap.position.z=-.016;cone.add(cap);
    const sur=new THREE.Mesh(new THREE.TorusGeometry(.073,.006,12,64),surM);sur.position.set(0,.1,.12);m.add(sur);
    const tw=new THREE.Mesh(new THREE.SphereGeometry(.012,24,12,0,Math.PI*2,0,Math.PI/2),coneM);tw.rotation.x=Math.PI/2;tw.position.set(0,.245,.121);m.add(tw);
    const twr=new THREE.Mesh(new THREE.TorusGeometry(.019,.004,10,40),surM);twr.position.set(0,.245,.121);m.add(twr);
    shadowAll(m);S.cones.push(cone)}
  // ---------- phone lying on the desk (titanium frame, glass, live screen texture)
  const phone=new THREE.Group();phone.position.set(.62,.762,.16);phone.rotation.set(-Math.PI/2,0,-.28);desk.add(phone);S.phone=phone;
  const ti=new THREE.MeshStandardMaterial({color:0xcfccc6,metalness:.95,roughness:.28});
  const ph=new THREE.Mesh(new RoundedBoxGeometry(.0716,.1546,.0078,8,.009),ti);phone.add(ph);
  S.screenTex=canvasTex(720,1560,()=>{});
  const scr=new THREE.Mesh(new THREE.PlaneGeometry(.0688,.1518),new THREE.MeshPhysicalMaterial({map:S.screenTex,emissive:0xffffff,emissiveMap:S.screenTex,emissiveIntensity:.38,roughness:.12,clearcoat:.35,clearcoatRoughness:.12,metalness:0}));
  scr.position.z=.0041;phone.add(scr);
  const scrMask=new THREE.Mesh(new RoundedBoxGeometry(.0712,.1542,.0004,6,.0088),new THREE.MeshPhysicalMaterial({color:0x000000,transparent:true,opacity:0,roughness:0}));scrMask.position.z=.004;phone.add(scrMask);
  const bump=new THREE.Mesh(new RoundedBoxGeometry(.028,.028,.003,4,.006),ti);bump.position.set(-.018,.055,-.0052);phone.add(bump);
  shadowAll(phone);
  // ---------- acoustic guitar on a stand (procedural: spruce-tone top, walnut sides, real strings)
  const gtr=new THREE.Group();gtr.position.set(1.65,0,-2.25);gtr.rotation.set(0,-.55,0);room.add(gtr);S.gtr=gtr;
  const tilt=new THREE.Group();tilt.rotation.x=-.2;tilt.position.y=.08;gtr.add(tilt);S.gtrTilt=tilt;
  const sh=new THREE.Shape();const B=(y,w)=>[w,y];
  sh.moveTo(0,-.25);sh.bezierCurveTo(.2,-.25,.2,-.02,.13,.03);sh.bezierCurveTo(.11,.06,.17,.14,.15,.2);sh.bezierCurveTo(.13,.27,.02,.27,0,.26);
  sh.bezierCurveTo(-.02,.27,-.13,.27,-.15,.2);sh.bezierCurveTo(-.17,.14,-.11,.06,-.13,.03);sh.bezierCurveTo(-.2,-.02,-.2,-.25,0,-.25);
  const hole=new THREE.Path();hole.absarc(0,.07,.043,0,Math.PI*2,true);
  const top2=sh.clone();top2.holes=[hole];
  const spruce=pbr('grey_oak_veneer_01',[.9,.9],{color:0xf0d6a8,roughness:1});
  const wal=pbr('european_walnut_veneer_04',[.8,.8],{color:0xb98e6a});
  const sides=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:.095,bevelEnabled:true,bevelThickness:.004,bevelSize:.004,bevelSegments:3,curveSegments:48}),wal);sides.position.z=-.1;
  const topM=new THREE.MeshPhysicalMaterial({map:spruce.map,normalMap:spruce.normalMap,color:0xf3dcb0,roughness:.35,clearcoat:.9,clearcoatRoughness:.08});
  const topPl=new THREE.Mesh(new THREE.ShapeGeometry(top2,64),topM);topPl.position.z=.0005;
  const body=new THREE.Group();body.position.y=.55;tilt.add(body);body.add(sides,topPl);
  const inner=new THREE.Mesh(new THREE.CircleGeometry(.043,48),new THREE.MeshStandardMaterial({color:0x2a1d12,roughness:1}));inner.position.set(0,.07,-.06);body.add(inner);
  const ros=new THREE.Mesh(new THREE.RingGeometry(.046,.054,64),new THREE.MeshStandardMaterial({color:0x6b4a2e,roughness:.5}));ros.position.set(0,.07,.001);body.add(ros);
  const bridge=new THREE.Mesh(new RoundedBoxGeometry(.11,.016,.008,3,.003),new THREE.MeshStandardMaterial({color:0x3a2416,roughness:.4}));bridge.position.set(0,-.12,.005);body.add(bridge);
  const saddle=new THREE.Mesh(new THREE.BoxGeometry(.07,.002,.004),new THREE.MeshStandardMaterial({color:0xf2ece0,roughness:.3}));saddle.position.set(0,-.115,.01);body.add(saddle);
  const neck=new THREE.Mesh(new RoundedBoxGeometry(.05,.5,.024,3,.008),wal);neck.position.set(0,.5,-.01);body.add(neck);
  const fb=new THREE.Mesh(new THREE.BoxGeometry(.048,.48,.005),new THREE.MeshStandardMaterial({color:0x2b1c12,roughness:.55}));fb.position.set(0,.5,.004);body.add(fb);
  const fretM=new THREE.MeshStandardMaterial({color:0xd8d6d0,metalness:1,roughness:.25});
  for(let f=0;f<18;f++){const y=.745-.48*(1-Math.pow(2,-f/12))*1.65;if(y<.27)break;const fr=new THREE.Mesh(new THREE.BoxGeometry(.048,.0018,.0018),fretM);fr.position.set(0,y,.0075);body.add(fr)}
  const head=new THREE.Mesh(new RoundedBoxGeometry(.075,.16,.016,3,.006),wal);head.position.set(0,.83,-.012);head.rotation.x=.18;body.add(head);
  // strings: each string = 3 layered thin tubes (sharp core + 2 faint offset copies) to read as a vibrating string on camera
  S.strings=[];const strM=i=>new THREE.MeshStandardMaterial({color:i<3?0xc9a46a:0xdedcd6,metalness:1,roughness:.25,transparent:true});
  for(let i=0;i<6;i++){const x=-.0175+i*.007;const r=.0009-i*.00009;const grp=[];
    for(let k=0;k<3;k++){const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,.86,6),strM(i));m.position.set(x,.32,.0105+k*.0002);m.material.opacity=k?0:1;body.add(m);grp.push(m)}
    S.strings.push({x,grp})}
  const stand=new THREE.Mesh(new THREE.TorusGeometry(.18,.008,8,40,Math.PI),legM);stand.position.set(0,.12,-.02);stand.rotation.set(Math.PI/2+.2,0,Math.PI);gtr.add(stand);
  shadowAll(gtr);
  // ---------- large-diaphragm condenser mic on a boom stand, shock mount + pop filter
  const mic=new THREE.Group();mic.position.set(-.75,1.38,-1.35);mic.rotation.y=.5;room.add(mic);S.mic=mic;
  const nickel=new THREE.MeshPhysicalMaterial({color:0xbfbcb6,metalness:1,roughness:.34,clearcoat:.3});
  const prof=[V(0,-.1).clone(),];const lp=[];lp.push(new THREE.Vector2(0,-.105));lp.push(new THREE.Vector2(.018,-.104));lp.push(new THREE.Vector2(.022,-.095));lp.push(new THREE.Vector2(.025,-.03));lp.push(new THREE.Vector2(.0255,.02));lp.push(new THREE.Vector2(.0255,.03));lp.push(new THREE.Vector2(0,.03));
  const bodyM=new THREE.Mesh(new THREE.LatheGeometry(lp,64),nickel);mic.add(bodyM);
  const ringM=new THREE.Mesh(new THREE.CylinderGeometry(.0272,.0272,.006,64),new THREE.MeshPhysicalMaterial({color:0xe9c77a,metalness:1,roughness:.18}));ringM.position.y=.034;mic.add(ringM);
  // grille: perforated mesh (alpha-tested), two layers for real depth + visible gold capsule inside
  const dots=(bump)=>{const t=canvasTex(1024,1024,(g,w,h)=>{g.fillStyle=bump?'#fff':'#d8d5cf';g.fillRect(0,0,w,h);g.fillStyle=bump?'#000':'#3a3836';for(let y=0;y<h;y+=8)for(let x=0;x<w;x+=8){g.beginPath();g.arc(x+4+((y/8)%2)*4,y+4,2.5,0,7);g.fill()}});if(bump)t.colorSpace=THREE.NoColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(.8,.33);t.anisotropy=16;return t};
  const capsuleGeo=(r,h)=>{const raw=[];for(let i=0;i<=24;i++){const a=-Math.PI/2+i/24*Math.PI/2;raw.push(new THREE.Vector2(Math.cos(a)*r,-h/2+Math.sin(a)*r*.4+r*.4))}for(let i=1;i<=24;i++){raw.push(new THREE.Vector2(r,-h/2+r*.4+(h-r*.4)*i/24))}for(let i=1;i<=24;i++){const a=i/24*Math.PI/2;raw.push(new THREE.Vector2(Math.cos(a)*r,h/2+Math.sin(a)*r))}
   const d=[0];for(let i=1;i<raw.length;i++)d.push(d[i-1]+raw[i].distanceTo(raw[i-1]));const pts=[];const n=80;let j=0;for(let k=0;k<=n;k++){const tl=d[d.length-1]*k/n;while(j<raw.length-2&&d[j+1]<tl)j++;const f=(tl-d[j])/(d[j+1]-d[j]||1);pts.push(raw[j].clone().lerp(raw[j+1],f))}return new THREE.LatheGeometry(pts,128)};
  const gr1=new THREE.Mesh(capsuleGeo(.027,.05),new THREE.MeshPhysicalMaterial({map:dots(false),bumpMap:dots(true),bumpScale:1.2,metalness:.95,roughness:.38}));gr1.position.y=.062;mic.add(gr1);
  const core=new THREE.Mesh(capsuleGeo(.0236,.046),new THREE.MeshStandardMaterial({color:0x1f1e1d,roughness:.7,metalness:.3}));core.position.y=.062;mic.add(core);
  const caps=new THREE.Mesh(new THREE.CylinderGeometry(.0172,.0172,.0015,64),new THREE.MeshPhysicalMaterial({color:0xd8b25a,metalness:1,roughness:.22}));
  const capRing=new THREE.Mesh(new THREE.TorusGeometry(.0178,.0012,8,64),nickel);
  const frameRing=new THREE.Mesh(new THREE.TorusGeometry(.0272,.0016,10,96),nickel);frameRing.rotation.x=Math.PI/2;frameRing.position.y=.062;
  // shock mount
  const smM=new THREE.MeshStandardMaterial({color:0x2c2c2e,metalness:.6,roughness:.45});
  const sm=new THREE.Mesh(new THREE.TorusGeometry(.048,.0035,10,64),smM);sm.rotation.x=Math.PI/2;sm.position.y=-.04;mic.add(sm);
  const sm2=sm.clone();sm2.position.y=-.085;mic.add(sm2);
  const band=new THREE.MeshStandardMaterial({color:0x1d1d1d,roughness:.7});
  for(let i=0;i<4;i++){const a=i/4*Math.PI*2+.4;for(const y of [-.04,-.085]){const b=new THREE.Mesh(new THREE.CylinderGeometry(.0012,.0012,.03,6),band);b.position.set(Math.cos(a)*.036,y,Math.sin(a)*.036);b.rotation.z=Math.PI/2;b.rotation.y=-a;mic.add(b)}}
  const yoke=new THREE.Mesh(new THREE.CylinderGeometry(.006,.006,.25,12),smM);yoke.position.set(0,-.2,0);mic.add(yoke);
  const boom=new THREE.Mesh(new THREE.CylinderGeometry(.009,.009,1.5,12),legM);boom.position.set(0,-.32,-.55);boom.rotation.x=1.15;mic.add(boom);
  const pole=new THREE.Mesh(new THREE.CylinderGeometry(.012,.012,1.3,12),legM);pole.position.set(0,-.95,-1.2);mic.add(pole);
  const baseS=new THREE.Mesh(new THREE.CylinderGeometry(.16,.17,.02,48),legM);baseS.position.set(0,-1.41,-1.2);mic.add(baseS);
  // pop filter: thin ring + fine gauze (semi-transparent) on a gooseneck
  const gauze=canvasTex(512,512,(g,w,h)=>{g.fillStyle='rgba(20,20,22,.0)';g.fillRect(0,0,w,h);g.strokeStyle='rgba(20,20,22,.55)';g.lineWidth=1;for(let i=0;i<w;i+=3){g.beginPath();g.moveTo(i,0);g.lineTo(i,h);g.stroke();g.beginPath();g.moveTo(0,i);g.lineTo(w,i);g.stroke()}});
  const pop=new THREE.Group();pop.position.set(0,.06,.14);pop.visible=false;mic.add(pop);S.pop=pop;
  const popRing=new THREE.Mesh(new THREE.TorusGeometry(.075,.004,10,72),smM);pop.add(popRing);
  const popG=new THREE.Mesh(new THREE.CircleGeometry(.074,64),new THREE.MeshStandardMaterial({map:gauze,transparent:true,opacity:.85,roughness:1,side:THREE.DoubleSide,depthWrite:false}));pop.add(popG);
  const goose=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(0,-.075,0),V(0,-.14,-.03),V(0,-.2,-.12),V(0,-.24,-.25)]),24,.003,8),smM);pop.add(goose);
  shadowAll(mic);popG.castShadow=false;
  S.micHead=new THREE.Vector3();
  // ---------- CC0 furniture / plants (Poly Haven)
  const gl=new GLTFLoader();const load=async(n,p,r,s)=>{const g=(await gl.loadAsync(`assets/${n}/${n}.gltf`)).scene;g.position.set(...p);g.rotation.y=r;g.scale.setScalar(s);shadowAll(g);room.add(g);return g};
  S.plant=await load('potted_plant_02',[-2.15,0,-2.4],.4,1.35);
  S.chair=await load('mid_century_lounge_chair',[2.6,0,-.6],-2.0,1);
  S.lamp=await load('desk_lamp_arm_01',[-.75,.76,-2.7],.6,1);
  return S;
}

// ---------- reusable kit for new stories (added 18 Dec 2026) ----------
// Laptop (MacBook-like, aluminium, live screen canvas). Returns {group, screenTex, lid}. Size in metres (14").
export function makeLaptop(THREE_, {color=0xc9c8c6,open=1.92}={}){const T=THREE;const g=new T.Group();
  const alu=new T.MeshStandardMaterial({color,metalness:.85,roughness:.34});
  const base=new T.Mesh(new RoundedBoxGeometry(.312,.0145,.221,6,.006),alu);base.position.y=.00725;g.add(base);
  const well=new T.Mesh(new T.BoxGeometry(.28,.001,.112),new T.MeshStandardMaterial({color:0x2a2a2c,roughness:.7}));well.position.set(0,.0146,-.035);g.add(well);
  const keyM=new T.MeshStandardMaterial({color:0x151516,roughness:.55});const kg=new RoundedBoxGeometry(.0155,.0018,.0155,2,.002);
  const kim=new T.InstancedMesh(kg,keyM,78);let n=0;const M=new T.Matrix4();for(let r=0;r<6;r++)for(let c=0;c<13;c++){M.makeTranslation(-.122+c*.0203,.0157,-.083+r*.0193);kim.setMatrixAt(n++,M)}g.add(kim);
  const pad=new T.Mesh(new RoundedBoxGeometry(.13,.0006,.082,3,.004),new T.MeshStandardMaterial({color,metalness:.6,roughness:.25}));pad.position.set(0,.0147,.058);g.add(pad);
  const lid=new T.Group();lid.position.set(0,.0145,-.1095);g.add(lid);
  const back=new T.Mesh(new RoundedBoxGeometry(.312,.21,.006,6,.006),alu);back.position.set(0,.105,-.003);lid.add(back);
  const bez=new T.Mesh(new RoundedBoxGeometry(.306,.204,.001,6,.006),new T.MeshStandardMaterial({color:0x0b0b0c,roughness:.3}));bez.position.set(0,.105,.0005);lid.add(bez);
  const screenTex=canvasTex(1600,1000,()=>{});
  const scr=new T.Mesh(new T.PlaneGeometry(.296,.185),new T.MeshPhysicalMaterial({map:screenTex,emissive:0xffffff,emissiveMap:screenTex,emissiveIntensity:.5,roughness:.12,clearcoat:.35,clearcoatRoughness:.1}));scr.position.set(0,.108,.0012);lid.add(scr);
  lid.rotation.x=-(open-Math.PI/2);shadowAll(g);return {group:g,screenTex,lid}}
// Phone builder (same look as the Lyria phone) for extra phones in a story
export function makePhone(){const T=THREE;const phone=new T.Group();const ti=new T.MeshStandardMaterial({color:0xcfccc6,metalness:.95,roughness:.28});
  phone.add(new T.Mesh(new RoundedBoxGeometry(.0716,.1546,.0078,8,.009),ti));const screenTex=canvasTex(720,1560,()=>{});
  const scr=new T.Mesh(new T.PlaneGeometry(.0688,.1518),new T.MeshPhysicalMaterial({map:screenTex,emissive:0xffffff,emissiveMap:screenTex,emissiveIntensity:.38,roughness:.12,clearcoat:.35,clearcoatRoughness:.12}));scr.position.z=.0041;phone.add(scr);
  const bump=new T.Mesh(new RoundedBoxGeometry(.028,.028,.003,4,.006),ti);bump.position.set(-.018,.055,-.0052);phone.add(bump);shadowAll(phone);return {group:phone,screenTex}}
// Load any Poly Haven CC0 model that you downloaded into assets/<id>/<id>.gltf
export async function loadPH(id,pos,rotY=0,scale=1){const g=(await new GLTFLoader().loadAsync(`assets/${id}/${id}.gltf`)).scene;g.position.set(...pos);g.rotation.y=rotY;g.scale.setScalar(scale);shadowAll(g);return g}
