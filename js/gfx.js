// Рендер: материалы, постобработка, частицы, боевые эффекты.
import * as THREE from './vendor/three.module.min.js';
export { THREE };

export const U = { time: { value: 0 }, playerV: { value: new THREE.Vector3(0, 0, 20) }, rim: { value: new THREE.Color('#ffe0d0') } };
export const isTouch = matchMedia('(pointer:coarse)').matches;

const NOISE = `
float ss(float a,float b,float x){float q=clamp((x-a)/(b-a),0.,1.);return q*q*(3.-2.*q);}
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
vec3 nacre(float t){return vec3(.80,.74,.78)+vec3(.22,.20,.22)*cos(6.2832*(t+vec3(0.,.36,.64)));}`;

// ─── Мультяшный материал с ободком, свечением и перламутром ─────────────
const grad = new THREE.DataTexture(new Uint8Array([70, 118, 205, 255, 255]), 5, 1, THREE.RedFormat);
grad.minFilter = grad.magFilter = THREE.LinearFilter; grad.needsUpdate = true;

export function toon(opts = {}) {
  const m = new THREE.MeshToonMaterial({ color: opts.color ?? '#ffffff', vertexColors: opts.vc !== false, gradientMap: grad, side: opts.side ?? THREE.DoubleSide, map: opts.map ?? null });
  m.userData.u = { uFlash: { value: 0 }, uFlashC: { value: new THREE.Color('#ffffff') }, uDis: { value: 0 }, uTint: { value: new THREE.Color('#ffffff') }, uGlow: { value: 1 } };
  const sway = opts.sway || 0, fade = !!opts.fade, detail = !!opts.detail, noFx = !!opts.noFx;
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, m.userData.u, { uTime: U.time, uPV: U.playerV, uRim: U.rim });
    s.vertexShader = s.vertexShader
      .replace('#include <common>', `#include <common>\n${noFx ? '' : 'attribute float fx;'} varying float vFx; varying vec3 vWp; varying float vHy; uniform float uTime;`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        vFx=${noFx ? '0.' : 'fx'}; vHy=position.y;
        ${sway ? `{ vec3 ip=vec3(0.);
          #ifdef USE_INSTANCING
          ip=vec3(instanceMatrix[3][0],0.,instanceMatrix[3][2]);
          #endif
          float k=max(position.y,0.); float w=sin(uTime*1.3+ip.x*.35+ip.z*.2)+.5*sin(uTime*2.7+ip.x);
          transformed.x+=w*${sway.toFixed(4)}*k*k; transformed.z+=w*${(sway * .6).toFixed(4)}*k*k; }` : ''}`)
      .replace('#include <project_vertex>', `#include <project_vertex>
        vec4 wpp=vec4(transformed,1.);
        #ifdef USE_INSTANCING
        wpp=instanceMatrix*wpp;
        #endif
        vWp=(modelMatrix*wpp).xyz;`);
    s.fragmentShader = s.fragmentShader
      .replace('#include <common>', `#include <common>\nvarying float vFx; varying vec3 vWp; varying float vHy; uniform float uTime,uFlash,uDis,uGlow; uniform vec3 uFlashC,uRim,uPV,uTint;${NOISE}`)
      .replace('#include <clipping_planes_fragment>', `#include <clipping_planes_fragment>
        ${fade ? `{ float d=vViewPosition.z; vec2 a=-vViewPosition.xy/d, b=uPV.xy/uPV.z; float r=length((a-b)*vec2(1.,.8));
          if(d<uPV.z-1.2){ float k=ss(.085,.21,r); if(k<h21(gl_FragCoord.xy)*.98) discard; } }` : ''}
        if(uDis>0.){ float n=vn(vWp.xz*5.+vWp.y*4.)*.7+vn(vWp.xy*13.)*.3; if(n<uDis) discard; }`)
      .replace('#include <color_fragment>', `#include <color_fragment>
        diffuseColor.rgb*=uTint;
        ${detail ? `{ float n=vn(vWp.xz*1.7)*.5+vn(vWp.xz*5.3)*.3+vn(vWp.xz*17.)*.2; diffuseColor.rgb*=.78+n*.44; }` : ''}`)
      .replace('#include <opaque_fragment>', `
        vec3 Vn=normalize(vViewPosition); float ndv=clamp(abs(dot(Vn,normalize(normal))),0.,1.);
        ${detail ? '' : `outgoingLight+=uRim*pow(1.-ndv,3.2)*.34*(.35+.65*diffuseColor.rgb);`}
        if(vFx<-.01){ vec3 nc=nacre(ndv*.9+vWp.x*.13+vWp.y*.35+vWp.z*.1+uTime*.05); outgoingLight=mix(outgoingLight,nc*(.34+.5*min(dot(outgoingLight,vec3(.4)),1.))+nc*pow(1.-ndv,2.)*.3,-vFx); }
        if(vFx>.01) outgoingLight+=diffuseColor.rgb*vFx*2.6*uGlow;
        outgoingLight=mix(outgoingLight,uFlashC*1.5,uFlash);
        if(uDis>0.){ float n=vn(vWp.xz*5.+vWp.y*4.)*.7+vn(vWp.xy*13.)*.3; float e=ss(.1,.0,n-uDis); outgoingLight=mix(outgoingLight,nacre(n*3.)*2.6,e); }
        #include <opaque_fragment>
        ${opts.noInk ? 'gl_FragColor.a=.12;' : ''}`);
  };
  m.customProgramCacheKey = () => 'toon' + sway + fade + detail + noFx + !!opts.map + !!opts.noInk;
  return m;
}

// ─── Рендерер и постобработка ───────────────────────────────────────────
export const QUALITY = [
  { name: 'Низкое', dpr: .8, msaa: 0, shadow: 1024, bloom: 1, grass: .35 },
  { name: 'Среднее', dpr: 1, msaa: 2, shadow: 1536, bloom: 1, grass: .7 },
  { name: 'Высокое', dpr: 1.6, msaa: 4, shadow: 2048, bloom: 1, grass: 1 },
];
export class Gfx {
  constructor(canvas) {
    this.canvas = canvas;
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', stencil: false });
    r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.autoClear = false;
    r.outputColorSpace = THREE.LinearSRGBColorSpace; r.toneMapping = THREE.NoToneMapping;
    this.scene = new THREE.Scene(); this.scene.fog = new THREE.Fog('#888', 30, 75);
    this.cam = new THREE.PerspectiveCamera(36, 1, 1.5, 160);
    this.camYaw = 0; this.pitch = .655; this.dist = 23.5; this.shake = 0; this.zoom = 1; this.look = new THREE.Vector3();
    this.sun = new THREE.DirectionalLight('#fff', 2.5); this.sun.castShadow = true;
    const sc = this.sun.shadow.camera; sc.left = sc.bottom = -26; sc.right = sc.top = 26; sc.near = 1; sc.far = 90;
    this.sun.shadow.bias = -.0012; this.sun.shadow.normalBias = .05; this.sun.shadow.radius = 3;
    this.hemi = new THREE.HemisphereLight('#fff', '#444', 1.2);
    this.lamp = new THREE.PointLight('#ffd9ee', 0, 20, 1.3); this.lamp.position.y = 3;
    this.scene.add(this.sun, this.sun.target, this.hemi, this.lamp);
    this.fsScene = new THREE.Scene(); this.fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.fsQuad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.fsQuad.frustumCulled = false; this.fsScene.add(this.fsQuad);
    const vs = 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }';
    const mk = (fs, u) => new THREE.ShaderMaterial({ vertexShader: vs, fragmentShader: fs, uniforms: u, depthTest: false, depthWrite: false });
    this.mBright = mk(`float ss(float a,float b,float x){float q=clamp((x-a)/(b-a),0.,1.);return q*q*(3.-2.*q);} varying vec2 v; uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=vec3(0.);
      for(int i=0;i<4;i++){ vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.); c+=min(texture2D(t,v+o*px).rgb,vec3(6.)); } c*=.25;
      float l=max(c.r,max(c.g,c.b)); gl_FragColor=vec4(c*ss(.95,1.7,l),1.); }`, { t: { value: null }, px: { value: new THREE.Vector2() } });
    this.mDown = mk(`varying vec2 v; uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=texture2D(t,v).rgb*4.;
      c+=texture2D(t,v+px).rgb+texture2D(t,v-px).rgb+texture2D(t,v+vec2(px.x,-px.y)).rgb+texture2D(t,v+vec2(-px.x,px.y)).rgb; gl_FragColor=vec4(c/8.,1.); }`, { t: { value: null }, px: { value: new THREE.Vector2() } });
    this.mUp = mk(`varying vec2 v; uniform sampler2D t; uniform sampler2D b; uniform vec2 px; void main(){ vec3 c=vec3(0.);
      c+=texture2D(t,v+vec2(-px.x*2.,0.)).rgb+texture2D(t,v+vec2(px.x*2.,0.)).rgb+texture2D(t,v+vec2(0.,px.y*2.)).rgb+texture2D(t,v+vec2(0.,-px.y*2.)).rgb;
      c+=2.*(texture2D(t,v+px).rgb+texture2D(t,v-px).rgb+texture2D(t,v+vec2(px.x,-px.y)).rgb+texture2D(t,v+vec2(-px.x,px.y)).rgb);
      gl_FragColor=vec4(texture2D(b,v).rgb+c/12.*.85,1.); }`, { t: { value: null }, b: { value: null }, px: { value: new THREE.Vector2() } });
    this.mFinal = mk(`varying vec2 v; uniform sampler2D t; uniform sampler2D d; uniform sampler2D b; uniform vec2 px; uniform float uHurt,uUlt,uTime,uFade,uSat; uniform vec3 ink,lift,gain;
      ${NOISE}
      float D(vec2 o){ return texture2D(d,v+o*px).r; }
      void main(){
        vec2 uv=v; vec4 src=texture2D(t,uv); vec3 c=clamp(src.rgb,0.,60.);
        float z=D(vec2(0.)); float n=1.5,f=160.; float lin=n*f/(f-z*(f-n));
        float w=1.15;
        float lx=D(vec2(w,0.))+D(vec2(-w,0.))-2.*z, ly=D(vec2(0.,w))+D(vec2(0.,-w))-2.*z, lz=D(vec2(w,w)*.7)+D(vec2(-w,-w)*.7)-2.*z;
        float e=max(max(lx,ly),lz)*lin*lin*(f-n)/(n*f);   // выпуклость в мировых единицах
        float edge=ss(.10,.42,e)*(1.-ss(24.,46.,lin));
        c=mix(c,ink*(.4+.6*c),edge*.82*clamp(src.a,0.,1.));
        c+=texture2D(b,uv).rgb*.62;
        c=c*gain+lift;
        float l=dot(c,vec3(.3,.55,.15)); c=mix(vec3(l),c,uSat);
        c=c/(1.+max(vec3(0.),c-.72)*.78);
        vec2 q=v-.5; float vg=dot(q,q);
        c*=1.-vg*.72;
        c=mix(c,vec3(.62,.05,.03),uHurt*ss(.10,.5,vg)*.85);
        c+=nacre(atan(q.y,q.x)*.6+uTime*.12)*uUlt*ss(.14,.48,vg)*.45;
        c=pow(max(c,0.),vec3(1./2.2));
        c+=(h21(gl_FragCoord.xy+fract(uTime)*71.)-.5)*.022;
        gl_FragColor=vec4(c*uFade,1.); }`,
      { t: { value: null }, d: { value: null }, b: { value: null }, px: { value: new THREE.Vector2() }, uHurt: { value: 0 }, uUlt: { value: 0 }, uTime: U.time, uFade: { value: 1 }, uSat: { value: 1.12 }, ink: { value: new THREE.Color('#1c0f14') }, lift: { value: new THREE.Color(0, 0, 0) }, gain: { value: new THREE.Color(1, 1, 1) } });
    this.setQuality(1); this.fx = new Fx(this.scene); 
    this._v = new THREE.Vector3(); this.camPos = new THREE.Vector3(); this.follow = new THREE.Vector3();
  }
  setQuality(q) { this.q = q; this.Q = QUALITY[q]; const s = this.sun.shadow; s.mapSize.set(this.Q.shadow, this.Q.shadow); if (s.map) { s.map.dispose(); s.map = null; } this.resize(true); }
  resize(force) {
    const w = Math.max(2, this.canvas.clientWidth), h = Math.max(2, this.canvas.clientHeight), p = Math.min(devicePixelRatio || 1, this.Q.dpr) * this.zoomDpr();
    if (!force && w === this.w && h === this.h && p === this.p) return; this.w = w; this.h = h; this.p = p;
    this.r.setPixelRatio(p); this.r.setSize(w, h, false);
    const W = Math.floor(w * p), H = Math.floor(h * p), HF = THREE.HalfFloatType;
    this.rt?.dispose(); this.rt?.depthTexture?.dispose(); this.mips?.forEach(m => { m.a.dispose(); m.b.dispose(); });
    this.rt = new THREE.WebGLRenderTarget(W, H, { type: HF, samples: this.Q.msaa, depthTexture: new THREE.DepthTexture(W, H, THREE.UnsignedIntType) });
    this.mips = []; let a = W >> 1, b = H >> 1;
    for (let i = 0; i < 5; i++) { a = Math.max(2, a); b = Math.max(2, b); this.mips.push({ a: new THREE.WebGLRenderTarget(a, b, { type: HF, depthBuffer: false }), b: new THREE.WebGLRenderTarget(a, b, { type: HF, depthBuffer: false }), w: a, h: b }); a >>= 1; b >>= 1; }
    this.cam.aspect = w / h; this.cam.fov = w < h ? 50 : 36; this.cam.updateProjectionMatrix();
  }
  zoomDpr() { return this._dyn ?? 1; }
  pass(mat, rt) { this.fsQuad.material = mat; this.r.setRenderTarget(rt); this.r.render(this.fsScene, this.fsCam); }
  theme(th) {
    const s = this.scene; s.fog.color.set(th.fog); s.background = new THREE.Color(th.fog); s.fog.near = 26; s.fog.far = th.night ? 66 : 74;
    this.sun.color.set(th.sun); this.sun.intensity = th.sunI; this.hemi.color.set(th.sky); this.hemi.groundColor.set(th.hemiG); this.hemi.intensity = th.night ? 1.15 : 1.35;
    U.rim.value.set(th.sun); this.lamp.intensity = th.night ? 20 : 7; this.fx.weather(th.air);
  }
  updateCam(target, dt, snap) {
    const k = snap ? 1 : 1 - Math.exp(-dt * 7); this.follow.lerp(target, k);
    const d = this.dist * this.zoom * (this.w < this.h ? 1.12 : 1), p = this.pitch;
    this.camPos.set(this.follow.x + Math.sin(this.camYaw) * Math.cos(p) * d, this.follow.y + Math.sin(p) * d, this.follow.z + Math.cos(this.camYaw) * Math.cos(p) * d);
    this.shake = Math.max(0, this.shake - dt * 2.6); const s = this.shake * this.shake * .55, t = U.time.value * 47;
    this.cam.position.copy(this.camPos).add(this._v.set(Math.sin(t) * s, Math.sin(t * 1.3 + 1) * s, Math.cos(t * .9) * s));
    this.look.copy(this.follow); this.look.y += 1.1; this.cam.lookAt(this.look); this.cam.updateMatrixWorld();
    this.sun.target.position.copy(this.follow); this.sun.position.copy(this.follow).add(this._v.set(-17, 30, 13));
    this.lamp.position.set(target.x + 1.5, 6.5, target.z + 4);
    U.playerV.value.copy(target).setY(target.y + 1).applyMatrix4(this.cam.matrixWorldInverse); U.playerV.value.z *= -1;
  }
  render() {
    const r = this.r, F = this.mFinal.uniforms;
    r.setRenderTarget(this.rt); r.clear(); r.render(this.scene, this.cam);
    const M = this.mips; let u = this.mBright.uniforms; u.t.value = this.rt.texture; u.px.value.set(.5 / M[0].w, .5 / M[0].h); this.pass(this.mBright, M[0].a);
    for (let i = 1; i < M.length; i++) { u = this.mDown.uniforms; u.t.value = M[i - 1].a.texture; u.px.value.set(1 / M[i - 1].w, 1 / M[i - 1].h); this.pass(this.mDown, M[i].a); }
    let src = M[M.length - 1].a;
    for (let i = M.length - 2; i >= 0; i--) { u = this.mUp.uniforms; u.t.value = src.texture; u.b.value = M[i].a.texture; u.px.value.set(1 / M[i + 1].w, 1 / M[i + 1].h); this.pass(this.mUp, M[i].b); src = M[i].b; }
    F.t.value = this.rt.texture; F.d.value = this.rt.depthTexture; F.b.value = src.texture; F.px.value.set(Math.max(1, this.p) / this.rt.width, Math.max(1, this.p) / this.rt.height); this.pass(this.mFinal, null);
  }
  // портрет модели в dataURL
  shot(group, w, h, { y = 1.1, d = 4, fov = 30, yaw = .45, bg = null } = {}) {
    const sc = new THREE.Scene(); sc.add(group); group.rotation.y = yaw;
    const l = new THREE.DirectionalLight('#ffe6d2', 2.8); l.position.set(-2, 4, 4); const l2 = new THREE.DirectionalLight('#b9a8ff', 1.4); l2.position.set(4, 2, -3);
    sc.add(l, l2, new THREE.HemisphereLight('#f4e6ea', '#5a3a44', 1.3)); if (bg) sc.background = new THREE.Color(bg);
    const cam = new THREE.PerspectiveCamera(fov, w / h, .1, 50); cam.position.set(0, y + .25, d); cam.lookAt(0, y, 0);
    const rt = new THREE.WebGLRenderTarget(w, h, { samples: 4, type: THREE.UnsignedByteType }); const r = this.r;
    const pv = U.playerV.value.clone(); U.playerV.value.set(0, 0, 0); r.setRenderTarget(rt); r.setClearColor(0, 0); r.clear(); r.render(sc, cam);
    const px = new Uint8Array(w * h * 4); r.readRenderTargetPixels(rt, 0, 0, w, h, px); r.setRenderTarget(null); rt.dispose(); U.playerV.value.copy(pv);
    const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'), im = x.createImageData(w, h);
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const s = ((h - 1 - j) * w + i) * 4, t = (j * w + i) * 4; for (let k = 0; k < 3; k++) im.data[t + k] = 255 * Math.pow(px[s + k] / 255, 1 / 2.2); im.data[t + 3] = px[s + 3]; }
    x.putImageData(im, 0, 0); sc.remove(group); return c.toDataURL('image/png');
  }
}

// ─── Эффекты ────────────────────────────────────────────────────────────
const V = new THREE.Vector3(), C = new THREE.Color();
export const FXC = { nacre: ['#ffe3f3', '#a8f0e6'], fire: ['#ffd9a0', '#ff6a2c'], ice: ['#ffffff', '#6fd6ff'], blood: ['#ff9a7a', '#d2321f'], jade: ['#e8ffe0', '#4fd0a8'], moon: ['#ffffff', '#8fa2ff'], gold: ['#fff2c8', '#ffb03a'] };
const N = 1600;
export class Fx {
  constructor(scene) {
    this.scene = scene; this.live = []; this.pools = {};
    // частицы
    const g = this.pg = new THREE.BufferGeometry();
    this.pp = new Float32Array(N * 3); this.pc = new Float32Array(N * 3); this.ps = new Float32Array(N); this.pv = new Float32Array(N * 3); this.pl = new Float32Array(N); this.pm = new Float32Array(N); this.pgv = new Float32Array(N); this.psz = new Float32Array(N); this.pi = 0;
    g.setAttribute('position', new THREE.BufferAttribute(this.pp, 3)); g.setAttribute('color', new THREE.BufferAttribute(this.pc, 3)); g.setAttribute('size', new THREE.BufferAttribute(this.ps, 1));
    const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { h: { value: 900 } },
      vertexShader: 'attribute float size; attribute vec3 color; varying vec3 c; uniform float h; void main(){ c=color; vec4 p=modelViewMatrix*vec4(position,1.); gl_Position=projectionMatrix*p; gl_PointSize=size*h/-p.z; }',
      fragmentShader: 'float ss(float a,float b,float x){float q=clamp((x-a)/(b-a),0.,1.);return q*q*(3.-2.*q);} varying vec3 c; void main(){ vec2 q=gl_PointCoord-.5; float d=abs(q.x)+abs(q.y); float a=ss(.5,.12,d); if(a<.02) discard; gl_FragColor=vec4(c*a*1.9,a); }' });
    this.pmat = m; const pts = new THREE.Points(g, m); pts.frustumCulled = false; pts.renderOrder = 5; scene.add(pts);
    // погода
    const W = 700, wg = new THREE.BufferGeometry(), wp = new Float32Array(W * 3), wr = new Float32Array(W); for (let i = 0; i < W; i++) { wp[i * 3] = Math.random() * 60; wp[i * 3 + 1] = Math.random() * 18; wp[i * 3 + 2] = Math.random() * 60; wr[i] = Math.random(); }
    wg.setAttribute('position', new THREE.BufferAttribute(wp, 3)); wg.setAttribute('r', new THREE.BufferAttribute(wr, 1));
    this.wm = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: U.time, o: { value: new THREE.Vector3() }, h: { value: 900 }, c1: { value: new THREE.Color() }, c2: { value: new THREE.Color() }, fall: { value: 1 }, drift: { value: 1 }, sz: { value: .1 }, mode: { value: 0 } },
      vertexShader: `float ss(float a,float b,float x){float q=clamp((x-a)/(b-a),0.,1.);return q*q*(3.-2.*q);} attribute float r; varying float vr; varying float a; varying float vt; uniform float t,h,fall,drift,sz,mode; uniform vec3 o;
        void main(){ vr=r; vt=t*(1.+r*2.)+r*40.; vec3 p=position; p.y-=t*fall*(.6+r*.8); p.x+=t*drift*(.5+r)+sin(t*.7+r*40.)*.9; p.z+=cos(t*.6+r*30.)*.9;
        p.x=mod(p.x-o.x,60.)-30.+o.x; p.z=mod(p.z-o.z,60.)-34.+o.z; p.y=mod(p.y,18.); if(mode>1.5) p.y=p.y*.28+.3;
        vec4 q=viewMatrix*vec4(p,1.); gl_Position=projectionMatrix*q; gl_PointSize=min(sz*(.6+r)*h/-q.z,h*.014); a=ss(0.,1.5,p.y)*ss(18.,14.,p.y); if(mode>1.5) a=.5+.5*sin(t*2.+r*50.); }`,
      fragmentShader: `float ss(float a,float b,float x){float q=clamp((x-a)/(b-a),0.,1.);return q*q*(3.-2.*q);} varying float vr; varying float a; varying float vt; uniform vec3 c1,c2; uniform float mode;
        void main(){ vec2 q=gl_PointCoord-.5; float s=sin(vt),c=cos(vt); q=mat2(c,-s,s,c)*q; float d;
        if(mode<.5) d=length(q); else if(mode<1.5) d=length(q*vec2(1.,2.+sin(vt*1.7))); else d=length(q)*.9; float k=ss(.5,mode>1.5?0.:.32,d); if(k*a<.02) discard;
        gl_FragColor=vec4(mix(c1,c2,vr)*(mode>1.5?2.4:1.),k*a*.85); }` });
    this.wpts = new THREE.Points(wg, this.wm); this.wpts.frustumCulled = false; this.wpts.renderOrder = 4; scene.add(this.wpts);
  }
  weather(k) {
    const u = this.wm.uniforms, S = { ash: ['#d9cdc6', '#8f7f7c', .75, .5, .085, 0], leaf: ['#d2452f', '#e8b050', .8, .9, .2, 1], snow: ['#ffffff', '#e8f2f8', 1.6, 1.1, .1, 0], firefly: ['#b8ffe0', '#8fd0ff', .05, .1, .16, 2], star: ['#ffd3ea', '#a8f0e6', -.45, .15, .13, 2] }[k] || ['#fff', '#fff', 1, 1, .1, 0];
    u.c1.value.set(S[0]); u.c2.value.set(S[1]); u.fall.value = S[2]; u.drift.value = S[3]; u.sz.value = S[4]; u.mode.value = S[5]; this.wm.blending = S[5] > 1.5 ? THREE.AdditiveBlending : THREE.NormalBlending; this.wm.needsUpdate = true;
  }
  p(x, y, z, vx, vy, vz, col, size, life, grav = 0) {
    const i = this.pi = (this.pi + 1) % N; this.pp.set([x, y, z], i * 3); this.pv.set([vx, vy, vz], i * 3); C.set(col); this.pc.set([C.r, C.g, C.b], i * 3); this.psz[i] = size; this.pl[i] = this.pm[i] = life; this.pgv[i] = grav;
  }
  burst(pos, col, n = 12, sp = 5, size = .22, life = .55, up = 2, grav = 9) {
    for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, s = sp * (.35 + Math.random() * .8), c = Array.isArray(col) ? col[i % col.length] : col; this.p(pos.x, pos.y + (pos.h ?? 1), pos.z, Math.cos(a) * s, up * (.2 + Math.random()), Math.sin(a) * s, c, size * (.5 + Math.random() * .8), life * (.6 + Math.random() * .7), grav); }
  }
  mesh(key, geo, frag, blend = THREE.AdditiveBlending) {
    const pool = this.pools[key] ??= []; let m = pool.find(q => !q.visible);
    if (!m) { m = new THREE.Mesh(geo(), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: blend, uniforms: { k: { value: 0 }, a: { value: 1 }, c1: { value: new THREE.Color() }, c2: { value: new THREE.Color() }, t: U.time, s: { value: Math.random() * 9 }, q: { value: 0 } },
      vertexShader: 'varying vec2 v; varying vec3 n,e; void main(){ v=uv; vec4 p=modelViewMatrix*vec4(position,1.); n=normalMatrix*normal; e=-p.xyz; gl_Position=projectionMatrix*p; }',
      fragmentShader: `varying vec2 v; varying vec3 n,e; uniform float k,a,t,s,q; uniform vec3 c1,c2;${NOISE} void main(){ float A=0.; vec3 c=c1; ${frag} if(A*a<.004) discard; gl_FragColor=vec4(c,A*a); }` })); pool.push(m); this.scene.add(m); m.renderOrder = 3; m.frustumCulled = false; }
    m.visible = true; m.rotation.set(0, 0, 0); m.scale.set(1, 1, 1); m.material.uniforms.a.value = 1; m.material.uniforms.k.value = 0; m.material.uniforms.q.value = 0; return m;
  }
  add(m, life, cols, upd) { m.material.uniforms.c1.value.set(cols[0]); m.material.uniforms.c2.value.set(cols[1]); const f = { m, t: 0, life, upd, dead: false }; upd?.(0, f); this.live.push(f); return f; }
  // дуга удара; ang — раствор, dir — направление взмаха
  slash(pos, yaw, r, ang, cols, { dir = 1, y = 1.05, tilt = 0, life = .26 } = {}) {
    const m = this.mesh('slash', () => { const g = new THREE.RingGeometry(.42, 1, 48, 3, 0, Math.PI * 2); const u = g.attributes.uv, p = g.attributes.position; for (let i = 0; i < u.count; i++) { const x = p.getX(i), yy = p.getY(i); let a = Math.atan2(yy, x) / 6.2832; if (a < 0) a += 1; u.setXY(i, a, (Math.hypot(x, yy) - .42) / .58); } // шов
      for (let r2 = 0; r2 <= 3; r2++) u.setX(r2 * 49 + 48, 1); return g; },
      `float w=q; float vy=clamp(v.y,0.,1.); float u0=abs(v.x-.5)/w; if(u0<1.){ float x=(v.x-.5)/w*.5+.5; float head=k*1.5; float tr=ss(head-.75,head,x)*step(x,head); float ed=ss(0.,.75,vy)*ss(1.,.93,vy); float n=vn(vec2(x*5.+s,vy*9.)); A=tr*(ed*.62+vy*vy*vy*vy*vy*vy*ss(1.,.97,vy)*1.1)*(.45+n*.8)*ss(1.,.55,k); c=mix(c2,c1,vy*vy)*(1.1+tr*tr*1.6)+nacre(x+v.y)*.25; }`);
    m.position.set(pos.x, y + (pos.y || 0), pos.z); m.rotation.order = 'YXZ'; m.rotation.set(-Math.PI / 2 + tilt, yaw + (dir > 0 ? Math.PI / 2 : Math.PI / 2), 0); m.scale.set(r, dir > 0 ? r : -r, 1); m.material.uniforms.q.value = Math.min(.5, ang / 6.2832 / 2 + .02); m.material.uniforms.s.value = Math.random() * 20;
    return this.add(m, life, cols, (k) => { m.material.uniforms.k.value = k; });
  }
  ring(pos, r, cols, life = .5, y = .12) {
    const m = this.mesh('ring', () => new THREE.PlaneGeometry(2, 2), `float d=length(v-.5)*2.; float R=1.-pow(1.-k,2.6); float w=.24*(1.-k)+.02; float e=ss(R-w,R,d)*step(d,R); A=e*(1.-k)*(.6+vn(vec2(atan(v.y-.5,v.x-.5)*6.,s))*.8); c=mix(c2,c1,e)*1.7;`);
    m.position.set(pos.x, y, pos.z); m.rotation.x = -Math.PI / 2; m.scale.setScalar(r); return this.add(m, life, cols, k => { m.material.uniforms.k.value = k; });
  }
  // предупреждение об ударе: круг / конус / линия
  warnCircle(pos, r, life, cols = ['#ffb08a', '#e0341c']) {
    const m = this.mesh('wc', () => new THREE.PlaneGeometry(2, 2), `float d=length(v-.5)*2.; if(d<1.){ float ed=ss(.93,.985,d); float fill=step(d,k); A=.20+ed*.75+fill*.26*(.6+.4*d); c=mix(c2,c1,ed+fill*.35)*1.2; A*=ss(1.,.985,d);}`, THREE.NormalBlending);
    m.position.set(pos.x, .09, pos.z); m.rotation.x = -Math.PI / 2; m.scale.setScalar(r); return this.add(m, life, cols, k => { m.material.uniforms.k.value = k; });
  }
  warnCone(pos, yaw, r, ang, life, cols = ['#ffb08a', '#e0341c']) {
    const m = this.mesh('wk', () => new THREE.PlaneGeometry(2, 2), `vec2 p=(v-.5)*2.; float d=length(p); float an=abs(atan(p.x,-p.y)); if(d<1.&&an<q){ float ed=max(ss(.93,.985,d),ss(q-.05/max(d,.1),q-.01,an)); A=.20+ed*.7+step(d,k)*.28; c=mix(c2,c1,ed+step(d,k)*.3)*1.2; }`, THREE.NormalBlending);
    m.position.set(pos.x, .1, pos.z); m.rotation.order = 'YXZ'; m.rotation.set(-Math.PI / 2, yaw, 0); m.scale.setScalar(r); m.material.uniforms.q.value = ang; return this.add(m, life, cols, k => { m.material.uniforms.k.value = k; });
  }
  warnLine(pos, yaw, len, w, life, cols = ['#ffb08a', '#e0341c']) {
    const m = this.mesh('wl', () => { const g = new THREE.PlaneGeometry(1, 1); g.rotateX(-Math.PI / 2); g.translate(0, 0, .5); return g; }, `float x=abs(v.x-.5)*2.; float ed=max(ss(.86,.97,x),ss(.985,1.,abs(v.y-.5)*2.)); A=.20+ed*.7+step(1.-v.y,k)*.28; c=mix(c2,c1,ed+step(1.-v.y,k)*.3)*1.2;`, THREE.NormalBlending);
    m.position.set(pos.x, .1, pos.z); m.rotation.y = yaw; m.scale.set(w, 1, len); return this.add(m, life, cols, k => { m.material.uniforms.k.value = k; });
  }
  beam(pos, yaw, len, w, cols, life = .35, y = 1) {
    const m = this.mesh('beam', () => { const g = new THREE.PlaneGeometry(1, 1); g.rotateX(-Math.PI / 2); g.translate(0, 0, .5); return g; }, `float x=abs(v.x-.5)*2.; float n=vn(vec2(v.y*14.-t*22.,x*3.+s)); A=ss(1.,.0,x/(1.-k*.85))*(.6+n)*ss(1.,.6,k); c=mix(c2,c1,1.-x)*2.2;`);
    m.position.set(pos.x, y, pos.z); m.rotation.y = yaw; m.scale.set(w, 1, len); return this.add(m, life, cols, k => { m.material.uniforms.k.value = k; });
  }
  pillar(pos, r, h, cols, life = .6) {
    const m = this.mesh('pillar', () => { const g = new THREE.CylinderGeometry(1, 1, 1, 28, 1, true); g.translate(0, .5, 0); return g; }, `float n=vn(vec2(v.x*16.,v.y*5.-t*7.+s)); A=(1.-v.y)*(1.-v.y)*(.10+n*n*1.0)*ss(1.,.4,k); c=mix(c2,c1,n)*1.6;`);
    m.position.set(pos.x, 0, pos.z); return this.add(m, life, cols, k => { m.material.uniforms.k.value = k; const s = r * (.7 + .3 * k); m.scale.set(s, h * Math.min(1, k * 5), s); });
  }
  dome(target, r, cols, life) {
    const m = this.mesh('dome', () => new THREE.SphereGeometry(1, 32, 20), `float f=1.-abs(dot(normalize(n),normalize(e))); float h=vn(v*vec2(22.,12.)+t*.6); A=(pow(max(f,0.),2.2)*.9+step(.62,h)*.10)*ss(1.,.85,k)*ss(0.,.06,k); c=mix(c2,c1,f)*1.4+nacre(f+v.x)*.4;`);
    return this.add(m, life, cols, k => { m.position.set(target.x, 1, target.z); m.scale.setScalar(r * Math.min(1, k * 14 + .3)); m.material.uniforms.k.value = k; });
  }
  lotus(pos, r, cols, life) {
    const m = this.mesh('lotus', () => new THREE.PlaneGeometry(2, 2), `vec2 p=(v-.5)*2.; float d=length(p),an=atan(p.y,p.x); float w=0.; for(int i=0;i<3;i++){ float fi=float(i); float pet=.45+.2*fi+.16*cos(8.*(an+fi*.39+t*(.5-fi*.35))); w=max(w,ss(.05,.0,abs(d-pet))*(1.-fi*.2)); w=max(w,ss(pet,pet-.5,d)*.16);} A=(w+ss(.16,.0,d))*ss(1.,.9,k)*ss(0.,.08,k)*step(d,1.); c=mix(c2,c1,w)*1.5+nacre(an*.3+d)*.35;`);
    m.position.set(pos.x, .14, pos.z); m.rotation.x = -Math.PI / 2; m.scale.setScalar(r); return this.add(m, life, cols, k => { m.material.uniforms.k.value = k; });
  }
  update(dt, camT) {
    this.pmat.uniforms.h.value = this.wm.uniforms.h.value = this.H || 900; this.wm.uniforms.o.value.copy(camT);
    for (let i = 0; i < N; i++) { if (this.pl[i] <= 0) { if (this.ps[i]) this.ps[i] = 0; continue; } this.pl[i] -= dt; const j = i * 3; this.pv[j + 1] -= this.pgv[i] * dt; const f = Math.exp(-dt * 2.2); this.pv[j] *= f; this.pv[j + 2] *= f; this.pp[j] += this.pv[j] * dt; this.pp[j + 1] += this.pv[j + 1] * dt; this.pp[j + 2] += this.pv[j + 2] * dt; if (this.pp[j + 1] < .06) { this.pp[j + 1] = .06; this.pv[j + 1] *= -.3; } this.ps[i] = Math.max(0, this.psz[i] * Math.min(1, this.pl[i] / this.pm[i] * 1.6)); }
    this.pg.attributes.position.needsUpdate = this.pg.attributes.color.needsUpdate = this.pg.attributes.size.needsUpdate = true;
    for (let i = this.live.length - 1; i >= 0; i--) { const f = this.live[i]; f.t += dt; if (f.dead || f.t >= f.life) { f.m.visible = false; this.live.splice(i, 1); f.end?.(); } else f.upd?.(f.t / f.life, f); }
  }
  clear() { for (const f of this.live) f.m.visible = false; this.live.length = 0; this.pl.fill(0); }
}
