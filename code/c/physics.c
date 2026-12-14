/* Independent C11 numerical audit. No external matrix package or time stepper.
   The full Fock matrix is diagonalized by orthogonal plane rotations. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define DIM 256
#define CHECK(q) do { if(!(q)) {fprintf(stderr,"failure line %d: %s\n",__LINE__,#q); exit(1);} } while(0)
static int near(double a,double b){return fabs(a-b)<1.e-10;}
static double h[DIM][DIM];
static int order_double(const void *a,const void *b){
    double x=*(const double *)a,y=*(const double *)b;
    return (x>y)-(x<y);
}
/* Pair operators on adjacent modes have positive matrix elements in this
   convention. Build both directions of the external source explicitly. */
static void spectrum(double source){
    memset(h,0,sizeof h);
    for(int a=0;a<DIM;++a){
        for(int j=0;j<4;++j){
            int mj=3<<(2*j),d=(a&mj)>>(2*j);
            h[a][a]+=0.5*((d&1)+(d>>1));
            if(d==0 || d==3) h[a][a^mj]-=source;
            if(d==3){
                int rest=a^mj;
                for(int k=0;k<4;++k){
                    int mk=3<<(2*k);
                    if(!(rest&mk)) h[a][rest|mk]-=1;
                }
            }
        }
    }
    for(int i=0;i<DIM;++i) for(int j=0;j<i;++j) CHECK(h[i][j]==h[j][i]);
    double off=1;
    for(int sweep=0;sweep<60 && off>1e-13;++sweep){
        off=0;
        for(int i=0;i<DIM;++i) for(int j=i+1;j<DIM;++j){
            double a=h[i][i],b=h[j][j],v=h[i][j];
            if(fabs(v)<1e-15) continue;
            off=fmax(off,fabs(v));
            double tau=(b-a)/(2*v),t=copysign(1.0,tau)/(fabs(tau)+hypot(1,tau));
            double c=1/sqrt(1+t*t),s=t*c;
            for(int k=0;k<DIM;++k) if(k!=i && k!=j){
                double u=h[k][i],w=h[k][j];
                h[k][i]=h[i][k]=c*u-s*w;
                h[k][j]=h[j][k]=s*u+c*w;
            }
            h[i][i]=a-t*v; h[j][j]=b+t*v; h[i][j]=h[j][i]=0;
        }
    }
    CHECK(off<1e-12);
    double vals[DIM];
    for(int j=0;j<DIM;++j) vals[j]=h[j][j];
    qsort(vals,DIM,sizeof *vals,order_double);
    /* Optional machine-readable output includes all degeneracies, in order. */
    if(getenv("QG_EXPORT")){
        for(int i=0;i<DIM;++i) printf("LEVEL %.1f %d %.17g\n",source,i,vals[i]);
    }
    if(source==0){
        double levels[]={-4,-3,-1.5,0,.5,1,1.5,2};
        int multiplicity[]={1,2,16,29,16,54,96,42},pos=0;
        for(int j=0;j<8;++j) for(int k=0;k<multiplicity[j];++k) CHECK(near(vals[pos++],levels[j]));
        CHECK(pos==DIM);
    } else {
        CHECK(near(vals[0],-(5+sqrt(33.0))/2));
        CHECK(near(vals[1],-(3+sqrt(13.0))/2));
        CHECK(near(vals[2],-1-sqrt(3.0)));
    }
    printf("C6 source=%.1f ground=%.12f first=%.12f gap=%.12f\n",source,vals[0],vals[1],vals[1]-vals[0]);
}
/* V(x)=(x-source)^2/G+xi-sqrt(xi^2+x^2), x the total gap field.
   Bracket the positive solution above the zero-source saddle. */
static void saddle(double s){
    double a=1.5,b=4,x,xi=.5,G=4;
    for(int i=0;i<64;++i){
        x=(a+b)/2;
        if(x-s-G*x/(2*hypot(xi,x))>0)b=x;else a=x;
    }
    x=(a+b)/2;
    double E=hypot(x,xi),n=1-xi/E,k=x/(2*E);
    double hs=(x-s)*(x-s)/G+xi-E,cjt=xi-E+2*(x-s)*k-G*k*k;
    double ks=xi*n-G*k*k-2*s*k;
    CHECK(near(hs,cjt)&&near(hs,ks)&&near(4*k*k,n*(2-n)));
    CHECK(near(x,s+G*k)&&near(xi-(G*k+s)*(1-n)/(2*k),0));
    printf("C7 source=%.1f field=%.12f pole=%.12f potential=%.12f n=%.12f\n",s,x,E,hs,n);
}
/* Reconstruct the pure contorsion contribution to scalar curvature
   at an inertial point. Every metric-skew variation is tested independently. */
static const int sg[4]={1,-1,-1,-1};
static int epsilon(int a,int b,int c,int d){
    int x[4]={a,b,c,d},v=1;
    for(int i=1;i<4;++i)for(int j=0;j<i;++j){
        if(x[i]==x[j])return 0;
        if(x[i]<x[j])v=-v;
    }
    return v;
}
static double density(double k[4][4][4],int j){
    double R=0,u=0;
    for(int a=0;a<4;++a)for(int b=0;b<4;++b)for(int d=0;d<4;++d){
        R+=sg[a]*sg[b]*sg[d]*(k[a][a][d]*k[b][d][b]-k[b][a][d]*k[a][d][b]);
        u+=epsilon(j,a,b,d)*k[a][b][d];
    }
    return -R/2+sg[j]*u/4;
}
static void torsion(void){
    double k[4][4][4];
    for(int j=0;j<4;++j){
        for(int a=0;a<4;++a)for(int b=0;b<4;++b)for(int c=0;c<4;++c)
            k[a][b][c]=epsilon(j,a,b,c)/4.;
        CHECK(near(density(k,j),3*sg[j]/16.));
        for(int a=0;a<4;++a)for(int b=0;b<4;++b)for(int c=b+1;c<4;++c){
            k[a][b][c]+=1;k[a][c][b]-=1;
            double plus=density(k,j);
            k[a][b][c]-=2;k[a][c][b]+=2;
            CHECK(near(plus,density(k,j)));
            k[a][b][c]+=1;k[a][c][b]-=1;
        }
    }
    puts("C8 all 96 independent directional derivatives zero; coefficient 3/16");
}
int main(void){
    spectrum(0);spectrum(.5);saddle(0);saddle(.5);torsion();
    return 0;
}
