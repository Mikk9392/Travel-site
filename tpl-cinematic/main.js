import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {GTAOPass} from 'three/addons/postprocessing/GTAOPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {buildSet,V} from './scene.js';
import {Film} from './film.js';
await document.fonts.load('500 90px SF');await document.fonts.load('600 30px AF');
const W=1080,H=1920;
const renderer=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true});
const DPR=window.devicePixelRatio||1;renderer.setPixelRatio(DPR);renderer.setSize(W,H,false);
renderer.toneMapping=THREE.AgXToneMapping;renderer.toneMappingExposure=1.05;renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
const scene=new THREE.Scene();
const camera=new THREE.PerspectiveCamera(32,W/H,.01,80);
const S=await buildSet(scene,renderer);
const composer=new EffectComposer(renderer);composer.setPixelRatio(DPR);composer.setSize(W,H);
composer.addPass(new RenderPass(scene,camera));
const ao=new GTAOPass(scene,camera,W,H);ao.blendIntensity=.85;ao.updateGtaoMaterial({radius:.35,distanceFallOff:1,thickness:1});composer.addPass(ao);window.__ao=ao;
const bokeh=new BokehPass(scene,camera,{focus:2,aperture:.004,maxblur:.008});composer.addPass(bokeh);
composer.addPass(new OutputPass());
const film=new Film(scene,camera,S,THREE);
window.renderAt=function(t){
  const st=film.at(t);
  camera.position.copy(st.pos);camera.up.set(0,1,0);camera.lookAt(st.target);if(st.fov){camera.fov=st.fov;camera.updateProjectionMatrix()}
  bokeh.uniforms.focus.value=st.focus;bokeh.uniforms.aperture.value=st.aperture;bokeh.uniforms.maxblur.value=st.maxblur??.01;
  ao.enabled=window.AO!==false;
  composer.render();film.ui(t);grain(t);
};
const gr=document.getElementById('grain').getContext('2d');const gid=gr.createImageData(540,960);
function grain(t){let s2=Math.floor(t*30*7919)%2147483647+1;const d=gid.data;for(let i=0;i<d.length;i+=4){s2=(s2*16807)%2147483647;const v=(s2&255);d[i]=d[i+1]=d[i+2]=v;d[i+3]=255}gr.putImageData(gid,0,0)}
window.__scene=scene;window.__S=S;window.__kit=await import('./scene.js');window.ready=true;
