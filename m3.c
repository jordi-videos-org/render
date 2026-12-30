#include "mundo.c"
#include <stdlib.h>
typedef struct{const uint8_t*b[4],*f[4],*id;int w[4];double half;}Pat;
typedef struct{float B[9];float g,x0,y1;int nx,ny;const uint8_t*spr;const float*ta;float t,ct;int id;}Pix;
static inline void s3c(const uint8_t*p,int w,float x,float y,float*o){x-=.5f;y-=.5f;int xi=(int)floorf(x),yi=(int)floorf(y);float fx=x-xi,fy=y-yi;int x0=xi<0?0:xi>w-1?w-1:xi,x1=xi+1<0?0:xi+1>w-1?w-1:xi+1,y0=yi<0?0:yi>w-1?w-1:yi,y1=yi+1<0?0:yi+1>w-1?w-1:yi+1;const uint8_t*a=p+3L*((long)y0*w+x0),*b=p+3L*((long)y0*w+x1),*c=p+3L*((long)y1*w+x0),*d=p+3L*((long)y1*w+x1);for(int k=0;k<3;k++)o[k]=(a[k]*(1-fx)+b[k]*fx)*(1-fy)+(c[k]*(1-fx)+d[k]*fx)*fy;}
/* globo de Doubled + parches finos alrededor de (1,0,0) + países a medio formar en píxeles */
void globo3(const Mundo*m,const Pat*pt,int npt,double Rkm,const Pix*px_,int npx,const double*cam,double foco,double ocx,double ocy,const float*sol,int SS,int W,int H,int X0,int Y0,int X1,int Y1,uint8_t*out,uint8_t*mk){
 const double*P=cam,*r=cam+3,*u=cam+6,*f=cam+9;double ppd=P[0]*P[0]+P[1]*P[1]+P[2]*P[2];double cc=ppd-1;
 #pragma omp parallel for schedule(dynamic,6)
 for(int y=Y0;y<Y1;y++)for(int x=X0;x<X1;x++){long i=(long)y*W+x;uint8_t*o=out+3*i;float A[3]={0,0,0};if(mk)mk[i]=0;
  for(int s=0;s<SS;s++){static const float OX[4]={.375f,.875f,.125f,.625f},OY[4]={.125f,.375f,.625f,.875f};double ax=SS==1?.5:OX[s],ay=SS==1?.5:OY[s];
   double a=(x+ax-ocx)/foco,b=-(y+ay-ocy)/foco,d[3],n=1/sqrt(1+a*a+b*b);for(int k=0;k<3;k++)d[k]=(f[k]+a*r[k]+b*u[k])*n;double pd=P[0]*d[0]+P[1]*d[1]+P[2]*d[2],disc=pd*pd-cc;float c[3]={o[0],o[1],o[2]};
   if(pd>=0||disc<=0){double q=ppd-pd*pd;float bb=sqrt(q>0?q:0),e=bb-1;if(pd<0&&e>0&&m->katm>0){double k=-pd;float N0[3]={(float)(P[0]+k*d[0]),(float)(P[1]+k*d[1]),(float)(P[2]+k*d[2])};float sl=(N0[0]*sol[0]+N0[1]*sol[1]+N0[2]*sol[2])/bb;float li=.30f+.70f*ss(-.55f,.75f,sl);
      float g=(expf(-e/.0085f)*.95f+expf(-e/.045f)*.30f)*li;float p1=1.6/foco*(-pd);float cap=(1-ss(.052f-p1,.052f+p1,e))*(.10f+.16f*ss(.0f,.052f,e))*li+expf(-powf((e-.0505f)/(.0022f+p1*.6f),2))*.30f*li;for(int w=0;w<3;w++)c[w]+=(g+cap)*m->atm[w]*m->katm;}}
   else{double t=cc/(-pd+sqrt(disc));double N[3]={P[0]+d[0]*t,P[1]+d[1]*t,P[2]+d[2]*t};float nv=cl(-(N[0]*d[0]+N[1]*d[1]+N[2]*d[2]),.02f,1),fp=t/foco/powf(nv,.42f)*(SS>1?.55f:1);float q3[3];int id=0,hp=0;float on=0;
    if(npt){double s_=sqrt(N[1]*N[1]+N[2]*N[2]),an=atan2(s_,N[0]),kk=s_>1e-12?an/s_*Rkm:Rkm,X=N[1]*kk,Y=N[2]*kk;
     for(int j=0;j<npt&&!hp;j++){double hf=pt[j].half;if(N[0]<0||fabs(X)>hf*.985||fabs(Y)>hf*.985)continue;float lv=log2f(fmaxf(fp*Rkm/(hf/(pt[j].w[0]*.5)),1e-6f));if(lv>2.6f&&j<npt-1)continue;if(lv>2.95f)continue;lv=cl(lv,0,2.999f);int l=(int)lv;float fl=lv-l;float U=(X/hf+1)*.5,V=(1-Y/hf)*.5;int w0=pt[j].w[0];id=pt[j].id[(long)((int)cl(V*w0,0,w0-1))*w0+(int)cl(U*w0,0,w0-1)];on=id?m->on[id]:0;const uint8_t*const*T=on>.5f?pt[j].f:pt[j].b;s3c(T[l],pt[j].w[l],U*pt[j].w[l],V*pt[j].w[l],c);s3c(T[l+1],pt[j].w[l+1],U*pt[j].w[l+1],V*pt[j].w[l+1],q3);for(int k=0;k<3;k++)c[k]+=(q3[k]-c[k])*fl;hp=1;}}
    if(!hp){float lon=atan2(N[1],N[0]),lat=asin(N[2]<-1?-1:N[2]>1?1:N[2]),U=lon/(2*PI)+.5f,V=.5f-lat/PI;float tx=fp*m->w[0]/(2*PI),lv=cl(log2f(tx>1e-9f?tx:1e-9f),0,m->nl-1.001f);int l=(int)lv;float fl=lv-l;id=m->id?idd(m,U,V):0;on=id?m->on[id]:0;const uint8_t*const*T=on>.5f?m->f:m->b;s3(T[l],m->w[l],m->h[l],U,V,c);s3(T[l+1],m->w[l+1],m->h[l+1],U,V,q3);for(int k=0;k<3;k++)c[k]+=(q3[k]-c[k])*fl;
     if(on<=.5f&&m->id){int j=idd(m,U-.0011f,V-.0016f);if(j&&m->on[j]>.5f)for(int k=0;k<3;k++)c[k]*=.52f;}}
    float add=0;
    if(on<=.5f)for(int j=0;j<npx;j++){const Pix*q=px_+j;float vz=N[0]*q->B[2]+N[1]*q->B[5]+N[2]*q->B[8];if(vz<q->ct)continue;double vx=N[0]*q->B[0]+N[1]*q->B[3]+N[2]*q->B[6],vy=N[0]*q->B[1]+N[1]*q->B[4]+N[2]*q->B[7],s_=sqrt(vx*vx+vy*vy),k=s_>1e-12?atan2(s_,vz)/s_*Rkm:Rkm;float X=(vx*k-q->x0)/q->g,Y=(q->y1-vy*k)/q->g;int xi=(int)floorf(X),yi=(int)floorf(Y);if(xi<0||yi<0||xi>=q->nx||yi>=q->ny)continue;long w=(long)yi*q->nx+xi;if(!q->spr[4*w+3]||q->ta[w]>q->t)continue;float fx=X-xi,fy=Y-yi,ed=fminf(fminf(fx,1-fx),fminf(fy,1-fy));float br=ed<.07f?.50f:(fy<.20f||fx<.20f)?1.16f:(fy>.80f||fx>.80f)?.80f:1.f;for(int z=0;z<3;z++)c[z]=q->spr[4*w+z]*br;add=150*expf(-(q->t-q->ta[w])*13);on=.4f;break;}
    if(mk&&s==0)mk[i]=on>.5f?id:0;
    if(on>.5f){float di=m->dim[id];if(di>0){float g=(.114f*c[0]+.587f*c[1]+.299f*c[2])*.46f+16;float gc[3]={g*1.10f,g,g*.96f};for(int k=0;k<3;k++)c[k]+=(gc[k]*.88f+c[k]*.10f-c[k])*di;}float gl=m->glow[id];if(gl>0)for(int k=0;k<3;k++)c[k]+=gl*(k==0?120:k==1?140:150);}
    float nl=N[0]*sol[0]+N[1]*sol[1]+N[2]*sol[2],li=(.60f+.50f*ss(-.35f,.95f,nl))*m->gan;for(int k=0;k<3;k++)c[k]=c[k]*li+add;
    float fr=powf(1-nv,3.4f),fs=(.22f+.78f*ss(-.5f,.7f,nl))*(.35f+.65f*m->katm);if(P[0]*P[0]+P[1]*P[1]+P[2]*P[2]>1.2)for(int k=0;k<3;k++)c[k]+=fr*m->atm[k]*.86f*fs;for(int k=0;k<3;k++)if(c[k]>196)c[k]=196+(c[k]-196)*.55f;}
   for(int k=0;k<3;k++)A[k]+=cl(c[k],0,255);}
  for(int k=0;k<3;k++)o[k]=(uint8_t)cl(A[k]/SS+.5f,0,255);}
}
/* cubitos 3D: q = x,y,lado,rx,ry,rz,alfa,brillo ; col bgr */
void cubos(int n,const float*Q,const uint8_t*col,int W,int H,uint8_t*out){
 int nb=(H+31)/32;
 #pragma omp parallel for schedule(dynamic,1)
 for(int b=0;b<nb;b++){int ya=b*32,yb=ya+32<H?ya+32:H;
 for(int i=0;i<n;i++){const float*q=Q+8*i;float s=q[2],R=s*.90f+1;if(q[6]<=.01f||s<.4f)continue;int x0=(int)floorf(q[0]-R),x1=(int)ceilf(q[0]+R)+1,y0=(int)floorf(q[1]-R),y1=(int)ceilf(q[1]+R)+1;if(x0<0)x0=0;if(y0<ya)y0=ya;if(x1>W)x1=W;if(y1>yb)y1=yb;if(x0>=x1||y0>=y1)continue;
  float ca=cosf(q[3]),sa=sinf(q[3]),cb=cosf(q[4]),sb=sinf(q[4]),cc=cosf(q[5]),sc=sinf(q[5]);float M[3][3]={{cb*cc,-cb*sc,sb},{ca*sc+sa*sb*cc,ca*cc-sa*sb*sc,-sa*cb},{sa*sc-ca*sb*cc,sa*cc+ca*sb*sc,ca*cb}};
  float C[3][2],U[3][4],br[3];int nf=0;for(int a=0;a<3;a++){float nx=M[0][a],ny=M[1][a],nz=M[2][a],sg=nz>=0?1:-1;if(fabsf(nz)<.02f)continue;int u=(a+1)%3,v=(a+2)%3;float ux=M[0][u]*s,uy=M[1][u]*s,vx=M[0][v]*s,vy=M[1][v]*s,D=ux*vy-uy*vx;if(fabsf(D)<1e-4f)continue;C[nf][0]=q[0]+sg*nx*s*.5f;C[nf][1]=q[1]+sg*ny*s*.5f;U[nf][0]=vy/D;U[nf][1]=-vx/D;U[nf][2]=-uy/D;U[nf][3]=ux/D;br[nf]=.50f+.62f*fmaxf(0,sg*(-nx*.42f-ny*.60f+nz*.68f));nf++;}
  for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){float ac=0,bb=0;for(int k=0;k<4;k++){static const float OX[4]={.375f,.875f,.125f,.625f},OY[4]={.125f,.375f,.625f,.875f};float X=x+OX[k],Y=y+OY[k];for(int f=0;f<nf;f++){float dx=X-C[f][0],dy=Y-C[f][1],a=U[f][0]*dx+U[f][1]*dy,b2=U[f][2]*dx+U[f][3]*dy;if(fabsf(a)<=.5f&&fabsf(b2)<=.5f){float e=fmaxf(fabsf(a),fabsf(b2));ac+=.25f;bb+=.25f*br[f]*(e>.42f&&s>5?.62f:1);break;}}}
   if(ac>0){uint8_t*o=out+3*((long)y*W+x);float al=ac*q[6];bb/=ac;for(int k=0;k<3;k++)o[k]=(uint8_t)cl(o[k]*(1-al)+(col[3*i+k]*bb+q[7])*al,0,255);}}
 }}
}
