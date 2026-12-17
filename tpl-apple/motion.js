// Apple-style micro-interactions for our 1080x1920 videos (driven by renderAt(t), deterministic, no CSS transitions).
// From Mikkel's reference (17 Dec 2026): toggle squash, hold to confirm, magnetic button, tap pill glide,
// skeleton handoff, button to progress, origin-aware menu, search expand, velocity tilt, liquid heart.
// Usage: const c=AM.toggle(parentEl,{x,y}); then every frame c.at(t - startTime). Each component also has .el.
(function(){
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),seg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,x)=>a+(b-a)*x;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
// damped spring step response 0->1 (Apple-like: response ~.35-.5 s, damping .7-.85)
function spring(t,resp=.42,damp=.78){if(t<=0)return 0;const w=2*Math.PI/resp,z=damp;if(z>=1)return 1-Math.exp(-w*t)*(1+w*t);
  const wd=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*t)*(Math.cos(wd*t)+z*w/wd*Math.sin(wd*t))}
// spring from a to b starting at t0
const sp=(t,t0,a,b,resp,damp)=>L(a,b,spring(t-t0,resp,damp));
const C={blue:'#0071e3',green:'#34c759',red:'#ff3b30',ink:'#1d1d1f',gray:'#86868b',line:'#e5e5ea',card:'#ffffff',bg:'#f5f5f7'};
function mk(parent,css,html=''){const e=document.createElement('div');e.style.cssText='position:absolute;box-sizing:border-box;'+css;e.innerHTML=html;parent.appendChild(e);return e}
function card(parent,o){return mk(parent,`left:${o.x}px;top:${o.y}px;width:${o.w||640}px;height:${o.h||400}px;border-radius:${o.r||48}px;background:#fff;
  box-shadow:0 1px 0 rgba(0,0,0,.04),0 24px 60px rgba(0,0,0,.10),0 6px 16px rgba(0,0,0,.05);overflow:hidden;font-family:AF,Inter,sans-serif;color:${C.ink}`)}
// pointer like iPadOS: soft gray dot that shrinks on press
function cursor(parent){const e=mk(parent,'left:0;top:0;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgba(60,60,67,.32);backdrop-filter:blur(2px);z-index:9');
  return {el:e,set(x,y,press=0,vis=1){e.style.transform=`translate(${x}px,${y}px) scale(${1-press*.25})`;e.style.opacity=vis}}}

// 1) Toggle squash: knob stretches while sliding, lands round (with tiny overshoot), track fills green
function toggle(parent,o){const c=card(parent,o);const W=o.tw||260,H=W*.6,kx=(o.w||640)/2-W/2,ky=(o.h||400)/2-H/2;
  const tr=mk(c,`left:${kx}px;top:${ky}px;width:${W}px;height:${H}px;border-radius:${H}px;background:${C.line}`);
  const kn=mk(tr,`left:${H*.07}px;top:${H*.07}px;width:${H*.86}px;height:${H*.86}px;border-radius:${H}px;background:#fff;box-shadow:0 6px 14px rgba(0,0,0,.18),0 1px 2px rgba(0,0,0,.12)`);
  const cur=cursor(c);
  return {el:c,at(t){const p=spring(t-.5,.45,.72);const travel=W-H;const v=Math.max(0,Math.sin(cl((t-.5)/.32)*Math.PI));
    const stretch=1+.42*v;kn.style.width=(H*.86*stretch)+'px';kn.style.left=(H*.07+travel*p-(H*.86*(stretch-1))*cl(p))+'px';
    kn.style.transform=`scaleY(${1-.08*v})`;tr.style.background=`color-mix(in srgb, ${C.green} ${Math.round(cl(p)*100)}%, ${C.line})`;
    cur.set(kx+W*.35+travel*.3,ky+H*.6,t>.4&&t<.62?1:0,cl(1-seg(t,1.4,1.7)))}}}
// 2) Hold to confirm: red fill grows while held; early release drains back; full hold -> confirmed
function hold(parent,o){const c=card(parent,o);const bw=420,bh=104,bx=((o.w||640)-bw)/2,by=((o.h||400)-bh)/2;
  const b=mk(c,`left:${bx}px;top:${by}px;width:${bw}px;height:${bh}px;border-radius:${bh}px;background:#ffecec;overflow:hidden`);
  const f=mk(b,`left:0;top:0;height:100%;width:0;background:${C.red}`);
  const lb=mk(b,`inset:0;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:38px;color:${C.red};letter-spacing:-.5px`,'Hold to delete');
  const cur=cursor(c);const H1=o.early??.55; // first press released early at this hold time, then full hold
  return {el:c,at(t){let fill=0,pr=0;const a1=.3,a2=1.6,full=1.1;
    if(t<a1+H1){fill=seg(t,a1,a1+full);pr=t>a1?1:0}else if(t<a2){const k=seg(H1/full,0,1);fill=k*(1-eo(seg(t,a1+H1,a1+H1+.45)))}
    else{fill=seg(t,a2,a2+full);pr=t<a2+full+.05?1:0}
    const done=t>a2+full;f.style.width=(fill*bw)+'px';b.style.transform=`scale(${1-pr*.035+(done?.04*Math.max(0,Math.sin(seg(t,a2+full,a2+full+.35)*Math.PI)):0)})`;
    lb.textContent=done?'✓ Deleted':'Hold to delete';lb.style.color=fill>.55||done?'#fff':C.red;if(done){f.style.width=bw+'px'}
    cur.set(bx+bw*.5,by+bh*.62,pr,cl(1-seg(t,a2+full+.2,a2+full+.5)))}}}
// 3) Magnetic button: button leans toward the cursor, label leans further
function magnet(parent,o){const c=card(parent,o);const bw=330,bh=100,cx=(o.w||640)/2,cy=(o.h||400)/2;
  const b=mk(c,`left:${cx-bw/2}px;top:${cy-bh/2}px;width:${bw}px;height:${bh}px;border-radius:${bh}px;background:${C.ink};box-shadow:0 14px 30px rgba(0,0,0,.22)`);
  const lb=mk(b,`inset:0;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:36px`,'Get started →');
  const cur=cursor(c);
  return {el:c,at(t){const a=t*2.1;const px=cx+Math.cos(a)*190,py=cy+Math.sin(a*1.3)*110;
    const dx=px-cx,dy=py-cy,d=Math.hypot(dx,dy),pull=cl(1-d/300)*.22+.06;const ease=spring(t,.5,.8);
    b.style.transform=`translate(${dx*pull*ease}px,${dy*pull*ease}px)`;lb.style.transform=`translate(${dx*pull*.7*ease}px,${dy*pull*.7*ease}px)`;cur.set(px,py)}}}
// 4) Tap pill glide: the leading edge moves first, the trailing edge catches up
function pill(parent,o){const c=card(parent,o);const labels=o.labels||['Day','Week','Month','Year'];const sw=130,sh=76,n=labels.length,gx=((o.w||640)-sw*n)/2,gy=((o.h||400)-sh)/2;
  const bar=mk(c,`left:${gx-8}px;top:${gy-8}px;width:${sw*n+16}px;height:${sh+16}px;border-radius:${sh}px;background:#eeeef0`);
  const p=mk(c,`top:${gy}px;height:${sh}px;border-radius:${sh}px;background:#fff;box-shadow:0 4px 12px rgba(0,0,0,.12)`);
  labels.forEach((l,i)=>mk(c,`left:${gx+i*sw}px;top:${gy}px;width:${sw}px;height:${sh}px;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:30px;color:${C.ink}`,l));
  const cur=cursor(c);const seq=o.seq||[[0,0],[.5,3],[1.5,1]];
  return {el:c,at(t){let from=0,to=0,t0=0;for(const [tt,i] of seq){if(t>=tt){from=to;to=i;t0=tt}}
    const fwd=to>=from;const lead=spring(t-t0,.32,.8),trail=spring(t-t0-.09,.5,.82);
    const l0=gx+from*sw,l1=gx+to*sw;const left=L(l0,l1,fwd?trail:lead),right=L(l0+sw,l1+sw,fwd?lead:trail);
    p.style.left=left+'px';p.style.width=(right-left)+'px';cur.set(gx+to*sw+sw/2,gy+sh*.7,(t-t0)<.12&&t0>0?1:0)}}}
// 5) Skeleton handoff: the shimmer sweep itself reveals the real content (no hard swap)
function skeleton(parent,o,content){const c=card(parent,o);const w=o.w||640,h=o.h||400;
  const real=mk(c,'inset:0',content||`<div style="position:absolute;left:36px;top:36px;right:36px;height:${h*.5}px;border-radius:28px;background:linear-gradient(135deg,#ff9f0a,#ff375f)"></div>
   <div style="position:absolute;left:36px;top:${h*.5+60}px;font-weight:800;font-size:38px">New track ready</div><div style="position:absolute;left:36px;top:${h*.5+110}px;font-size:28px;color:${C.gray};font-weight:500">3:42 · made from your hum</div>`);
  const sk=mk(c,'inset:0;background:#fff',`<div style="position:absolute;left:36px;top:36px;right:36px;height:${h*.5}px;border-radius:28px;background:#ececf0"></div>
   <div style="position:absolute;left:36px;top:${h*.5+62}px;width:55%;height:34px;border-radius:17px;background:#ececf0"></div><div style="position:absolute;left:36px;top:${h*.5+112}px;width:38%;height:26px;border-radius:13px;background:#f1f1f4"></div>`);
  const sh=mk(c,`top:0;bottom:0;width:${w*.5}px;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.85),rgba(255,255,255,0))`);
  return {el:c,at(t){const loop=(t%1.1)/1.1;const reveal=eio(seg(t,1.2,2.0));const x=t<1.2?L(-w*.5,w,loop):L(-w*.5,w*1.1,reveal);
    sh.style.left=x+'px';sk.style.clipPath=t<1.2?'none':`inset(0 0 0 ${cl((x+w*.25)/w)*100}%)`;}}}
// 6) Button to progress: the button becomes the bar, fills, then turns back into a button
function progress(parent,o){const c=card(parent,o);const cx=(o.w||640)/2,cy=(o.h||400)/2;const bw=260,bh=96,pw=480,ph=14;
  const b=mk(c,`overflow:hidden;background:${C.ink}`);const fl=mk(b,`left:0;top:0;bottom:0;background:${C.blue}`);
  const lb=mk(b,`inset:0;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:34px;white-space:nowrap`,'Upload ↑');
  const pc=mk(c,`left:${cx+pw/2-70}px;top:${cy+20}px;width:70px;text-align:right;font-weight:600;font-size:26px;color:${C.gray}`);
  return {el:c,at(t){const m=spring(t-.35,.45,.85),back=spring(t-2.0,.45,.75);const k=cl(m-back);
    const w=L(bw,pw,k),h=L(bh,ph,k),r=h/2;b.style.left=(cx-w/2)+'px';b.style.top=(cy-h/2)+'px';b.style.width=w+'px';b.style.height=h+'px';b.style.borderRadius=r+'px';
    b.style.background=k>.5?'#e5e5ea':C.ink;const p=eo(seg(t,.65,1.9));fl.style.width=(k>.3?p*100:0)+'%';fl.style.opacity=k>.3?1:0;
    lb.style.opacity=cl(1-k*3)+cl(back*1.5-0.5);lb.textContent=t>2?'Done ✓':'Upload ↑';if(t>2){b.style.background=k<.5?C.green:'#e5e5ea'}
    pc.textContent=k>.6?Math.round(p*100)+'%':'';}}}
// 7) Origin-aware menu: grows out of the button you pressed, items stagger in
function menu(parent,o){const c=card(parent,o);const W=o.w||640;const bx=W-110,by=40;
  const btn=mk(c,`left:${bx}px;top:${by}px;width:70px;height:70px;border-radius:35px;background:#f2f2f4;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:30px;color:${C.gray};letter-spacing:2px`,'•••');
  const items=o.items||['Rename','Duplicate','Share link','Move to…','Delete'];
  const m=mk(c,`left:${bx-270}px;top:${by+80}px;width:330px;border-radius:26px;background:rgba(255,255,255,.96);box-shadow:0 20px 50px rgba(0,0,0,.18),0 0 0 1px rgba(0,0,0,.05);transform-origin:300px -20px;padding:10px 0`,
   items.map((s,i)=>`<div style="padding:12px 28px;font-size:28px;font-weight:600;color:${i===items.length-1?C.red:C.ink}">${s}</div>`).join(''));
  const its=[...m.children];const cur=cursor(c);
  return {el:c,at(t){const k=spring(t-.45,.42,.74);m.style.transform=`scale(${L(.15,1,k)})`;m.style.opacity=cl(k*2.5);
    its.forEach((e,i)=>{const q=spring(t-.52-i*.045,.4,.8);e.style.transform=`translateY(${(1-q)*-14}px)`;e.style.opacity=cl(q*1.5)});
    btn.style.transform=`scale(${t>.35&&t<.55?.9:1})`;cur.set(bx+35,by+40,t>.35&&t<.55?1:0,cl(seg(t,0,.2)))}}}
// 8) Search expand: the icon unrolls into the field and slides aside, then text types
function search(parent,o){const c=card(parent,o);const cx=(o.w||640)/2,cy=(o.h||400)/2,FW=520,FH=86;const q=o.query||'lo-fi beat from my hum';
  const f=mk(c,`top:${cy-FH/2}px;height:${FH}px;border-radius:${FH}px;background:#f2f2f4;overflow:hidden`);
  const ic=mk(c,`top:${cy-20}px;width:40px;height:40px`,`<svg viewBox="0 0 40 40" width="40" height="40"><circle cx="17" cy="17" r="11" fill="none" stroke="${C.ink}" stroke-width="4"/><path d="M25 25l9 9" stroke="${C.ink}" stroke-width="4" stroke-linecap="round"/></svg>`);
  const tx=mk(c,`top:${cy-22}px;font-size:32px;font-weight:500;color:${C.ink};white-space:nowrap`);
  return {el:c,at(t){const k=spring(t-.3,.5,.82);const w=L(FH,FW,k);f.style.left=(cx-w/2)+'px';f.style.width=w+'px';
    const il=L(cx-20,cx-FW/2+26,k);ic.style.left=il+'px';const n=Math.floor(cl(seg(t,.9,2.0))*q.length);
    tx.style.left=(cx-FW/2+84)+'px';tx.innerHTML=n?q.slice(0,n)+(Math.floor(t*3)%2?'':'<span style="color:'+C.blue+'">|</span>'):'<span style="color:#a1a1a6">Search</span>';tx.style.opacity=cl(seg(t,.55,.8))}}}
// 9) Velocity tilt: the value bubble swings with how fast you drag
function tilt(parent,o){const c=card(parent,o);const W=o.w||640,H=o.h||400,x0=70,x1=W-70,y=H*.62;
  mk(c,`left:${x0}px;top:${y-4}px;width:${x1-x0}px;height:8px;border-radius:4px;background:#e5e5ea`);const fl=mk(c,`left:${x0}px;top:${y-4}px;height:8px;border-radius:4px;background:${C.ink}`);
  const th=mk(c,`top:${y-22}px;width:44px;height:44px;margin-left:-22px;border-radius:50%;background:#fff;box-shadow:0 4px 12px rgba(0,0,0,.25)`);
  const bub=mk(c,`top:${y-140}px;width:110px;height:74px;margin-left:-55px;border-radius:22px;background:${C.ink};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:34px;transform-origin:50% 120%`);
  const pos=t=>{const a=eio(seg(t,.3,1.0)),b=eio(seg(t,1.3,1.7)),c2=eio(seg(t,2.0,2.8));return .15+.6*a-.35*b+.4*c2};
  return {el:c,at(t){const p=pos(t),v=(pos(t)-pos(t-1/30))*30;let ang=0;for(let i=1;i<10;i++){const tt=t-i/30;const vv=(pos(tt)-pos(tt-1/30))*30;ang+=vv*Math.exp(-i*.35)*Math.cos(i*.9)}
    const x=L(x0,x1,p);th.style.left=x+'px';fl.style.width=(x-x0)+'px';bub.style.left=x+'px';bub.style.transform=`rotate(${cl(-(v*.6+ang*.3)*28,-24,24)}deg)`;bub.textContent=Math.round(p*100)}}}
// 10) Liquid heart: fills like liquid in glass, sloshes, then settles
function heart(parent,o){const c=card(parent,o);const S=o.size||170,cx=(o.w||640)/2,cy=(o.h||400)/2;const id='hc'+Math.floor(Math.random()*1e6);
  const path='M50 88C22 68 6 52 6 32 6 18 17 8 30 8c9 0 16 5 20 12 4-7 11-12 20-12 13 0 24 10 24 24 0 20-16 36-44 56z';
  const e=mk(c,`left:${cx-S/2}px;top:${cy-S/2}px;width:${S}px;height:${S}px`,`<svg viewBox="0 0 100 96" width="${S}" height="${S}" style="overflow:visible"><defs><clipPath id="${id}"><path d="${path}"/></clipPath></defs>
   <g clip-path="url(#${id})"><path class="lq" fill="${C.red}" d=""/><path class="lq2" fill="#ff6b61" opacity=".6" d=""/></g><path d="${path}" fill="none" stroke="${C.ink}" stroke-width="4.5" stroke-linejoin="round"/></svg>`);
  const lq=e.querySelector('.lq'),lq2=e.querySelector('.lq2');const cur=cursor(c);
  const wave=(lvl,amp,ph)=>{let d=`M-5 110L-5 ${lvl}`;for(let x=-5;x<=105;x+=5)d+=`L${x} ${lvl+Math.sin(x*.09+ph)*amp+(x-50)*amp*.04}`;return d+'L105 110Z'};
  return {el:c,at(t){const tap=.4;const fill=eo(seg(t,tap,tap+.9));const lvl=L(100,4,fill);const slosh=t>tap?Math.exp(-(t-tap)*1.8)*9:0;
    lq.setAttribute('d',wave(lvl,slosh*Math.sin((t-tap)*9),t*7));lq2.setAttribute('d',wave(lvl-3,slosh*.8*Math.sin((t-tap)*9+1),t*7+2));
    const pop=t>tap?1+.12*Math.sin(cl((t-tap)/.35)*Math.PI)*Math.exp(-(t-tap)*2):1;e.style.transform=`scale(${pop})`;cur.set(cx+S*.2,cy+S*.25,t>tap-.08&&t<tap+.12?1:0,cl(1-seg(t,1.0,1.3)))}}}
window.AM={spring,sp,C,card,cursor,toggle,hold,magnet,pill,skeleton,progress,menu,search,tilt,heart};
})();

// ===== Apple motion system (Mikkel's spec, 17 Dec 2026) =====
(function(){
const MS={spring:{stiffness:260,damping:28,mass:1},
  easing:{standard:[0.22,1,0.36,1],cinematic:[0.65,0,0.35,1],reveal:[0.16,1,0.3,1]},
  duration:{microInteraction:.18,buttonPress:.25,shapeMorph:.45,textReveal:.65,sceneTransition:1.2,cinematicReveal:1.8},
  button:{initialScale:.96,activeScale:.94,finalScale:1,cornerRadius:999},
  glass:{opacity:.12,backgroundBlur:28,saturation:1.6,borderOpacity:.28,highlightOpacity:.35},
  typography:{letterSpacing:-.045,lineHeight:1.05,revealOffset:24,staggerDelay:.06},
  depth:{foregroundMovement:1,middleGroundMovement:.55,backgroundMovement:.2}};
// physical spring (stiffness/damping/mass) step response 0->1, closed form
function springP(t,s=MS.spring){if(t<=0)return 0;const w0=Math.sqrt(s.stiffness/s.mass),z=s.damping/(2*Math.sqrt(s.stiffness*s.mass));
  if(z<1){const wd=w0*Math.sqrt(1-z*z);return 1-Math.exp(-z*w0*t)*(Math.cos(wd*t)+z*w0/wd*Math.sin(wd*t))}
  return 1-Math.exp(-w0*t)*(1+w0*t)}
// cubic-bezier easing (CSS semantics)
function bez(p){const [x1,y1,x2,y2]=p;const cx=3*x1,bx=3*(x2-x1)-cx,ax=1-cx-bx,cy=3*y1,by=3*(y2-y1)-cy,ay=1-cy-by;
  const X=u=>((ax*u+bx)*u+cx)*u,Y=u=>((ay*u+by)*u+cy)*u,dX=u=>(3*ax*u+2*bx)*u+cx;
  return x=>{if(x<=0)return 0;if(x>=1)return 1;let u=x;for(let i=0;i<8;i++){const e=X(u)-x;const d=dX(u);if(Math.abs(e)<1e-6||Math.abs(d)<1e-6)break;u-=e/d}return Y(u)}}
const E={standard:bez(MS.easing.standard),cinematic:bez(MS.easing.cinematic),reveal:bez(MS.easing.reveal)};
// button press: 0.96 -> active 0.94 (microInteraction) -> spring back to 1
function press(t,t0){const b=MS.button;if(t<t0-.08)return 1;if(t<t0)return 1-(1-b.initialScale)*((t-(t0-.08))/.08);
  if(t<t0+MS.duration.microInteraction)return b.initialScale+(b.activeScale-b.initialScale)*E.standard((t-t0)/MS.duration.microInteraction);
  return b.activeScale+(b.finalScale-b.activeScale)*springP(t-t0-MS.duration.microInteraction)}
// animated checkmark path (stroke draw)
function checkSVG(size=40,col='#34c759'){return `<svg class="ck" width="${size}" height="${size}" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="${col}"/><path d="M12 20.5l5.5 5.5L28.5 14" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="30" stroke-dashoffset="30"/></svg>`}
function checkAt(root,t,t0){const s=root.querySelector('.ck');if(!s)return;const k=springP(t-t0);s.style.transform=`scale(${.4+.6*k})`;s.querySelector('path').setAttribute('stroke-dashoffset',30*(1-E.reveal(Math.min(1,Math.max(0,(t-t0-.08)/.35)))))}
// monochrome SF-style icons
const IC={mic:'<path d="M20 6a5 5 0 0 1 5 5v8a5 5 0 0 1-10 0v-8a5 5 0 0 1 5-5zM11 19a9 9 0 0 0 18 0M20 28v6"/>',
 wave:'<path d="M6 20h2M11 14v12M16 9v22M21 13v14M26 16v8M31 11v18M35 19v2"/>',
 swap:'<path d="M8 14h22l-5-5M32 26H10l5 5"/>',tag:'<path d="M7 7h12l14 14-12 12L7 19zM13 13h.01"/>',
 shield:'<path d="M20 5l12 5v9c0 8-5 13-12 16-7-3-12-8-12-16v-9z"/>',heart:'<path d="M20 32C9 25 5 19 5 13a7 7 0 0 1 15-3 7 7 0 0 1 15 3c0 6-4 12-15 19z"/>',
 more:'<path d="M11 20h.01M20 20h.01M29 20h.01"/>',sparkle:'<path d="M20 6l3 9 9 3-9 3-3 9-3-9-9-3 9-3z"/>'};
function icon(n,size=40,col='#1d1d1f',sw=3.2){return `<svg width="${size}" height="${size}" viewBox="0 0 40 40" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round">${IC[n]}</svg>`}
Object.assign(window.AM,{MS,springP,bez,E,press,checkSVG,checkAt,icon});
})();
