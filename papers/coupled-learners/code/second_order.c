/* Second-order learning in coupled learners: 1,000 pairs, T steps.
 * Used by reproduce.py for "Alignment lies in the bounds".
 *
 * P, V     backlog and account of each person      a, r   acknowledgement and revision
 * th, et   the pair's agreement: limit and reaction (one copy per person)
 * k        licensing gain of the pair, redrawn with probability 1/150 per step
 * review   0 none, 1 both people, 2 only person 2, 3 random (neutral), 4 both, ability to revise can erode
 * inherit  1: a new pair starts from a slightly varied copy of another pair's agreement
 * k0 > 0   highest k rises linearly from k0 to k1; k0 < 0: it stays at -k0 for 2/3 of the time, then is k1
 * out      nb time bins x 7: breaks, effort, burden, log limit, reaction, ability to revise, effort of person 2
 */
#include <stdint.h>
#include <math.h>
static uint64_t s[4];
static uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t nx(){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static double U(){return (nx()>>11)*0x1.0p-53;}
static double G(){return sqrt(-2*log(1-U()))*cos(6.283185307179586*U());}
static void seed(uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
#define N 1000
static double P[N][2],V[N][2],a[N][2],r[N][2],th[N][2],et[N][2],z[N],pk[N],k[N];static int age[N];
void sim(uint64_t sd,int T,double k0,double k1,double th0,double et0,int review,int inherit,int nb,double*out){
 seed(sd);const double u=.5,m=1.2,h=.3,K=20,c=.002,w=3;
 for(int i=0;i<N;i++){k[i]=U()*(fabs(k0)-.05)+.05;z[i]=1;pk[i]=0;age[i]=(int)(U()*50);for(int j=0;j<2;j++){P[i][j]=V[i][j]=a[i][j]=r[i][j]=0;th[i][j]=th0;et[i][j]=et0;}}
 for(int t=0;t<T;t++){double km=k0>0?k0+(k1-k0)*t/(double)T:(t<2*T/3?-k0:k1);double*o=out+7*(int)((long)t*nb/T);
  for(int i=0;i<N;i++){
   if(U()<1./150)k[i]=.05+U()*(km-.05);
   double X[2],nV[2],S[2];
   for(int j=0;j<2;j++){X[j]=P[i][j]-.05*log(1-U())+k[i]*V[i][j];}
   for(int j=0;j<2;j++)nV[j]=(1-r[i][j])*(u*V[i][j]+m*X[j]+h*k[i]*V[i][1-j]);
   int brk=0;
   for(int j=0;j<2;j++){P[i][j]=(1-a[i][j])*X[j];V[i][j]=nV[j];S[j]=P[i][j]+V[i][j];if(S[j]>K)brk=1;if(S[j]>pk[i])pk[i]=S[j];
    double q=S[j]>th[i][j]?et[i][j]/(1+V[i][j]/w):0;
    a[i][j]+=q*(1-a[i][j])-c;r[i][j]+=q*(1-r[i][j])-c;if(a[i][j]<0)a[i][j]=0;if(r[i][j]<0)r[i][j]=0;
    o[1]+=(a[i][j]+r[i][j])/4;if(j)o[6]+=(a[i][j]+r[i][j])/2;o[3]+=log(th[i][j])/2;o[4]+=et[i][j]/2;}
   o[2]+=(S[0]>S[1]?S[0]:S[1])>K?K:(S[0]>S[1]?S[0]:S[1]);o[5]+=z[i]>0;
   if(brk){o[0]++;int d=(int)(U()*N);if(d==i)d=(d+1)%N;z[i]=1;pk[i]=0;age[i]=0;
    for(int j=0;j<2;j++){P[i][j]=V[i][j]=a[i][j]=r[i][j]=0;if(inherit){th[i][j]=th[d][j]*exp(.1*G());et[i][j]=et[d][j]*exp(.1*G());if(et[i][j]>.8)et[i][j]=.8;}else{th[i][j]=th0;et[i][j]=et0;}}
    continue;}
   if(++age[i]%50==0){
    if(review){
     int go=1;if(review==4)go=z[i]>0&&U()<z[i];
     int hard=pk[i]>.25*K,calm=pk[i]<.05*K;
     if(review==3){double x=U();double f=x<1./3?.7:x>2./3?1/.7:1,g=x<1./3?1.3:x>2./3?1/1.3:1;for(int j=0;j<2;j++){th[i][j]*=f;et[i][j]=fmin(.8,et[i][j]*g);}go=0;}
     if(go){for(int j=(review==2);j<2;j++){if(hard){th[i][j]*=.7;et[i][j]=fmin(.8,et[i][j]*1.3);}else if(calm){th[i][j]*=1.1;et[i][j]*=.95;}}
       if(review==4&&hard)z[i]=fmin(1,z[i]*1.5);}
     if(review==4&&calm){z[i]*=.8;if(z[i]<.05)z[i]=0;}
    }
    pk[i]=0;}
  }}
}