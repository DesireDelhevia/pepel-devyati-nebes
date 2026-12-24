# Могила Клинков: задник, земля, предметы
from env import *
import sys
ext('leaf','#120a14 #22121e #3a1c2a #5c2a34 #8c4040 #c46a50')
H1=360; WL=1024; rg=np.random.RandomState(1)
def swordy(kind,ppm,ang,P,**k):
    r=Rel(); W[kind](r); r.L=[q for q in r.L if q[5]>-.013]; w=h=int(ppm*2.7)+8; return mono(r,w,h,ppm,(w/2,h/2),ang,P,4,**k),w,h
def skyl():
    S=sky(8,H1,[(0,'#0a0818'),(.20,'#1a0f2c'),(.42,'#3c1a3a'),(.58,'#7a2c42'),(.70,'#b8483f'),(.82,'#d8704a'),(1,'#e08a58')]); return rgba(np.tile(S,(1,8,1))[:, :64])
def layers():
    L={}
    L['sky']=skyl()
    L['moon']=moon(52,pal('#8e2c34 #c0483a #e2704a #f49a62 #ffc488 #ffe6b8'),7,hexc('#e8784e'))
    L['cloud']=clouds(WL,200,pal('#2a1230 #4a1c3a #7a2c42 #b84c48 #f08a5c'),11,4,9,.50,.20,(1,-1),1.,(.62,.30))
    M,_=mounts(WL,H1,232,96,pal('#5a2444 #742c48 #943a4c #c05a50'),5,5,.5,'#c8604a',62,tex=.7); L['far']=M
    M,_=mounts(WL,H1,262,80,pal('#34163a #46203e #642c44 #8c3e48'),9,7,.52,'#9a4248',58,tex=.9); L['mid']=M
    P3=pal('#1c0c22 #2a1228 #46202f #8a3c3c #d8694a'); hill=np.zeros((H1,WL,4),np.uint8); t=fbm(WL,1,3,1,3,4,.45)[0]; top=(282-52*(t-t.min())/(t.max()-t.min()))
    for k,x,p,a in (('sw_dawn',150,150,101),('hv_moon',430,128,81),('sw_night',690,140,99),('sw_iron',900,120,77),('sp_ember',560,84,97)):
        s,w,h=swordy(k,p,math.radians(-a),P3); over(hill,s,x-w//2,int(top[x]-p*.74)-h//2)
    for i in range(210):
        x=rg.randint(0,WL); p=rg.uniform(16,34); s,w,h=swordy(['sw_iron','sw_dawn','sw_night','hv_moon','sp_ember'][rg.choice(5,p=[.4,.2,.16,.12,.12])],p,math.radians(-90+rg.uniform(-24,24)),P3[:4]); wrapover(hill,s,x-w//2,int(top[x]-p*rg.uniform(.5,.8))-h//2+4)
    yy=np.arange(H1)[:,None]; g=(yy>=top[None]); tx=fbm(WL,H1,40,20,8,4); hc=rampd(np.clip(.25+(tx-.5)*1.2+.6*np.exp(-(yy-top[None])/4),0,1),P3[:4],.6); hill[g]=0; hill[g,:3]=hc[g]; hill[g,3]=255; fogfade(hill,'#5a2438',258,330,.9); L['hill']=hill
    # ближний ряд: мёртвые сосны, стелы, фонари
    P4=pal('#120818 #1c0c20 #2e1428 #562430 #a04a40'); near=np.zeros((H1,WL,4),np.uint8); t=fbm(WL,1,4,1,23,4,.45)[0]; top=(318-30*(t-t.min())/(t.max()-t.min()))
    for x,s_,H_,dead,le in ((90,3,4.2,1,.5),(360,8,3.6,1,-.6),(640,14,4.6,1,.4),(860,21,3.3,1,-.3)):
        r=pine(s_,H_,dead=True,lean=le); im=mono(r,220,230,46,(110,222),0,P4); wrapover(near,im,x-110,int(top[x])-220)
    for i in range(60):
        x=rg.randint(0,WL); p=rg.uniform(26,46); s,w,h=swordy(['sw_iron','sw_dawn','sw_night','hv_moon'][rg.randint(4)],p,math.radians(-90+rg.uniform(-26,26)),P4); wrapover(near,s,x-w//2,int(top[x]-p*rg.uniform(.45,.75))-h//2+5)
    yy=np.arange(H1)[:,None]; g=(yy>=top[None]); hc=rampd(np.clip(.2+(np.roll(tx,200,1)-.5)*1.1+.6*np.exp(-(yy-top[None])/3),0,1),P4[:4],.6); near[g]=0; near[g,:3]=hc[g]; near[g,3]=255; L['near']=near
    return L
def save(d,L):
    os.makedirs(d,exist_ok=True)
    for k,v in L.items(): cv2.imwrite(f'{d}/{k}.png',cv2.cvtColor(v,cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_PNG_COMPRESSION,9])
def mock(L,cam=300,w=699,h=322,par=dict(sky=0,moon=.01,cloud=.03,far=.07,mid=.14,hill=.3,near=.55),dy=-24):
    im=np.zeros((h,w,3),np.uint8)
    for k,p in par.items():
        a=L[k]
        if k=='sky': over(im,np.tile(a,(1,12,1))[:, :w],0,dy)
        elif k=='moon': over(im,a,430-92,2)
        else: q=np.roll(a,-int(cam*p),1); over(im,q[:,:w],0,dy+(20 if k=='cloud' else 0))
    return im
if __name__=='__main__':
    L=layers(); save('/home/claude/blade/out/l0',L); im=mock(L); cv2.imwrite('/tmp/e1.png',cv2.resize(im,None,fx=3,fy=3,interpolation=0)[...,::-1]); os.system('du -sh /home/claude/blade/out/l0; ls -la /home/claude/blade/out/l0')
