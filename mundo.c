#include <math.h>
#include <stdint.h>
#define PI 3.14159265358979f
/* mundos: el sombreado del globo de Doubled in Size (atmósfera, luz, borde) con textura propia y países por id */
typedef struct{const uint8_t*b[4],*f[4];int w[4],h[4],nl;const uint8_t*id;const float*on;const float*dim;const float*glow;float atm[3];float katm;float gan;}Mundo;
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline void s3(const uint8_t*p,int w,int h,float u,float v,float*o){float x=u*w-.5f,y=v*h-.5f;int xi=(int)floorf(x),yi=(int)floorf(y);float fx=x-xi,fy=y-yi;int x0=((xi%w)+w)%w,x1=(x0+1)%w,y0=yi<0?0:yi>h-1?h-1:yi,y1=yi+1<0?0:yi+1>h-1?h-1:yi+1;const uint8_t*a=p+3L*((long)y0*w+x0),*b=p+3L*((long)y0*w+x1),*c=p+3L*((long)y1*w+x0),*d=p+3L*((long)y1*w+x1);for(int k=0;k<3;k++)o[k]=(a[k]*(1-fx)+b[k]*fx)*(1-fy)+(c[k]*(1-fx)+d[k]*fx)*fy;}
static inline int idd(const Mundo*m,float u,float v){int x=((int)floorf(u*m->w[0])%m->w[0]+m->w[0])%m->w[0],y=(int)cl(v*m->h[0],0,m->h[0]-1);return m->id[(long)y*m->w[0]+x];}
void globo(const Mundo*m,const double*camd,float foco,float ocx,float ocy,const float*sol,int SS,int W,int H,int X0,int Y0,int X1,int Y1,uint8_t*out,uint8_t*mk){
 float cam[12];for(int i=0;i<12;i++)cam[i]=camd[i];const float*P=cam,*r=cam+3,*u=cam+6,*f=cam+9;double ppd=camd[0]*camd[0]+camd[1]*camd[1]+camd[2]*camd[2];float pp=ppd;
 #pragma omp parallel for schedule(dynamic,6)
 for(int y=Y0;y<Y1;y++)for(int x=X0;x<X1;x++){long i=(long)y*W+x;uint8_t*o=out+3*i;float A[3]={0,0,0};if(mk)mk[i]=0;
  for(int s=0;s<SS;s++){static const float OX[4]={.375f,.875f,.125f,.625f},OY[4]={.125f,.375f,.625f,.875f};float ax=SS==1?.5f:OX[s],ay=SS==1?.5f:OY[s];
   float a=(x+ax-ocx)/foco,b=-(y+ay-ocy)/foco,d[3],n=1/sqrtf(1+a*a+b*b);for(int k=0;k<3;k++)d[k]=(f[k]+a*r[k]+b*u[k])*n;double pd_=camd[0]*(double)d[0]+camd[1]*(double)d[1]+camd[2]*(double)d[2];float pd=pd_,q=(float)(ppd-pd_*pd_);float c[3]={o[0],o[1],o[2]};
   if(pd>=0||q>=1){float bb=sqrtf(q>0?q:0),e=bb-1;if(pd<0&&e>0&&m->katm>0){float k=-pd;float N0[3]={P[0]+k*d[0],P[1]+k*d[1],P[2]+k*d[2]};float sl=(N0[0]*sol[0]+N0[1]*sol[1]+N0[2]*sol[2])/bb;float li=.30f+.70f*ss(-.55f,.75f,sl);
      float g=(expf(-e/.0085f)*.95f+expf(-e/.045f)*.30f)*li;float px=1.6f/foco*(-pd);float cap=(1-ss(.052f-px,.052f+px,e))*(.10f+.16f*ss(.0f,.052f,e))*li+expf(-powf((e-.0505f)/(.0022f+px*.6f),2))*.30f*li;for(int w=0;w<3;w++)c[w]+=(g+cap)*m->atm[w]*m->katm;}}
   else{float t=-pd-sqrtf(1-q);float N[3]={P[0]+d[0]*t,P[1]+d[1]*t,P[2]+d[2]*t};float lon=atan2f(N[1],N[0]),lat=asinf(cl(N[2],-1,1)),U=lon/(2*PI)+.5f,V=.5f-lat/PI;float nv=cl(-(N[0]*d[0]+N[1]*d[1]+N[2]*d[2]),.02f,1),fp=t/foco/powf(nv,.42f)*(SS>1?.55f:1);
    float tx=fp*m->w[0]/(2*PI),lv=cl(log2f(tx>1e-9f?tx:1e-9f),0,m->nl-1.001f);int l=(int)lv;float fl=lv-l,q3[3];int id=m->id?idd(m,U,V):0;float on=id?m->on[id]:0;const uint8_t*const*T=on>.5f?m->f:m->b;s3(T[l],m->w[l],m->h[l],U,V,c);s3(T[l+1],m->w[l+1],m->h[l+1],U,V,q3);for(int k=0;k<3;k++)c[k]+=(q3[k]-c[k])*fl;
    if(on<=.5f&&m->id){int j=idd(m,U-.0011f,V-.0016f);if(j&&m->on[j]>.5f)for(int k=0;k<3;k++)c[k]*=.52f;}
    if(mk&&s==0)mk[i]=on>.5f?id:0;
    if(on>.5f){float di=m->dim[id];if(di>0){float g=(.114f*c[0]+.587f*c[1]+.299f*c[2])*.46f+16;float gc[3]={g*1.10f,g,g*.96f};for(int k=0;k<3;k++)c[k]+=(gc[k]*.88f+c[k]*.10f-c[k])*di;}float gl=m->glow[id];if(gl>0)for(int k=0;k<3;k++)c[k]+=gl*(k==0?46:k==1?62:72);}
    float nl=N[0]*sol[0]+N[1]*sol[1]+N[2]*sol[2],li=(.60f+.50f*ss(-.35f,.95f,nl))*m->gan;for(int k=0;k<3;k++)c[k]*=li;
    float fr=powf(1-nv,3.4f),fs=(.22f+.78f*ss(-.5f,.7f,nl))*(.35f+.65f*m->katm);for(int k=0;k<3;k++)c[k]+=fr*m->atm[k]*.86f*fs;for(int k=0;k<3;k++)if(c[k]>196)c[k]=196+(c[k]-196)*.55f;}
   for(int k=0;k<3;k++)A[k]+=cl(c[k],0,255);}
  for(int k=0;k<3;k++)o[k]=(uint8_t)cl(A[k]/SS+.5f,0,255);}
}
/* pieza suelta sobre una esfera de radio R0 (radios del mundo). im RGBA iw×ih, e px/km, bx0,by1 ; B columnas x,y,t ; Rk km de la esfera donde se proyecta; ae=1 distancias reales; modo 0 color,1 pared oscura,2 sombra */
void pieza(const double*camd,float foco,float ocx,float ocy,float R0,const float*sol,int W,int H,int X0,int Y0,int X1,int Y1,const uint8_t*im,int iw,int ih,float e,float bx,float by,const float*B,float Rk,int ae,float cm,float alfa,int modo,float osc,float dim,const float*luz,int tapa,uint8_t*out){
 float cam[12];for(int i=0;i<12;i++)cam[i]=camd[i];const float*P=cam,*r=cam+3,*u=cam+6,*f=cam+9;double ppd=camd[0]*camd[0]+camd[1]*camd[1]+camd[2]*camd[2];float ct=cosf(cm),R2=R0*R0;
 #pragma omp parallel for schedule(dynamic,6)
 for(int y=Y0;y<Y1;y++)for(int x=X0;x<X1;x++){uint8_t*o=out+3*((long)y*W+x);float M[4]={0,0,0,0};
  for(int s=0;s<4;s++){float S[4]={0,0,0,0};static const float OX[4]={.375f,.875f,.125f,.625f},OY[4]={.125f,.375f,.625f,.875f};float a=(x+OX[s]-ocx)/foco,b=-(y+OY[s]-ocy)/foco,d[3],n=1/sqrtf(1+a*a+b*b);for(int k=0;k<3;k++)d[k]=(f[k]+a*r[k]+b*u[k])*n;double pd_=camd[0]*(double)d[0]+camd[1]*(double)d[1]+camd[2]*(double)d[2];float pd=pd_,q=(float)(ppd-pd_*pd_);if(pd>=0||q>=R2)continue;float rz=sqrtf(R2-q);
   for(int c2=0;c2<2;c2++){if(c2&&q<1&&tapa)break;if(c2&&modo==2)break;float t=-pd+(c2?rz:-rz);float N[3]={(P[0]+d[0]*t)/R0,(P[1]+d[1]*t)/R0,(P[2]+d[2]*t)/R0};float vz=N[0]*B[2]+N[1]*B[5]+N[2]*B[8];if(vz<ct)continue;float vx=N[0]*B[0]+N[1]*B[3]+N[2]*B[6],vy=N[0]*B[1]+N[1]*B[4]+N[2]*B[7];float k;if(ae){float c=acosf(cl(vz,-1,1));k=c<1e-4f?1:c/sinf(c<3.1f?c:3.1f);}else k=sqrtf(2/fmaxf(1+vz,1e-6f));
    float X=(vx*k*Rk-bx)*e-.5f,Y=(by-vy*k*Rk)*e-.5f;int xi=(int)floorf(X),yi=(int)floorf(Y);if(xi<0||yi<0||xi>=iw-1||yi>=ih-1)continue;float fx=X-xi,fy=Y-yi;const uint8_t*p0=im+4L*((long)yi*iw+xi),*p1=p0+4L*iw;float g[4];for(int w=0;w<4;w++)g[w]=(p0[w]*(1-fx)+p0[4+w]*fx)*(1-fy)+(p1[w]*(1-fx)+p1[4+w]*fx)*fy;float al=g[3]/255;if(al<.02f)continue;
    float nv=cl(fabsf(N[0]*d[0]+N[1]*d[1]+N[2]*d[2]),.05f,1),nl=N[0]*sol[0]+N[1]*sol[1]+N[2]*sol[2],li=.62f+.48f*ss(-.35f,.95f,nl);float C[3];if(modo==1){for(int w=0;w<3;w++)C[w]=(luz[w]*.42f+(w==0?30:w==1?16:10))*osc;}else if(modo==2){C[0]=10;C[1]=4;C[2]=4;}else{for(int w=0;w<3;w++)C[w]=g[w];if(c2)for(int w=0;w<3;w++)C[w]*=.38f;else li*=1;if(dim>0){float z=(.114f*C[0]+.587f*C[1]+.299f*C[2])*.46f+16;for(int w=0;w<3;w++)C[w]+=(z-C[w])*dim*.9f;}for(int w=0;w<3;w++){C[w]=C[w]*li+luz[w];if(C[w]>196)C[w]=196+(C[w]-196)*.62f;}}
    al*=1-S[3];for(int w=0;w<3;w++)S[w]+=cl(C[w],0,255)*al;S[3]+=al;if(S[3]>.98f)break;}
   for(int w=0;w<4;w++)M[w]+=S[w];}
  float A=M[3]*.25f*alfa;if(A>0)for(int w=0;w<3;w++)o[w]=(uint8_t)cl(o[w]*(1-A)+M[w]*.25f*alfa+.5f,0,255);
 }
}
