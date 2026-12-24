// растеризатор, свет и ткань для пиксельных спрайтов. gcc -O3 -march=native -ffast-math -shared -fPIC
#include <math.h>
#include <string.h>
#include <stdlib.h>
#define MN(a,b) ((a)<(b)?(a):(b))
#define MX(a,b) ((a)>(b)?(a):(b))
// V: x px, y px (вниз), z глубина (больше = дальше). N: нормали вида (x вправо, y вниз, z к зрителю)
void raster(int W,int H,const float*V,const float*N,const float*A,int m,const int*F,const int*M,const unsigned char*two,float*Z,float*No,float*At,int*Id,unsigned char*Bk){
  for(int f=0;f<m;f++){ const int a=F[3*f],b=F[3*f+1],c=F[3*f+2]; const float*p=V+3*a,*q=V+3*b,*r=V+3*c;
    float ar=(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]); if(fabsf(ar)<1e-9f) continue; int back=ar>0; if(back&&!two[f]) continue; // лицом: против часовой в мире = по часовой при y вниз => ar<0
    int x0=(int)floorf(MX(0,MN(p[0],MN(q[0],r[0])))),x1=(int)ceilf(MN(W-1,MX(p[0],MX(q[0],r[0])))),y0=(int)floorf(MX(0,MN(p[1],MN(q[1],r[1])))),y1=(int)ceilf(MN(H-1,MX(p[1],MX(q[1],r[1])))); float ia=1/ar;
    for(int y=y0;y<=y1;y++) for(int x=x0;x<=x1;x++){ float X=x+.5f,Y=y+.5f; float w0=((q[0]-X)*(r[1]-Y)-(q[1]-Y)*(r[0]-X))*ia,w1=((r[0]-X)*(p[1]-Y)-(r[1]-Y)*(p[0]-X))*ia,w2=1-w0-w1; if(w0<-1e-5f||w1<-1e-5f||w2<-1e-5f) continue; float z=w0*p[2]+w1*q[2]+w2*r[2]; int i=y*W+x; if(z>=Z[i]) continue; Z[i]=z;
      if(!No) continue; float n0=w0*N[3*a]+w1*N[3*b]+w2*N[3*c],n1=w0*N[3*a+1]+w1*N[3*b+1]+w2*N[3*c+1],n2=w0*N[3*a+2]+w1*N[3*b+2]+w2*N[3*c+2]; float l=1/sqrtf(n0*n0+n1*n1+n2*n2+1e-12f); if(back) l=-l; No[3*i]=n0*l;No[3*i+1]=n1*l;No[3*i+2]=n2*l; At[2*i]=w0*A[2*a]+w1*A[2*b]+w2*A[2*c]; At[2*i+1]=w0*A[2*a+1]+w1*A[2*b+1]+w2*A[2*c+1]; Id[i]=M[f]; Bk[i]=back; } } }
// свет: L — ключевой со своей тенью, O — затенение щелей. LM: 3x4 из вида в карту тени
void shade(int W,int H,const float*Z,const float*N,const int*Id,const float*l,int S,const float*SZ,const float*LM,float bias,float aor,float*L,float*O){
  static const float K[16][2]={{1,0},{.92,.38},{.7,.7},{.38,.92},{0,1},{-.38,.92},{-.7,.7},{-.92,.38},{-1,0},{-.92,-.38},{-.7,-.7},{-.38,-.92},{0,-1},{.38,-.92},{.7,-.7},{.92,-.38}};
  for(int y=0;y<H;y++) for(int x=0;x<W;x++){ int i=y*W+x; if(!Id[i]){L[i]=O[i]=0;continue;} const float*n=N+3*i; float d=n[0]*l[0]+n[1]*l[1]+n[2]*l[2]; float sh=1;
    if(d>0&&SZ){ float p[3]={x+.5f+n[0]*1.5f,y+.5f+n[1]*1.5f,Z[i]-n[2]*1.5f}; float u=LM[0]*p[0]+LM[1]*p[1]+LM[2]*p[2]+LM[3],v=LM[4]*p[0]+LM[5]*p[1]+LM[6]*p[2]+LM[7],w=LM[8]*p[0]+LM[9]*p[1]+LM[10]*p[2]+LM[11]; float s=0; for(int b=-1;b<=1;b++)for(int a=-1;a<=1;a++){ int U=(int)(u+a*1.3f),Vv=(int)(v+b*1.3f); s+= (U<0||Vv<0||U>=S||Vv>=S)?1:(SZ[Vv*S+U]>w-bias); } sh=s/9; }
    L[i]=MX(0,d)*sh; float o=0; float iz=1/MX(n[2],.25f),gx=MX(-3,MN(3,n[0]*iz)),gy=MX(-3,MN(3,n[1]*iz)); for(int k=0;k<16;k++) for(int j=1;j<=3;j++){ float r=aor*j/3; int X=x+(int)(K[k][0]*r),Y=y+(int)(K[k][1]*r); if(X<0||Y<0||X>=W||Y>=H) continue; float dz=Z[i]+gx*(X-x)+gy*(Y-y)-Z[Y*W+X]; if(!Id[Y*W+X]) continue; float t=dz/(r+1); if(t>.25f&&dz<aor*3.5f) o+=MN(1,(t-.25f)*1.4f); } O[i]=1-MN(1,o/22); } }
static unsigned rs=1234567; static float rnd(){ rs^=rs<<13; rs^=rs>>17; rs^=rs<<5; return (rs&0xffffff)/8388608.f-1; }
// XPBD: X,Vv — состояние; T0,T1 — цели закреплённых; cap0,cap1 — капсулы (a,b,r0,r1)
void sim(int n,float*X,float*Vv,const float*im,const unsigned char*pin,const float*T0,const float*T1,const float*rad,int nc,const int*C,const float*rest,const float*comp,int nf,const int*F,float aero,int ncap,const float*c0,const float*c1,int sub,float dt,const float*g,const float*wind,const float*drag,float turb,float floorz){
  float h=dt/sub; float*P=malloc(n*12),*W=calloc(n,12); 
  for(int s=0;s<sub;s++){ float t=(s+1.f)/sub; memcpy(P,X,n*12); memset(W,0,n*12);
    for(int f=0;f<nf;f++){ const int a=F[3*f],b=F[3*f+1],c=F[3*f+2]; float e[3],k[3],m[3],v[3]; for(int j=0;j<3;j++){e[j]=X[3*b+j]-X[3*a+j];k[j]=X[3*c+j]-X[3*a+j];v[j]=wind[j]-(Vv[3*a+j]+Vv[3*b+j]+Vv[3*c+j])/3;} m[0]=e[1]*k[2]-e[2]*k[1];m[1]=e[2]*k[0]-e[0]*k[2];m[2]=e[0]*k[1]-e[1]*k[0]; float l=sqrtf(m[0]*m[0]+m[1]*m[1]+m[2]*m[2])+1e-9f; float q=(v[0]*m[0]+v[1]*m[1]+v[2]*m[2])/(l*l)*l*aero; for(int j=0;j<3;j++){ float w=q*m[j]/l*l; W[3*a+j]+=w;W[3*b+j]+=w;W[3*c+j]+=w; } }
    for(int i=0;i<n;i++){ if(pin[i]){ for(int j=0;j<3;j++){ float q=T0[3*i+j]+(T1[3*i+j]-T0[3*i+j])*t; X[3*i+j]=q; } continue; } float r[3]={rnd()*turb,rnd()*turb,rnd()*turb}; for(int j=0;j<3;j++){ float a=g[j]+(wind[j]-Vv[3*i+j])*drag[i]+r[j]+W[3*i+j]; a=MN(400,MX(-400,a)); Vv[3*i+j]+=a*h; X[3*i+j]+=Vv[3*i+j]*h; } }
    for(int it=0;it<2;it++) for(int k=0;k<nc;k++){ int a=C[2*k],b=C[2*k+1]; float wa=im[a],wb=im[b]; if(wa+wb==0) continue; float d[3]={X[3*a]-X[3*b],X[3*a+1]-X[3*b+1],X[3*a+2]-X[3*b+2]}; float l=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])+1e-9f; float q=(l-rest[k])/(l*(wa+wb+comp[k]/(h*h))); for(int j=0;j<3;j++){ X[3*a+j]-=q*wa*d[j]; X[3*b+j]+=q*wb*d[j]; } }
    for(int k=0;k<ncap;k++){ float A[3],B[3],ab[3]; const float*u=c0+8*k,*v=c1+8*k; float l2=1e-9f; for(int j=0;j<3;j++){A[j]=u[j]+(v[j]-u[j])*t;B[j]=u[3+j]+(v[3+j]-u[3+j])*t;ab[j]=B[j]-A[j];l2+=ab[j]*ab[j];} float r0=u[6],r1=u[7]; for(int i=0;i<n;i++){ if(pin[i]) continue; float*x=X+3*i; float s1=((x[0]-A[0])*ab[0]+(x[1]-A[1])*ab[1]+(x[2]-A[2])*ab[2])/l2; s1=MN(1,MX(0,s1)); float R=r0+(r1-r0)*s1+rad[i]; float d[3]={x[0]-A[0]-ab[0]*s1,x[1]-A[1]-ab[1]*s1,x[2]-A[2]-ab[2]*s1}; float l=d[0]*d[0]+d[1]*d[1]+d[2]*d[2]; if(l<R*R){ l=sqrtf(l)+1e-9f; float q=MN(R-l,.012f)/l; for(int j=0;j<3;j++){ x[j]+=d[j]*q; P[3*i+j]+=d[j]*q*.85f; } } } }
    for(int i=0;i<n;i++){ if(!pin[i]&&X[3*i+2]<floorz+rad[i]*.5f){ X[3*i+2]=floorz+rad[i]*.5f; for(int j=0;j<2;j++) X[3*i+j]=P[3*i+j]+(X[3*i+j]-P[3*i+j])*.3f; } float v2=0; for(int j=0;j<3;j++){ Vv[3*i+j]=(X[3*i+j]-P[3*i+j])/h*.9975f; v2+=Vv[3*i+j]*Vv[3*i+j]; } if(v2>81){ v2=9/sqrtf(v2); for(int j=0;j<3;j++) Vv[3*i+j]*=v2; } } }
  free(P);free(W); }
