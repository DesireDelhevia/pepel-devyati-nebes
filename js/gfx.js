// Рендер: камера, небо, материалы, постобработка, частицы и боевые эффекты.
import * as THREE from './vendor/three.module.min.js';
import { AS, MAT } from './assets.js';
import { Fx, FXC } from './fx.js';
export { FXC };
export { THREE };

const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), COL = c => new THREE.Color(c);
export const U = { time: { value: 0 }, playerV: { value: V3(0, 0, 20) }, rim: { value: COL('#ffe0d0') }, sunD: { value: V3(-.6, .6, -.3).normalize() }, sunC: { value: COL('#ffc99a') }, sunI: { value: 3 }, zen: { value: COL('#556') }, hor: { value: COL('#988') }, cloud: { value: COL('#fff') }, fogK: { value: new THREE.Vector4(.012, .10, .5, 0) }, sky: { value: new THREE.Vector4(.5, 0, 0, 0) }, shC: { value: COL('#6b5f8c') }, liC: { value: COL('#fff') }, push: { value: [...Array(8)].map(() => new THREE.Vector4(0, -99, 0, 1)) } };
export const isTouch = matchMedia('(pointer:coarse)').matches;

export const NOISE = `
float ss(float a,float b,float x){float q=clamp((x-a)/(b-a),0.,1.);return q*q*(3.-2.*q);}
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p=p*2.03+17.;a*=.5;}return s;}
vec3 nacre(float t){return vec3(.80,.74,.78)+vec3(.22,.20,.22)*cos(6.2832*(t+vec3(0.,.36,.64)));}`;
// цвет неба в направлении d: настоящая съёмка неба с оттенком земли. Им же красится туман, поэтому даль тает в небе
export const SKY = `uniform vec3 uSunD,uSunC,uZen,uHor; uniform vec4 uFogK,uSky; uniform sampler2D uSkyT;
vec3 skyT(vec3 d,float lod){ float u=atan(d.z,d.x)/6.28318+.5+uFogK.w, el=asin(clamp(d.y,0.,1.))/1.5708; vec3 c=textureLod(uSkyT,vec2(u,1.-clamp(el,.035,.995)),lod).rgb; return pow(c,vec3(2.6))*6.; }
vec3 skyc(vec3 d){ float h=clamp(d.y,0.,1.); vec3 c=skyT(vec3(d.x,max(h*.5,.05),d.z),5.)*mix(uHor,uZen,pow(h,.55)); float s=max(dot(d,uSunD),0.); return c+uSunC*(pow(s,6.)*.10+pow(s,40.)*.22)*uFogK.z; }`;
const SKYU = { uSunD: U.sunD, uSunC: U.sunC, uZen: U.zen, uHor: U.hor, uFogK: U.fogK, uSky: U.sky, uSkyT: U.skyT = { value: null } };
export const MATU = { uCol: { value: null }, uNrm: { value: null }, uMean: { value: AS.mean } };

// ─── Материал манхвы: плоский цвет, резкая тень, блик, тушь ─────────────
// mt — номер материала из assets.js + 32 × номер детали (по нему рисуется контур); fx: >0 свечение, −1…0 звёздный кристалл
export function toon(o = {}) {
  const m = new THREE.MeshLambertMaterial({ color: o.color ?? '#ffffff', vertexColors: o.vc !== false, side: o.side ?? THREE.DoubleSide, map: o.map ?? null, alphaTest: o.alphaTest ?? 0 });
  m.userData.u = { uFlash: { value: 0 }, uFlashC: { value: COL('#ffffff') }, uDis: { value: 0 }, uTint: { value: COL('#ffffff') }, uGlow: { value: 1 }, uVein: { value: 0 }, uIris: { value: COL('#6a4a30') }, uStr: { value: 0 }, uEye: { value: new THREE.Vector2(0, 0) }, ...(o.uniforms ?? {}) };
  const sway = o.sway || 0, fade = !!o.fade, ground = !!o.ground, noFx = !!o.noFx, leaf = !!o.leaf, grass = !!o.grass, ch = !!o.ch, treeW = !!o.tree, plain = noFx || leaf || grass;
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, m.userData.u, SKYU, MATU, { uTime: U.time, uPV: U.playerV, uRim: U.rim, uPush: U.push, uShC: U.shC, uLiC: U.liC, uSunI: U.sunI });
    s.vertexShader = s.vertexShader
      .replace('#include <common>', `#include <common>\n${noFx ? '' : 'attribute float fx; attribute float mt;'} varying float vFx,vMt; varying vec3 vWp,vOp,vOn; varying vec2 vU2; uniform float uTime; uniform vec4 uPush[8];
        ${grass ? 'attribute vec4 off; uniform vec4 uArea; uniform sampler2D uMask; varying float vH; uniform vec4 uG;' : ''} ${plain ? '' : 'attribute vec2 uv2;'}`)
      .replace('#include <beginnormal_vertex>', grass ? 'vec3 objectNormal=vec3(0.,1.,0.);' : '#include <beginnormal_vertex>')
      .replace('#include <begin_vertex>', grass ? `
        vec2 gp=mod(off.xy-uArea.xy,uArea.z)-uArea.z*.5+uArea.xy; vec4 mk=texture2D(uMask,gp/uArea.w+.5); float ed=1.-smoothstep(uArea.z*.36,uArea.z*.5,length(gp-uArea.xy));
        float hh=(uG.x+uG.y*off.z)*smoothstep(.25,.75,mk.r+off.w*.35-.18)*ed; float an=off.w*39.7; vec2 dr=vec2(cos(an),sin(an)); vFx=0.; vMt=0.; vH=position.y; vOp=position; vOn=vec3(off.zw,0.); vU2=uv;
        float gust=sin(gp.x*.09+gp.y*.05-uTime*1.1)*.5+.5; gust*=gust; float wv=sin(uTime*1.9+gp.x*.4+gp.y*.25)*.35+sin(uTime*4.1+gp.x*1.1-gp.y*.6+off.z*6.)*.16; vec2 bend=vec2(.8,.42)*(wv*.5+.22+gust*.95)*uG.z+dr*.42*off.z; float sq=0.;
        for(int i=0;i<8;i++){ vec2 d=gp-uPush[i].xy; float l=length(d); float k=smoothstep(uPush[i].w,0.,l); bend+=d/max(l,.05)*k*1.5; sq=max(sq,k); }
        float y=position.y; vec3 transformed=vec3(gp.x,mk.b*8.,gp.y)+vec3(dr.x*position.x*uG.w+bend.x*y*y*hh, y*hh*(1.-sq*.55), dr.y*position.x*uG.w+bend.y*y*y*hh);` : `#include <begin_vertex>
        ${noFx ? 'vFx=0.; vMt=0.;' : 'vFx=fx; vMt=mt;'}
          #if defined(USE_INSTANCING) && !defined(NOFX)
          vMt+=32.*float((gl_InstanceID*7)%53)*3.;
          #endif
          vOp=position; vOn=normal; vU2=${plain ? 'uv' : 'uv2'};
        ${sway ? `{ vec3 ip=vec3(0.);
          #ifdef USE_INSTANCING
          ip=vec3(instanceMatrix[3][0],0.,instanceMatrix[3][2]);
          #endif
          float k=max(position.y,0.); float gust=sin(ip.x*.09+ip.z*.05-uTime*1.1)*.5+.5; float w=sin(uTime*1.3+ip.x*.35+ip.z*.2)*.6+.4*sin(uTime*2.7+ip.x+position.x*.6)+gust*gust*1.6; ${leaf ? 'w+=.45*sin(uTime*5.3+position.x*3.+position.z*2.+position.y);' : ''}
          transformed.x+=w*${sway.toFixed(4)}*k*k; transformed.z+=w*${(sway * .6).toFixed(4)}*k*k; }` : ''}`)
      .replace('#include <project_vertex>', `#include <project_vertex>
        vec4 wpp=vec4(transformed,1.);
        #ifdef USE_INSTANCING
        wpp=instanceMatrix*wpp;
        #endif
        vWp=(modelMatrix*wpp).xyz;`);
    s.fragmentShader = s.fragmentShader
      .replace('#include <common>', `#include <common>\nvarying float vFx,vMt; varying vec3 vWp,vOp,vOn; varying vec2 vU2; uniform float uTime,uFlash,uDis,uGlow,uVein,uSunI,uStr; uniform vec3 uFlashC,uRim,uPV,uTint,uShC,uLiC,uIris; uniform vec2 uEye; uniform sampler2DArray uCol,uNrm; uniform vec3 uMean[17];${NOISE}${SKY}
        vec3 ME=vec3(0.),MN=vec3(0.,0.,1.),UC=vec3(0.); vec2 MUV=vec2(0.); float INK=0.,SH=0.,UL=0.,PID=0.; int KD=0; // KD: 0 матовое, 1 кожа, 2 волосы, 3 металл, 4 ткань, 5 лицо
        float scl(int l){ return l==0?5.:l==1?1.4:l==2?1.1:l==3?.55:l==4?.42:l==5?.38:l==6?.7:l==7?.26:l==8?.13:l==9?.22:.36; }
        vec2 dom(vec3 p,vec3 n){ n=abs(n); return n.y>n.x&&n.y>n.z?p.xz:n.x>n.z?p.zy:p.xy; }
        vec3 tri3(vec3 p,vec3 n,float l,float bi){ vec3 w=pow(abs(n),vec3(5.)); w/=w.x+w.y+w.z; return texture(uCol,vec3(p.zy,l),bi).rgb*w.x+texture(uCol,vec3(p.xz,l),bi).rgb*w.y+texture(uCol,vec3(p.xy,l),bi).rgb*w.z; }
        ${grass ? 'varying float vH; uniform sampler2D uGnd; uniform vec4 uArea; uniform vec3 uTip,uRoot;' : ''}${ground ? 'uniform sampler2D uMask; uniform vec4 uL; uniform vec3 uT1,uT2,uT3; uniform float uGS;' : ''}
        mat3 tfr(vec3 e,vec3 n,vec2 u){ vec3 a=dFdx(e),b=dFdy(e); vec2 c=dFdx(u),d=dFdy(u); vec3 p=cross(b,n),q=cross(n,a); vec3 T=p*c.x+q*d.x,B=p*c.y+q*d.y; float k=max(dot(T,T),dot(B,B)); float s=k==0.?0.:inversesqrt(k); return mat3(T*s,B*s,n); }`)
      .replace('#include <clipping_planes_fragment>', `#include <clipping_planes_fragment>
        ${fade ? `{ float d=vViewPosition.z; if(d<2.4) discard; vec2 a=-vViewPosition.xy/d, b=uPV.xy/uPV.z; float r=length((a-b)*vec2(1.,.8));
          if(uPV.z>0. && d<uPV.z-1.4){ float w=clamp(1.7/uPV.z,.075,.34); if(r+(vn(gl_FragCoord.xy*.02)-.5)*w*.25<w*.92) discard; } }` : ''}
        if(uDis>0.){ float n=vn(vWp.xz*5.+vWp.y*4.)*.7+vn(vWp.xy*13.)*.3; if(n<uDis) discard; }`)
      .replace('#include <color_fragment>', `#include <color_fragment>
        diffuseColor.rgb*=uTint;
        ${grass ? `{ vec3 g=texture2D(uGnd,vWp.xz/uArea.w+.5).rgb; float v=vn(vWp.xz*.35); vec3 tp=mix(uTip,uTip*vec3(1.25,1.05,.7),vOn.x*.8)*(.62+.7*v); diffuseColor.rgb=mix(uRoot*(.5+g),tp,ss(.10,.80,vH)); }` : ''}
        ${leaf ? 'diffuseColor.rgb*=.72+.56*vn(vWp.xz*1.3+vWp.y);' : ''}
        ${ground ? `{ vec2 p=vWp.xz; vec3 nn=normalize(vOn); vec4 mk=texture2D(uMask,p/uGS+.5); float big=fbm(p*.045), md=fbm(p*.21+9.), fn=vn(p*1.9);
          int A=int(uL.x),B=int(uL.y),K=int(uL.z); float wb=ss(.49,.56,md*.7+fn*.3+(1.-mk.r)*.42-.08), sl=ss(.58,.42,nn.y+(fn-.5)*.12);
          vec2 ua=p*scl(A),ub=p*scl(B)+.37; vec3 ka=uT1/uMean[A],kb=uT2/uMean[B]; vec3 ca=texture(uCol,vec3(ua,A)).rgb*ka, cb=texture(uCol,vec3(ub,B)).rgb*kb; ca=mix(texture(uCol,vec3(ua,A),4.2).rgb*ka,ca,.30); cb=mix(texture(uCol,vec3(ub,B),4.2).rgb*kb,cb,.30); ca=mix(ca,texture(uCol,vec3(ua*.27+.2,A),2.).rgb*ka,.38); vec3 c=mix(ca,cb,wb); vec3 na=texture(uNrm,vec3(ua,A)).rgb,nb=texture(uNrm,vec3(ub,B)).rgb,nr=mix(na,nb,wb); MUV=p;
          if(sl>.01){ vec3 q=vWp*scl(K)*.55; vec3 ck=mix(tri3(q,nn,uL.z,3.6),tri3(q,nn,uL.z,0.),.35)*uT3/uMean[K]; c=mix(c,ck,sl); nr=mix(nr,texture(uNrm,vec3(dom(q,nn),K)).rgb,sl); }
          float wet=uL.w*ss(.60,.44,mk.g+md*.35); c*=.70+big*.60; c*=1.-wet*.42; MN=vec3((nr.gb*2.-1.).yx*(1.-wet*.8)*.40,1.); SH=ss(.52,.60,fbm(p*.33+3.))*.30; UL=wet; diffuseColor.rgb=c; }` : ''}
        ${plain ? '' : `{ float mm=mod(vMt+.25,32.); int L=int(mm); PID=floor((vMt+.25)/32.)+1.; vec3 vc=diffuseColor.rgb; vec3 on=normalize(vOn);
          if(L==0||L==25){ KD=4; // ткань: складки кистью
            ${ch ? `float an=atan(on.x,on.z); vec2 q=vec2(vOp.x*8.+vOp.z*7.+an*.9+PID*3.1,vOp.y*3.4-abs(vOp.x)*2.2); float f=vn(q)*.62+vn(q*2.1+7.)*.38; float ms=ss(.40,.72,vn(vOp.xy*vec2(5.,6.)+vOp.z*5.+PID)); float wd=.004+.022*ms; INK=ss(wd,wd*.35,abs(f-.52))*ss(.12,.45,ms)*.95; SH=ss(.0,.012,f-.52)*ss(.52+.10*ms+.02,.52+.10*ms,f)*ms*.8;` : `float f=vn(vOp.xy*vec2(6.,2.)+vOp.z*5.); SH=ss(.60,.64,f)*.5;`} }
          else if(L==1||(L==4&&vFx<-.01)){ KD=3; float dirt=fbm(vOp.xy*8.+vOp.z*6.+PID); diffuseColor.rgb*=.78+dirt*.44; float sc=ss(.02,.0,abs(vn(vec2(vOp.x*31.+vOp.z*17.,vOp.y*4.+PID))-.5))*ss(.62,.7,dirt); INK=sc*.45; }
          else if(L<11){ vec2 u=dom(vOp,on)*scl(L); vec3 t=${ch ? 'texture(uCol,vec3(u,L)).rgb' : '(L>=4&&L<=6||L>=8)?tri3(vOp*scl(L),on,float(L),0.):texture(uCol,vec3(u,L)).rgb'}, nr=texture(uNrm,vec3(u,L)).rgb; vec3 d=t/uMean[L]; ${ch ? 'diffuseColor.rgb=vc*mix(vec3(1.),d,.80); MN=vec3((nr.gb*2.-1.).yx*.55,1.);' : 'vec3 d2=texture(uCol,vec3(u,L),4.).rgb/uMean[L]; float tn=h21(vec2(PID,floor(vMt)))-.5; diffuseColor.rgb=vc*mix(vec3(1.),mix(d2,d,.26),.85)*(1.+tn*.20); MN=vec3((nr.gb*2.-1.).yx*.17,1.);'} MUV=u; float cv=dot(d,vec3(.333)); INK=ss(.42,.24,cv)*.65; }
          else if(L<17){ bool fc=L==11||L==13||L==15; KD=fc?5:1; vec2 uv=vU2; vec3 k=texture(uNrm,vec3(uv,L)).rgb, cc=pow(texture(uCol,vec3(uv,L)).rgb,vec3(.4545));
            if(fc){ if(uEye.x>.5&&uv.y>.372&&uv.y<.500&&abs(uv.x-.5)<.34){ vec2 v2=uv-vec2(0.,.2488); vec3 k2=texture(uNrm,vec3(v2,L)).rgb; k=vec3(v2.y<.262?k2.r:0.,0.,0.); cc=vec3(0.); } else if(uv.y<.30&&uv.y>.05) k.r*=ss(.262,.268,uv.y); if(gl_FrontFacing==false){} }
            INK=k.r*.97; SH=k.b; vec3 sk=vc; if(fc) sk=mix(sk,sk*vec3(.92,.42,.42),cc.r); diffuseColor.rgb=sk;
            float wh=cc.g, ir=k.g; UL=max(wh,ir); if(UL>.001){ float dk=uEye.y; vec3 ic=uIris*(1.15-.80*SH)+uIris*dk*(1.3-.7*SH)*2.4; vec3 wc=mix(vec3(.96,.95,.97)*(1.-SH*.42),vec3(.035,.012,.018),dk*step(ir,.5)*step(wh,.999)); UC=(ic*ir+wc*wh)/max(ir+wh,.001); if(dk>.5) ME+=uIris*ir*(1.-INK)*.45; }
            if(uVein>0.&&UL<.2){ float v=ss(.30,.62,cc.b)*uVein, pu=.74+.26*sin(uTime*3.2-length(vOp.xy-vec2(-.03,1.47))*14.); float hal=(fc?ss(.0,.4,cc.b)*.5:cc.r)*uVein; ME+=vec3(2.1,.10,.03)*v*pu+vec3(.22,.0,.004)*hal*pu; diffuseColor.rgb*=mix(vec3(1.),vec3(.62,.14,.15),hal*.75)*(1.-v); if(!fc) INK*=1.-v; if(fc) diffuseColor.rgb=mix(diffuseColor.rgb,sk,0.); } else if(!fc){ diffuseColor.rgb=vc; } }
          else if(L==22){ KD=2; float id=floor(vU2.x+1e-4), x=clamp(fract(vU2.x),0.,1.), y=vU2.y; PID=20.+mod(id,170.); float tn=h21(vec2(id,3.7)); float c1=.5+.17*sin(y*2.6+tn*6.); float sp=max(ss(.62+.1*tn,1.,y)*.17-abs(x-c1),ss(.72,1.,y)*.12-abs(x-.24-.1*tn)); if(sp>0.) discard; float ln=0.; for(int i=0;i<3;i++){ float q=.18+.32*float(i)+.13*h21(vec2(id,float(i)+1.)); float w=(.012+.020*h21(vec2(id,float(i)+9.)))*ss(.0,.35,y)*ss(1.,.55,y); ln=max(ln,ss(w,w*.4,abs(x-q-.05*sin(y*4.+tn*9.)))); } float fw=clamp(fwidth(vU2.x)*7.,0.,1.); INK=ln*.85*(1.-fw); diffuseColor.rgb=vc*(tn<.34?.70:tn<.72?1.:1.22); SH=ss(.12,.02,y)*.8; MUV=vec2(x,y); }
          else if(L==23){ KD=0; float w=fbm(vOp.xy*13.+vOp.z*9.); diffuseColor.rgb=vc*(.80+.40*w); INK=ss(.012,.004,abs(vn(vOp.xy*vec2(16.,30.)+vOp.z*20.)-.5))*.5; }
          else if(L==24){ KD=2; float s2=vn(vec2(atan(vOp.x,vOp.z)*26.+vOp.x*70.,vOp.y*3.)); INK=ss(.40,.30,s2)*.7; diffuseColor.rgb=vc; MUV=vec2(.5); }
          else if(L==27){ KD=4; // шерсть: пряди тушью по ходу роста, светлое брюхо с рваным краем, полосы
            vec3 fd=vec3(0.,-.50,-.86), a1=normalize(cross(on,fd)+1e-4); float fu=dot(vOp,a1), fw_=dot(vOp,fd); float n1=vn(vec2(fu*58.+PID,fw_*7.)), n2=vn(vec2(fu*130.,fw_*15.)), ms=vn(vOp.xy*8.+vOp.z*9.); float bl=ss(.40,.50,vU2.x+(n1-.5)*.42); vec3 cb=mix(vc,uIris,bl); float wv=vn(vOp.yz*6.5+3.)*3.4+abs(vOp.x)*7.; float s1=vOp.y<.62&&vOp.z>-.55?sin(vOp.y*52.+vOp.x*9.+wv*.5):sin(vOp.z*31.+wv); float str=ss(.42,.60,s1+(n1-.5)*.5+(vn(vOp.yz*9.+7.)-.5)*1.1)*uStr*(1.-bl*.75); cb=mix(cb,vc*.14,str); cb*=.90+.22*step(.5,n2)*step(.42,ms); cb=mix(cb,vec3(.035,.025,.03),ss(.90,.95,vU2.x)); diffuseColor.rgb=cb; float fk=1.-clamp(fwidth(fu)*26.,0.,1.); INK=max(ss(.045,.012,abs(n1-.5))*ss(.50,.66,ms)*.85*fk,ss(.46,.70,vU2.y)*.92); SH=ss(.16,.46,vU2.y)*.55+step(.60,n2)*step(.55,ms)*.18; }
          else if(L==26){ KD=4; vec2 u=vec2(atan(on.x,on.z)*.16+dom(vOp,on).x*.6,vOp.y)*17.; vec2 q=fract(u)-.5; float d=length(q),a=atan(q.y,q.x); float g=ss(.050,.035,abs(d-.27-.085*cos(a*4.)))+ss(.10,.085,d)+ss(.030,.018,abs(abs(q.x)+abs(q.y)-.5)); g=clamp(g,0.,1.)*(1.-clamp(fwidth(u.x)*1.6,0.,.85)); diffuseColor.rgb=mix(vc,vec3(.80,.52,.17),g); UC=vec3(g,0.,0.); }
        }`}`)
      .replace('#include <normal_fragment_maps>', `${leaf || grass ? 'normal=normalize(vNormal);' : `if(MN.x*MN.x+MN.y*MN.y>1e-5) normal=normalize(tfr(-vViewPosition,normal,MUV)*vec3(MN.xy,1.));`}`)
      .replace('#include <emissivemap_fragment>', `vec3 ALB=max(diffuseColor.rgb,vec3(.004)); ${plain ? '' : 'if(vFx>.01&&KD!=5) ME+=ALB*vFx*2.6*uGlow;'} diffuseColor.rgb=vec3(1.);`)
      .replace('#include <opaque_fragment>', `
        vec3 Vw=normalize(cameraPosition-vWp), Nw=normalize(inverseTransformDirection(normal,viewMatrix)); float ndv=clamp(dot(Vw,Nw),0.,1.), sun=dot(Nw,uSunD); vec3 Hw=normalize(uSunD+Vw);
        vec3 LL=reflectedLight.directDiffuse*3.14159/uSunI; float lo=dot(LL,vec3(.3,.55,.15))/max(dot(uSunC,vec3(.3,.55,.15)),.05); vec3 tintL=mix(uLiC,normalize(LL+.001)*1.732,.35);
        ${ch ? `float key=dot(normal,normalize(vec3(-.55,.52,.60))); float occ=clamp(lo/max(sun,.12),0.,1.); float lit=KD==5?key*.66+sun*.22+.20:key*.62+sun*.40+.08; lit-=(1.-occ)*step(.12,sun)*.12; lit-=SH*(KD==5?1.3:.75);
        float w=fwidth(lit)*.7+(KD==5||KD==1?.018:.010); float s1=smoothstep(.20-w,.20+w,lit), s2=smoothstep(.72-w,.72+w,lit);` : `float lit=lo*1.0-SH*.8; ${leaf ? 'lit+=pow(max(dot(-Vw,uSunD),0.),3.)*.8;' : ''} float w=fwidth(lit)*.7+${ground ? '.16' : leaf || grass ? '.10' : '.035'}; float s1=smoothstep(.24-w,.24+w,lit), s2=smoothstep(.80-w,.80+w,lit); float key=lit;`}
        float la=dot(ALB,vec3(.3,.55,.15)); vec3 shc=ALB*uShC, mid=ALB*tintL*.92, hi=min(ALB*tintL*1.22+la*.05,vec3(.98));
        if(KD==1||KD==5){ shc=ALB*mix(vec3(.66,.36,.40),uShC,.30); mid=ALB*mix(vec3(1.),tintL,.45); hi=mid*1.10+.02; }
        vec3 q=mix(shc,mid,s1); q=mix(q,hi,s2*(KD==5?.35:1.)); float sh_=dot(ALB,vec3(.333));
        ${ch ? 'if(KD==4||KD==0){ float dk=ss(.15,.02,la), fn=lit+ss(.35,.75,vn(vOp.xy*vec2(11.,5.)+vOp.z*8.))*.20; q+=(uShC*.075+uRim*.035+.012)*ss(.50,.54,fn)*dk; q+=(uRim*.16+uShC*.05+.03)*ss(.80,.84,fn)*dk; } q*=mix(.66,1.,ss(.0,1.15,vOp.y));' : ''}
        ${plain ? '' : `if(KD==3){ vec3 r=reflect(-Vw,Nw); float m1=r.y*.55+.45+dot(r,uSunD)*.25+.05*vn(vOp.xy*20.); vec3 d0=ALB*vec3(.16,.13,.22), d1=ALB*tintL*.62, d2=ALB*tintL*1.18+.03, d3=mix(vec3(1.),uSunC,.35)*1.05; float ww=fwidth(m1)+.012; q=mix(d0,d1,smoothstep(.26-ww,.26+ww,m1)); q=mix(q,d2,smoothstep(.58-ww,.58+ww,m1)); q=mix(q,d3,smoothstep(1.17-ww,1.17+ww,m1)); }
        if(KD==2){ vec3 T=normalize(vec3(.10*sin(vU2.x*9.),1.,.14)); vec3 H2=normalize(normalize(inverseTransformDirection(normalize(vec3(-.45,.75,.55)),viewMatrix))+Vw); float th=dot(T,H2); float sp=sqrt(max(0.,1.-th*th)); float x=MUV.x; float g=sp*(.90+.10*max(dot(Nw,H2),0.))+.012*sin(x*22.+vU2.x*3.)+.010*sin(x*61.); float hl=smoothstep(.988,.994,g)*step(.1,key+.25); q=mix(shc*1.1,ALB*mix(vec3(1.),tintL,.5),smoothstep(-.05-.03,-.05+.03,key-SH*.7+.10*sin(x*3.14))); q=mix(q,mix(ALB*3.2+.10,uRim,.25),hl*.72); }
        if(UC.r>0.&&KD==4){ float gl=step(.5,s1)*.8+.35; float sp=ss(.965,.985,dot(Nw,normalize(Vw+vec3(uSunD.x,.6,uSunD.z)*.8))+vn(vOp.xy*60.)*.05); q=mix(q,ALB*(gl+sp*1.6),UC.r); }
        float rmk=ss(.40,.26,ndv)*ss(-.10,.30,dot(Nw,normalize(vec3(uSunD.x,.25,uSunD.z)))+.10); ${ch ? 'if(KD!=5) q+=min((uRim*.80+uSunC*.40)*rmk*(.26+ALB*1.4),vec3(.62));' : 'q+=uRim*rmk*(.04+ALB*.4);'}
        if(vFx<-.01){ vec3 r=reflect(-Vw,Nw); float f=1.-ndv; vec3 nc=nacre(ndv*.8+vWp.x*.15+vWp.y*.3+uTime*.04)*mix(vec3(1.),ALB*1.4,.55); float b=step(.55,fract(dot(Nw,vec3(1.7,2.3,1.1))*1.4+ndv*.8)); vec3 cr_=nc*(.26+.44*b)+nc*pow(f,2.)*.8+vec3(1.)*ss(.93,.95,dot(Nw,Hw))*.9; ${ch ? '' : 'cr_=ALB*(.38+.95*b)+mix(ALB,vec3(1.),.30)*pow(f,2.)*.8+mix(ALB,vec3(1.),.6)*ss(.93,.95,dot(Nw,Hw))*.9;'} q=mix(q,cr_,-vFx); }`}
        ${ground ? 'if(UL>.01){ vec3 r=reflect(-Vw,normalize(vec3(sin(vWp.x*3.+uTime)*.02,1.,cos(vWp.z*3.-uTime)*.02))); q=mix(q,skyc(vec3(r.x,abs(r.y),r.z))*.8,UL*(.18+.6*pow(1.-ndv,3.))); }' : ''}
        ${grass ? 'q+=ALB*uSunC*pow(max(dot(-Vw,uSunD),0.),3.)*.7*vH;' : ''}
        ${plain ? '' : 'q=mix(q,UC*mix(vec3(1.),tintL,.3)*mix(.72,1.,s1),(KD==5?UL:0.));'}
        q=mix(q,vec3(.010,.005,.012),INK); outgoingLight=q+ME;
        outgoingLight=mix(outgoingLight,uFlashC*1.6,uFlash);
        if(uDis>0.){ float n=vn(vWp.xz*5.+vWp.y*4.)*.7+vn(vWp.xy*13.)*.3; float e=ss(.1,.0,n-uDis); outgoingLight=mix(outgoingLight,vec3(3.,.35,.16)*(.5+n),e); }
        #include <opaque_fragment>
        gl_FragColor.a=${plain ? '0.' : ch ? 'PID' : treeW ? 'vOp.y<2.?-PID:0.' : '-PID'};`)
      .replace('#include <fog_fragment>', `{ vec3 rd=vWp-cameraPosition; float fd=length(rd); rd/=fd; float f=1.-exp(-pow(max(fd-9.,0.)*uFogK.x,1.5)); f=max(f,(1.-exp(-max(fd-12.,0.)*.03))*exp(-max(vWp.y,0.)*.42)*uFogK.y*(.55+.9*fbm(vWp.xz*.05+uTime*.03))); gl_FragColor.rgb=mix(gl_FragColor.rgb,skyc(vec3(rd.x,max(rd.y,.0),rd.z)),clamp(f,0.,1.)); }`);
  };
  m.customProgramCacheKey = () => ['mh', sway, fade, ground, noFx, !!o.map, leaf, grass, ch, treeW].join();
  return m;
}

// смешивание, которое не трогает альфу (в ней номера деталей для контура)
export const keepA = (m, add = true) => { m.blending = THREE.CustomBlending; m.blendSrc = THREE.SrcAlphaFactor; m.blendDst = add ? THREE.OneFactor : THREE.OneMinusSrcAlphaFactor; m.blendSrcAlpha = THREE.ZeroFactor; m.blendDstAlpha = THREE.OneFactor; m.transparent = true; return m; };

// ─── Рендерер и постобработка ───────────────────────────────────────────
export const QUALITY = [
  { name: 'Низкое', dpr: .85, msaa: 0, shadow: 1024, ao: 0, rays: 0, grass: .22, trees: .6 },
  { name: 'Среднее', dpr: 1, msaa: 2, shadow: 2048, ao: 8, rays: 1, grass: .5, trees: 1 },
  { name: 'Высокое', dpr: 1.5, msaa: 4, shadow: 2048, ao: 12, rays: 1, grass: 1, trees: 1 },
  { name: 'Ультра', dpr: 2, msaa: 4, shadow: 4096, ao: 16, rays: 1, grass: 1.6, trees: 1 },
];
export class Gfx {
  constructor(canvas) {
    this.canvas = canvas;
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', stencil: false });
    r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.autoClear = false;
    r.outputColorSpace = THREE.LinearSRGBColorSpace; r.toneMapping = THREE.NoToneMapping;
    this.scene = new THREE.Scene(); this.scene.fog = new THREE.Fog('#888', 40, 170);
    this.cam = new THREE.PerspectiveCamera(40, 1, .4, 900);
    // орбита: yaw/pitch/zoom — цели, camYaw/camPitch/camZoom — сглаженные значения
    this.yaw = this.camYaw = 0; this.pitch = this.camPitch = .30; this.zoom = this.camZoom = isTouch ? .50 : .54; this.dist = 23; this.shake = 0; this.punch = 0; this.look = V3(); this.groundH = null;
    this.sun = new THREE.DirectionalLight('#fff', 2.5); this.sun.castShadow = true;
    const sc = this.sun.shadow.camera; sc.left = sc.bottom = -30; sc.right = sc.top = 30; sc.near = 1; sc.far = 130;
    this.sun.shadow.bias = -.0009; this.sun.shadow.normalBias = .045; this.sun.shadow.radius = 2.5;
    this.hemi = new THREE.HemisphereLight('#fff', '#444', 1.2); this.lamp = new THREE.PointLight('#ffd9ee', 0, 20, 1.3);
    this.scene.add(this.sun, this.sun.target, this.lamp); this.mkSky();
    this.fsScene = new THREE.Scene(); this.fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.fsQuad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.fsQuad.frustumCulled = false; this.fsScene.add(this.fsQuad);
    const vs = 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }', T = () => ({ value: null }), V2 = () => ({ value: new THREE.Vector2() });
    const mk = (fs, u) => new THREE.ShaderMaterial({ vertexShader: vs, fragmentShader: `${NOISE} varying vec2 v; const float N=${this.cam.near.toFixed(3)},F=${this.cam.far.toFixed(1)}; float lin(float z){ return N*F/(F-z*(F-N)); } ${fs}`, uniforms: u, depthTest: false, depthWrite: false });
    this.mBright = mk(`uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=vec3(0.); for(int i=0;i<4;i++){ vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.); c+=min(texture2D(t,v+o*px).rgb,vec3(6.)); } c*=.25; float l=max(c.r,max(c.g,c.b)); gl_FragColor=vec4(c*ss(1.3,2.3,l),1.); }`, { t: T(), px: V2() });
    this.mDown = mk(`uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=texture2D(t,v).rgb*4.; c+=texture2D(t,v+px).rgb+texture2D(t,v-px).rgb+texture2D(t,v+vec2(px.x,-px.y)).rgb+texture2D(t,v+vec2(-px.x,px.y)).rgb; gl_FragColor=vec4(c/8.,1.); }`, { t: T(), px: V2() });
    this.mUp = mk(`uniform sampler2D t; uniform sampler2D b; uniform vec2 px; void main(){ vec3 c=vec3(0.); c+=texture2D(t,v+vec2(-px.x*2.,0.)).rgb+texture2D(t,v+vec2(px.x*2.,0.)).rgb+texture2D(t,v+vec2(0.,px.y*2.)).rgb+texture2D(t,v+vec2(0.,-px.y*2.)).rgb; c+=2.*(texture2D(t,v+px).rgb+texture2D(t,v-px).rgb+texture2D(t,v+vec2(px.x,-px.y)).rgb+texture2D(t,v+vec2(-px.x,px.y)).rgb); gl_FragColor=vec4(texture2D(b,v).rgb+c/12.*.85,1.); }`, { t: T(), b: T(), px: V2() });
    // затенение в углах и складках
    this.mAO = mk(`uniform sampler2D d; uniform vec2 tn; uniform float cnt; vec3 P(vec2 u){ float z=lin(textureLod(d,u,0.).r); return vec3((u*2.-1.)*tn*z,-z); }
      void main(){ float z0=textureLod(d,v,0.).r; if(z0>.99999){ gl_FragColor=vec4(1.); return; } vec3 p=P(v), n=normalize(cross(dFdx(p),dFdy(p))); if(dot(n,p)>0.) n=-n; float R=.95, sc=R/(-p.z)/tn.y*.5, a=h21(gl_FragCoord.xy)*6.283, o=0.; sc=min(sc,.18);
        for(int i=0;i<16;i++){ if(float(i)>=cnt) break; float k=(float(i)+.5)/cnt; float t=a+float(i)*2.399; vec2 q=vec2(cos(t)*tn.y/tn.x,sin(t))*sc*sqrt(k); vec3 w=P(v+q)-p; float l=dot(w,w); o+=max(0.,dot(w,n)-.03-.0016*(-p.z))/(l+.06)*ss(R*R*1.6,0.,l); }
        gl_FragColor=vec4(vec3(clamp(1.-o/cnt*1.9,0.,1.)),1.); }`, { d: T(), tn: V2(), cnt: { value: 8 } });
    this.mBlur = mk(`uniform sampler2D t,d; uniform vec2 px; void main(){ float z=lin(texture2D(d,v).r),s=0.,w=0.; for(int i=-3;i<=3;i++){ vec2 u=v+px*float(i)*1.5; float k=exp(-abs(lin(texture2D(d,u).r)-z)*2.2)*(4.-abs(float(i))); s+=texture2D(t,u).r*k; w+=k; } gl_FragColor=vec4(vec3(s/w),1.); }`, { t: T(), d: T(), px: V2() });
    // лучи солнца
    this.mRays = mk(`uniform sampler2D d; uniform vec2 sp; uniform float k,asp; void main(){ float s=0.; vec2 st=(sp-v)/26.; vec2 u=v+st*h21(gl_FragCoord.xy); for(int i=0;i<26;i++){ vec2 q=(u-sp)*vec2(asp,1.); if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.&&textureLod(d,u,0.).r>.99999) s+=ss(.55,.0,length(q))*(1.-float(i)/34.); u+=st; } gl_FragColor=vec4(vec3(s/26.*k),1.); }`, { d: T(), sp: V2(), k: { value: 0 }, asp: { value: 1 } });
    this.mFinal = mk(`uniform sampler2D t,d,b,ao,ry; uniform vec2 px; uniform float uCut,uHurt,uUlt,uTime,uFade,uSat,uPunch,uAO,uRays,con,expo,uPaint,uLine,uImpact,uSpeed,uAsp; uniform vec3 ink,lift,gain,shT,hiT,sunC,uSpC;
      float D(vec2 o){ return texture2D(d,v+o*px).r; }
      void main(){
        vec2 uv=v,q=v-.5; vec4 src=texture2D(t,uv); vec3 c=clamp(src.rgb,0.,40.); float id=src.a, z=D(vec2(0.)), L=lin(z); bool who=id>.5;
        if(uPaint>.5&&!who){ // фон кистью: берём самую ровную из четырёх четвертей
          float r=(id<-.5?mix(.8,1.5,ss(10.,45.,L)):mix(1.5,3.0,ss(12.,60.,L)))*uLine; vec3 bc=c; float bv=1e9; for(int k=0;k<4;k++){ vec2 sg=vec2(k<2?-1.:1.,(k==0||k==2)?-1.:1.); vec3 m=vec3(0.),m2=vec3(0.); for(int i=0;i<3;i++) for(int j=0;j<3;j++){ vec3 a=min(texture2D(t,uv+sg*vec2(float(i),float(j))*r*px).rgb,vec3(6.)); m+=a; m2+=a*a; } m/=9.; m2=abs(m2/9.-m*m); float q2=(m2.r+m2.g+m2.b)/(.02+dot(m,m)); if(q2<bv){ bv=q2; bc=m; } } c=bc; }
        if(uPunch>.003){ vec3 a=vec3(0.); for(int i=0;i<8;i++){ float k=1.-uPunch*.13*float(i)/7.*dot(q,q)*3.; a+=vec3(texture2D(t,.5+q*(k+uPunch*.006)).r,texture2D(t,.5+q*k).g,texture2D(t,.5+q*(k-uPunch*.006)).b); } c=mix(c,min(a/8.,vec3(40.)),.8); }
        // тушь: силуэт толще, внутренние линии тоньше и пропадают вдали
        float wd=(who?clamp(13./max(L,3.),.62,2.3):clamp(9./max(L,3.),.55,1.25))*uLine; float wi=min(wd,uLine*(who?1.05:.8)),so=0.,si=0.; float ai=abs(id);
        for(int i=0;i<4;i++){ float an=float(i)*.7854+.39; vec2 o=vec2(cos(an),sin(an))*wd; float za=lin(D(o)),zb=lin(D(-o)); float ia=texture2D(t,uv+o*px).a, ib=texture2D(t,uv-o*px).a; vec2 oi=o*(wi/wd); float ja=texture2D(t,uv+oi*px).a, jb=texture2D(t,uv-oi*px).a;
          float zm=min(L,min(za,zb)), nid=zm==L?ai:zm==za?abs(ia):abs(ib); float jump=ss(.05+L*.006,.12+L*.014,abs(za+zb-2.*L)); if(nid>.5) so=max(so,jump); else if(ai<.5&&abs(ia)<.5&&abs(ib)<.5) so=max(so,jump*.22*ss(.6+L*.03,1.6+L*.06,abs(za+zb-2.*L)));
          if(abs(ia-id)>.5&&min(abs(ia),ai)<.5&&((ai>.5)?L<za+.06:za<L+.06)) so=1.; if(abs(ib-id)>.5&&min(abs(ib),ai)<.5&&((ai>.5)?L<zb+.06:zb<L+.06)) so=1.;
          if(max(ja-id,jb-id)>.5&&min(min(abs(ja),abs(jb)),ai)>.5) si=1.; }
        float lum=dot(c,vec3(.3,.55,.15)); float gl=ss(2.6,1.1,lum); float ln=max(so*mix(1.,.55,ss(18.,70.,L)),si*(who?ss(26.,9.,L):ss(34.,8.,L)*.85))*gl; vec3 inkC=mix(ink,c*.42,ss(16.,80.,L));
        if(uAO>0.&&!who){ float o=mix(1.,texture2D(ao,uv).r,uAO*(1.-ss(40.,95.,L))); c*=mix(shT*.62,vec3(1.),ss(.35,.80,o)*.6+o*.4); }
        c=mix(c,inkC,ln);
        c+=texture2D(b,uv).rgb*.62; c+=texture2D(ry,uv).rgb*sunC*uRays;
        c*=gain*expo; c+=lift; lum=dot(c,vec3(.3,.55,.15)); c=mix(vec3(lum),c,uSat);
        c*=mix(shT,vec3(1.),ss(.0,.42,lum)); c*=mix(vec3(1.),hiT,ss(.35,1.1,lum)*.8);
        c=max(c,0.); c=pow(c/.22,vec3(con))*.22; c=mix(c,.62+.38*(1.-exp(-(c-.62)/.38)),step(.62,c));
        float vg=dot(q,q); c*=1.-vg*.70; c=mix(c,vec3(.55,.02,.02),uHurt*ss(.10,.5,vg)*.85); { float sm=vn(vec2(atan(q.y,q.x)*7.,length(q)*6.-uTime*1.3)); c=mix(c,vec3(.10,.0,.008),uUlt*ss(.42,.62,length(q*vec2(1.05,1.))+(sm-.5)*.28)*.88); c+=vec3(.42,.015,.01)*uUlt*ss(.05,.0,abs(length(q*vec2(1.05,1.))+(sm-.5)*.28-.50))*.5; }
        if(uSpeed>.01){ float an=atan(q.y,q.x*uAsp); float k=vn(vec2(an*44.,floor(uTime*20.)*3.7)); float sl=ss(.58,.70,k)*ss(.26,.60,length(q*vec2(1.25,1.))+(k-.62)*.45)*uSpeed; c=mix(c,uSpC,sl); }
        if(uImpact>.01){ float l2=dot(clamp(src.rgb,0.,4.),vec3(.3,.55,.15)); bool rd=src.r>src.g*2.4&&src.r>.55; vec3 bw=who?vec3(step(.16,l2)):vec3(.0); bw=mix(bw,vec3(1.)-bw,ln); if(!who){ float an=atan(q.y,q.x*uAsp); float k=vn(vec2(an*60.,7.)); bw=mix(bw,vec3(1.),ss(.60,.66,k)*ss(.22,.40,length(q))); } if(rd) bw=vec3(.86,.02,.03); c=mix(c,bw,uImpact); }
        c=pow(max(c,0.),vec3(1./2.2)); c+=(h21(gl_FragCoord.xy+fract(uTime)*71.)-.5)*.014; gl_FragColor=vec4(c*uFade,uCut>.5?max(step(z,.99999),step(.4,ln)):1.); }`,
      { uCut: { value: 0 }, t: T(), d: T(), b: T(), ao: T(), ry: T(), px: V2(), uHurt: { value: 0 }, uUlt: { value: 0 }, uPunch: { value: 0 }, uPaint: { value: 1 }, uLine: { value: 1 }, uImpact: { value: 0 }, uSpeed: { value: 0 }, uSpC: { value: COL('#0a0508') }, uAsp: { value: 1.6 }, uAO: { value: 0 }, uRays: { value: 0 }, uTime: U.time, uFade: { value: 1 }, uSat: { value: 1.12 }, con: { value: 1.08 }, expo: { value: 1 }, ink: { value: COL('#0a0609') }, lift: { value: new THREE.Color(0, 0, 0) }, gain: { value: new THREE.Color(1, 1, 1) }, shT: { value: new THREE.Color(.8, .78, 1) }, hiT: { value: new THREE.Color(1, 1, 1) }, sunC: U.sunC });
    this._v = V3(); this._w = V3(); this.camPos = V3(); this.follow = V3(); this.setQuality(1); this.fx = new Fx(this.scene);
  }
  mkSky() {
    const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: true, uniforms: { ...SKYU, t: U.time, fl: { value: 0 } }, vertexShader: 'varying vec3 d; void main(){ d=position; vec4 p=projectionMatrix*vec4(mat3(viewMatrix)*position,1.); gl_Position=p.xyww; }',
      fragmentShader: `varying vec3 d; uniform float t,fl; ${NOISE}${SKY}
      void main(){ vec3 r=normalize(d); float h=clamp(r.y,0.,1.); vec3 raw=mix(skyT(vec3(r.x,max(r.y,.02),r.z),0.),skyT(vec3(r.x,max(r.y,.10),r.z),4.5),ss(.27,.13,r.y)); vec3 c=raw*mix(uHor,uZen,pow(h,.55)); float lum=dot(raw,vec3(.33)); float night=uSky.y; c=mix(c,skyc(r),ss(.10,.0,r.y));
        // вторая гряда облаков, которая плывёт
        if(r.y>.01){ vec2 p=r.xz/(r.y+.22); float n=fbm(p*1.3+vec2(t*.010,t*.004)); float k=ss(.50,.82,n+fbm(p*4.1-t*.02)*.25)*uSky.x*ss(.02,.25,r.y); c=mix(c,c*(.45+.35*n)+uSunC*pow(max(dot(r,uSunD),0.),5.)*.10,k*.75); }
        if(night>.01){ vec2 g=r.xz/(abs(r.y)+.35)*52.; vec2 id=floor(g); float q=h21(id); vec2 o=fract(g)-.5-(vec2(h21(id+3.),h21(id+7.))-.5)*.6; float st=ss(.075,.0,length(o))*step(.82,q)*(.45+.55*sin(t*(1.+q*3.)+q*40.)); c+=vec3(.85,.9,1.)*st*night*.9*ss(.06,.35,r.y)*ss(.9,.2,lum); }
        float R=uSky.z, a=acos(clamp(dot(r,uSunD),-1.,1.)); vec3 ux=normalize(cross(vec3(0.,1.,0.),uSunD)),uy=cross(uSunD,ux); vec2 dp=vec2(dot(r,ux),dot(r,uy))/max(R,.001);
        if(uSky.w<.5){ float disc=ss(R*1.02,R*.97,a); float cr=night>.5?(.55+.6*fbm(dp*2.1+4.))*(1.-.35*ss(.5,.7,fbm(dp*1.1+9.))):1.; c=mix(c,uSunC*(night>.5?.95:2.6)*cr,disc*ss(1.6,.5,lum*fl)); c+=uSunC*exp(-a/max(R*1.6,.03))*.30; }
        else { // расколотая звезда над Кратером: обломки по кольцу и рваный свет
          float an=atan(dp.y,dp.x), d0=length(dp); vec2 cell=vec2(floor(an*2.2),floor(d0*2.6)); float jt=h21(cell); float gap=ss(.0,.09,abs(fract(an*2.2+vn(vec2(d0*3.,2.))*.35)-.5)-.38+.02)+ss(.0,.10,abs(fract(d0*2.6+vn(vec2(an*2.,7.))*.4)-.5)-.38); float body=ss(1.02,.96,d0+.10*(vn(dp*5.)-.5))*(1.-clamp(gap,0.,1.)); vec3 st=vec3(.16,.07,.08)*(.4+fbm(dp*4.))*(.8+jt); vec3 gl=vec3(3.4,.55,.28)*ss(1.15,.1,d0); c=mix(c,gl*(.35+.5*vn(vec2(an*3.,t*.2))),ss(1.10,.98,d0)); c=mix(c,st,body); c+=vec3(1.6,.24,.14)*exp(-max(d0-1.,0.)*2.1)*.55*(.6+.6*vn(vec2(an*5.,d0*1.2-t*.12))); float rg=length(vec2(dp.x*.96+dp.y*.28,(dp.y*.96-dp.x*.28)*3.6)); float deb=step(.63,h21(floor(vec2(an*16.+t*.03,rg*5.))))*ss(.35,.0,abs(rg-2.15)); c=mix(c,vec3(.22,.10,.10),deb*.85*step(1.,d0)); }
        gl_FragColor=vec4(c,0.); }` });
    const k = this.skyM = new THREE.Mesh(new THREE.SphereGeometry(10, 48, 28), m); k.frustumCulled = false; k.renderOrder = -10; this.scene.add(k);
  }
  setQuality(q) { this.q = q; this.Q = QUALITY[q]; const s = this.sun.shadow; s.mapSize.set(this.Q.shadow, this.Q.shadow); if (s.map) { s.map.dispose(); s.map = null; } this.resize(true); }
  resize(force) {
    const w = Math.max(2, this.canvas.clientWidth), h = Math.max(2, this.canvas.clientHeight), p = Math.min(devicePixelRatio || 1, this.Q.dpr) * (this._dyn ?? 1);
    if (!force && w === this.w && h === this.h && p === this.p) return; this.w = w; this.h = h; this.p = p; this.r.setPixelRatio(p); this.r.setSize(w, h, false);
    const W = Math.floor(w * p), H = Math.floor(h * p), HF = THREE.HalfFloatType, RT = (a, b, t = HF) => new THREE.WebGLRenderTarget(Math.max(2, a), Math.max(2, b), { type: t, depthBuffer: false });
    this.rt?.dispose(); this.rt?.depthTexture?.dispose(); this.mips?.forEach(m => { m.a.dispose(); m.b.dispose(); }); for (const k of ['ao1', 'ao2', 'ry1']) this[k]?.dispose();
    this.rt = new THREE.WebGLRenderTarget(W, H, { type: HF, samples: this.Q.msaa, depthTexture: new THREE.DepthTexture(W, H, THREE.UnsignedIntType) }); this.ao1 = RT(W >> 1, H >> 1, THREE.UnsignedByteType); this.ao2 = RT(W >> 1, H >> 1, THREE.UnsignedByteType); this.ry1 = RT(W >> 2, H >> 2, THREE.UnsignedByteType);
    this.mips = []; let a = W >> 1, b = H >> 1; for (let i = 0; i < 5; i++) { a = Math.max(2, a); b = Math.max(2, b); this.mips.push({ a: RT(a, b), b: RT(a, b), w: a, h: b }); a >>= 1; b >>= 1; }
    this.cam.aspect = w / h; this.cam.updateProjectionMatrix();
  }
  pass(mat, rt) { this.fsQuad.material = mat; this.r.setRenderTarget(rt); this.r.render(this.fsScene, this.fsCam); }
  theme(th) {
    const F = this.mFinal.uniforms, az = th.sunA ?? -2.2, el = th.sunE ?? .75, G = th.grade ?? {}; U.sunD.value.set(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)); U.sunC.value.set(th.sun); U.hor.value.set(th.hor ?? th.fog).multiplyScalar(th.skyI ?? 1); U.zen.value.set(th.zen ?? th.sky).multiplyScalar(th.skyI ?? 1); U.cloud.value.set(th.cloud ?? '#ffffff'); U.fogK.value.set(th.fogD ?? .0125, th.mist ?? .35, th.scat ?? .5, 0); U.sky.value.set(th.cover ?? .5, th.night ? 1 : 0, th.disc ?? .05, th.aurora ?? 0);
    this.scene.fog.color.set(th.hor ?? th.fog); this.scene.background = COL(th.hor ?? th.fog); this.sun.color.set(th.sun); this.sun.intensity = th.sunI; this.hemi.color.set(th.sky); this.hemi.groundColor.set(th.hemiG); this.hemi.intensity = th.hemiI ?? (th.night ? 1.25 : 1.45);
    U.skyT.value = AS.sky[th.sky_ ?? 'sky_fire']; MATU.uCol.value = AS.col; MATU.uNrm.value = AS.nrm; { const u0 = th.sky_ === 'sky_cold' ? .6025 : .6357, a = Math.atan2(U.sunD.value.z, U.sunD.value.x) / 6.28318 + .5; U.fogK.value.w = u0 - a; }
    U.sunI.value = th.sunI; U.shC.value.set(th.shade ?? (th.night ? '#6c78ac' : '#8d80ac')); U.liC.value.set('#ffffff').lerp(U.sunC.value, .42);
    U.rim.value.set(th.rim ?? th.sun); this.lamp.intensity = th.night ? 18 : 5; F.uSat.value = G.sat ?? .98; F.con.value = G.con ?? 1.10; F.expo.value = G.exp ?? 1; F.shT.value.set(...(G.sh ?? [.80, .80, 1.02])); F.hiT.value.set(...(G.hi ?? [1.06, 1.0, .93])); this.fx.weather(th.air);
  }
  // чёрно-белый кадр на t секунд и линии скорости
  impact(t = .07) { this.imp = Math.max(this.imp ?? 0, t); }
  speed(v) { this.spd = Math.max(this.spd ?? 0, v); }
  // вращение и приближение
  orbit(dx, dy) { this.yaw -= dx; this.pitch = Math.min(1.36, Math.max(.06, this.pitch + dy)); }
  zoomBy(k) { this.zoom = Math.min(1.35, Math.max(.16, this.zoom * k)); }
  updateCam(target, dt, snap) {
    const e = (r) => snap ? 1 : 1 - Math.exp(-dt * r); this.follow.lerp(target, e(9)); this.camYaw += (this.yaw - this.camYaw) * e(18); this.camPitch += (this.pitch - this.camPitch) * e(18); this.camZoom += (this.zoom - this.camZoom) * e(11);
    const z = this.camZoom, port = this.w < this.h, d = this.dist * z * (port ? 1.1 : 1), p = this.camPitch, C = Math.cos(p); const fov = (port ? 52 : 38 + 14 * Math.max(0, 1 - z / .75)) + this.punch * 5; if (Math.abs(fov - this.cam.fov) > .02) { this.cam.fov = fov; this.cam.updateProjectionMatrix(); }
    this.look.copy(this.follow); this.look.y += 1.25 + .30 * Math.max(0, 1 - z / .5) + d * .085 * Math.max(0, 1 - p / .9); this.camPos.set(this.look.x + Math.sin(this.camYaw) * C * d, this.look.y + Math.sin(p) * d, this.look.z + Math.cos(this.camYaw) * C * d);
    const gh = (this.groundH ? Math.max(0, this.groundH(this.camPos.x, this.camPos.z)) : 0) + .55; if (this.camPos.y < gh) this.camPos.y = gh;
    this.shake = Math.max(0, this.shake - dt * 2.6); this.punch = Math.max(0, this.punch - dt * 2.4); const s = this.shake * this.shake * .5 * Math.min(1, z + .35), t = U.time.value * 47;
    this.cam.position.copy(this.camPos).add(this._v.set(Math.sin(t) * s, Math.sin(t * 1.3 + 1) * s, Math.cos(t * .9) * s)); this.cam.lookAt(this.look); this.sync(target);
  }
  sync(target) { // всё, что зависит от камеры: тени, туман, луч взгляда на героя
    this.cam.updateMatrixWorld(); const f = this._w.set(-Math.sin(this.camYaw), 0, -Math.cos(this.camYaw)).multiplyScalar(9 * Math.min(1, this.camZoom + .2)).add(this.follow); const q = 60 / this.Q.shadow; f.x = Math.round(f.x / q) * q; f.z = Math.round(f.z / q) * q; f.y = 0;
    this.sun.target.position.copy(f); this.sun.position.copy(f).addScaledVector(U.sunD.value, 60); this.lamp.position.set(target.x + Math.sin(this.camYaw) * 4, 6.5, target.z + Math.cos(this.camYaw) * 4);
    U.playerV.value.copy(target).setY((target.y || 0) + 1).applyMatrix4(this.cam.matrixWorldInverse); U.playerV.value.z *= -1; this.focus = f;
  }
  tick(dt) { const F = this.mFinal.uniforms; this.imp = Math.max(0, (this.imp ?? 0) - dt); F.uImpact.value = this.imp > 0 ? 1 : 0; this.spd = Math.max(0, (this.spd ?? 0) - dt * 3.2); F.uSpeed.value = Math.min(1, this.spd); }
  render() {
    const r = this.r, F = this.mFinal.uniforms, Q = this.Q; r.setRenderTarget(this.rt); r.clear(); r.render(this.scene, this.cam); const dt = this.rt.depthTexture;
    const M = this.mips; let u = this.mBright.uniforms; u.t.value = this.rt.texture; u.px.value.set(.5 / M[0].w, .5 / M[0].h); this.pass(this.mBright, M[0].a);
    for (let i = 1; i < M.length; i++) { u = this.mDown.uniforms; u.t.value = M[i - 1].a.texture; u.px.value.set(1 / M[i - 1].w, 1 / M[i - 1].h); this.pass(this.mDown, M[i].a); }
    let src = M[M.length - 1].a; for (let i = M.length - 2; i >= 0; i--) { u = this.mUp.uniforms; u.t.value = src.texture; u.b.value = M[i].a.texture; u.px.value.set(1 / M[i + 1].w, 1 / M[i + 1].h); this.pass(this.mUp, M[i].b); src = M[i].b; }
    F.uAO.value = Q.ao ? 1 : 0; if (Q.ao) { const tn = Math.tan(this.cam.fov * Math.PI / 360); u = this.mAO.uniforms; u.d.value = dt; u.tn.value.set(tn * this.cam.aspect, tn); u.cnt.value = Q.ao; this.pass(this.mAO, this.ao1); u = this.mBlur.uniforms; u.d.value = dt; u.t.value = this.ao1.texture; u.px.value.set(1 / this.ao1.width, 0); this.pass(this.mBlur, this.ao2); u.t.value = this.ao2.texture; u.px.value.set(0, 1 / this.ao1.height); this.pass(this.mBlur, this.ao1); F.ao.value = this.ao1.texture; }
    F.uRays.value = 0; if (Q.rays) { const s = this._v.copy(U.sunD.value).multiplyScalar(300).add(this.cam.position).project(this.cam), fr = this._w.set(0, 0, -1).applyQuaternion(this.cam.quaternion).dot(U.sunD.value); if (fr > .15 && Math.abs(s.x) < 1.7 && Math.abs(s.y) < 1.9) { u = this.mRays.uniforms; u.d.value = dt; u.sp.value.set(s.x * .5 + .5, s.y * .5 + .5); u.k.value = Math.min(1, (fr - .15) * 2.2); u.asp.value = this.cam.aspect; this.pass(this.mRays, this.ry1); F.ry.value = this.ry1.texture; F.uRays.value = (this.rays ?? .75); } }
    F.uLine.value = Math.min(1.7, Math.max(.75, this.h / 860)); F.uAsp.value = this.cam.aspect; F.uPunch.value = this.punch; F.t.value = this.rt.texture; F.d.value = dt; F.b.value = src.texture; F.px.value.set(Math.max(1, this.p) / this.rt.width, Math.max(1, this.p) / this.rt.height); this.pass(this.mFinal, null);
  }
  // снимок любой сцены тем же рисованным проходом: портреты, кадры комикса, картинки трактатов
  snap(scene, cam, w, h, o = {}) {
    const r = this.r, k = o.ss ?? 2, W = Math.round(w * k), H = Math.round(h * k), F = this.mFinal.uniforms, rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, depthTexture: new THREE.DepthTexture(W, H, THREE.UnsignedIntType) }), out = new THREE.WebGLRenderTarget(W, H, { depthBuffer: false, type: THREE.UnsignedByteType }), keep = {}; this.blk ??= (() => { const t = new THREE.DataTexture(new Uint8Array(4), 1, 1); t.needsUpdate = true; return t; })();
    for (const n in F) keep[n] = F[n].value?.clone && !F[n].value.isTexture ? F[n].value.clone() : F[n].value; const bg = scene.background; if (o.bg !== undefined) { scene.background = null; r.setClearColor(o.bg, 0); } else r.setClearColor(0, 0);
    r.setRenderTarget(rt); r.clear(); const auto = r.shadowMap.autoUpdate; r.render(scene, cam); r.setClearColor(0, 0); F.t.value = rt.texture; F.d.value = rt.depthTexture; F.b.value = this.blk; F.ry.value = this.blk; F.ao.value = this.blk; F.uAO.value = 0; F.uRays.value = 0; F.uPunch.value = 0; F.uHurt.value = 0; F.uUlt.value = o.ult ?? 0; F.uImpact.value = o.impact ?? 0; F.uSpeed.value = o.speed ?? 0; if (o.spC) F.uSpC.value.set(o.spC); F.uAsp.value = w / h; F.uCut.value = o.cut ? 1 : 0; F.uFade.value = 1; F.uPaint.value = o.paint ?? 1; F.px.value.set(k / W, k / H); F.uLine.value = (o.line ?? 1) * Math.min(1.7, Math.max(.6, h / 640)); if (o.sat !== undefined) F.uSat.value = o.sat; if (o.exp) F.expo.value = o.exp;
    this.pass(this.mFinal, out); const px = new Uint8Array(W * H * 4); r.readRenderTargetPixels(out, 0, 0, W, H, px); r.setRenderTarget(null); scene.background = bg; for (const n in F) { const v = F[n].value; if (v?.copy && !v.isTexture) v.copy(keep[n]); else F[n].value = keep[n]; } F.uCut.value = 0; rt.depthTexture.dispose(); rt.dispose(); out.dispose();
    const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'), im = x.createImageData(W, H), row = W * 4; for (let j = 0; j < H; j++) im.data.set(px.subarray((H - 1 - j) * row, (H - j) * row), j * row); x.putImageData(im, 0, 0); const e = document.createElement('canvas'); e.width = w; e.height = h; const y = e.getContext('2d'); y.imageSmoothingQuality = 'high'; y.drawImage(c, 0, 0, w, h); return o.canvas ? e : e.toDataURL(o.cut ? 'image/png' : 'image/jpeg', .88);
  }
  // портрет модели
  shot(group, w, h, { y = 1.1, d = 4, fov = 30, yaw = .45, py = .10, x = 0, ...o } = {}) {
    this.ps ??= (() => { const s = new THREE.Scene(), l = new THREE.DirectionalLight('#fff', 3); l.position.set(-2.4, 3.2, 3.6); s.add(l, l.target); return s; })(); const sc = this.ps; sc.add(group); const ry = group.rotation.y; group.rotation.y = yaw; const cam = new THREE.PerspectiveCamera(fov, w / h, this.cam.near, this.cam.far); cam.position.set(x, y + py, d); cam.lookAt(x, y, 0); cam.updateMatrixWorld();
    const sv = [U.playerV, U.fogK, U.sunD, U.sunC, U.rim, U.shC, U.liC].map(u => [u, u.value.clone()]), si = U.sunI.value; U.playerV.value.set(0, 0, 0); U.fogK.value.set(0, 0, .3, 0); U.sunD.value.set(-2.4, 3.2, 3.6).normalize(); U.sunC.value.set('#fff2e6'); U.rim.value.set(o.rim ?? '#ff9a7a'); U.shC.value.set('#7d6f9e'); U.liC.value.set('#fff8f2'); U.sunI.value = 3; const u = this.snap(sc, cam, w, h, { cut: 1, sat: 1.05, ...o }); for (const [q, v] of sv) q.value.copy(v); U.sunI.value = si; sc.remove(group); group.rotation.y = ry; return u;
  }
}
