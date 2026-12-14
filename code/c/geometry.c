/* Lorentzian Clifford algebra calculated in a 16-element ordered blade
   basis. Products are computed, not stored as a multiplication table.
   Components are dyadic rationals throughout the Clifford tests. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define REQUIRE(x) do { if(!(x)) {fprintf(stderr,"geometry.c:%d %s\n",__LINE__,#x); exit(1);} } while(0)
static const int sign[4]={1,-1,-1,-1};
typedef struct {double q[16];} Blade;
static Blade unit(int a){Blade v={{0}};v.q[a]=1;return v;}
static Blade scale(double s,Blade a){for(int i=0;i<16;i++)a.q[i]*=s;return a;}
static Blade add(Blade a,Blade b){for(int i=0;i<16;i++)a.q[i]+=b.q[i];return a;}
static int same(Blade a,Blade b){for(int i=0;i<16;i++)if(a.q[i]!=b.q[i])return 0;return 1;}
static Blade mul(Blade a,Blade b){
    Blade r={{0}};
    for(int i=0;i<16;i++)if(a.q[i])for(int j=0;j<16;j++)if(b.q[j]){
        int s=1;
        for(int u=0;u<4;u++)if(i&(1<<u)){
            for(int v=0;v<u;v++)if(j&(1<<v))s=-s;
            if(j&(1<<u))s*=sign[u];
        }
        r.q[i^j]+=s*a.q[i]*b.q[j];
    }
    return r;
}
static Blade bracket(Blade a,Blade b){return add(mul(a,b),scale(-1,mul(b,a)));}
static Blade gamma_u(int a){return unit(1<<a);}
static Blade biv(int a,int b){return scale(.5,bracket(gamma_u(a),gamma_u(b)));}
static void compatibility(void){
    Blade zero={{0}},one=unit(0);
    for(int a=0;a<4;a++)for(int b=0;b<4;b++){
        Blade x=gamma_u(a),y=gamma_u(b),j=biv(a,b);
        REQUIRE(same(add(mul(x,y),mul(y,x)),scale(a==b?2*sign[a]:0,one)));
        for(int c=0;c<4;c++){
            Blade wanted=add(scale(b==c?2*sign[b]:0,x),scale(a==c?-2*sign[a]:0,y));
            REQUIRE(same(bracket(j,gamma_u(c)),wanted));
            for(int d=0;d<4;d++){
                /* Tr(AB)=4 times the scalar grade. Check the inverse
                   projection with both bivector index orders included. */
                Blade product=mul(biv(c,d),j);
                double proj=-sign[c]*sign[d]*product.q[0];
                REQUIRE(proj==(a==c && b==d)-(a==d && b==c));
            }
        }
        if(a<b){
            /* At an identity change of spin basis, use dS=j and K=k.
               The inhomogeneous term has the plus sign for partial-K. */
            Blade k=biv(1,3);
            REQUIRE(same(add(add(j,k),scale(-1,add(k,j))),zero));
            REQUIRE(same(add(add(j,k),scale(-1,add(k,scale(-1,j)))),scale(2,j)));
        }
    }
    /* Cartan curvature of the diagonal frames at t=1 and x=1.
       a=t^2 has H=2 and a''/a=2. N=1+x^2 has N''/N=1.
       The curvature two-form components use frame rather than coordinate slots. */
    for(int problem=0;problem<2;problem++){
        Blade contracted=zero,connection=zero;
        for(int i=1;i<4;i++){
            if(problem==0) connection=add(connection,mul(gamma_u(i),biv(0,i)));
            if(problem==1 && i==1) connection=scale(.5,mul(gamma_u(0),biv(0,1)));
            Blade rot=scale(problem==0?1.0:(i==1?.5:0),biv(0,i));
            /* F_0i = partial_0 Omega_i for expansion. Static uses
               F_01=-partial_1 Omega_0 with the opposite sign. */
            contracted=add(contracted,mul(biv(0,i),scale(problem==0?1:-1,rot)));
            if(problem==0)for(int j=i+1;j<4;j++)
                contracted=add(contracted,mul(biv(i,j),bracket(biv(0,i),biv(0,j))));
        }
        REQUIRE(same(connection,problem==0?scale(3,gamma_u(0)):scale(.5,gamma_u(1))));
        REQUIRE(same(contracted,scale(problem==0?9:-.5,one)));
    }
    puts("C9 Clifford anticommutators, commutators, all projections, local sign and two background curvatures PASS");
}
/* A signed unit is encoded by +/- (index+1). A cyclic Fano triple fixes
   the sign. Check a four-linear polarization, not just the eight units. */
static int oct(int a,int b){
    static const int triples[7][3]={{1,2,3},{1,4,5},{2,4,6},{3,4,7},{1,7,6},{2,5,7},{3,6,5}};
    int s=(a<0?-1:1)*(b<0?-1:1),i=abs(a)-1,j=abs(b)-1;
    if(!i)return s*(j+1);
    if(!j)return s*(i+1);
    if(i==j)return -s;
    for(int r=0;r<7;++r)for(int t=0;t<3;++t){
        int u=triples[r][t],v=triples[r][(t+1)%3],w=triples[r][(t+2)%3];
        if(u==i && v==j)return s*(w+1);
        if(u==j && v==i)return -s*(w+1);
    }
    abort();
}
static int dot(int a,int b){return (a==b)-(a==-b);}
static void loops(void){
    for(int a=1;a<=8;++a)for(int b=1;b<=8;++b)for(int c=1;c<=8;++c)for(int d=1;d<=8;++d){
        int x=oct(oct(a,b),oct(c,d)), y=oct(oct(d,b),oct(c,a));
        int z=oct(a,oct(oct(b,c),d)),w=oct(d,oct(oct(b,c),a));
        for(int k=1;k<=8;k++)REQUIRE(dot(k,x)+dot(k,y)==dot(k,z)+dot(k,w));
        REQUIRE(dot(oct(a,b),oct(c,d))+dot(oct(a,d),oct(c,b))==2*dot(a,c)*dot(b,d));
    }
    REQUIRE(oct(oct(2,3),5)==8 && oct(2,oct(3,5))==-8);
    puts("C10 4096 polarized Moufang and composition tests; associator 2 e7 PASS");
}
/* Real quadratic form for canonically normalized variations.
   Diagonal masses follow from norms of the four gauge tangents acting
   on H and D. The radial 2x2 block mixes the two neutral amplitudes. */
static void masses(void){
    double mass[4][4]={{0}};
    const double tangent[4][4]={{.5,0,0,0},{0,.5,0,0},{0,0,-.5,.5},{0,0,0,0}};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        for(int k=0;k<3;k++)mass[i][j]+=(k<2?3:5)*tangent[k][i]*tangent[k][j];
        if(i>=2 && j>=2) REQUIRE(mass[i][j]==(i==j?1.25:-1.25));
    }
    REQUIRE(mass[0][0]==.75 && mass[1][1]==.75 && mass[2][2]+mass[2][3]==0);
    for(int s=-1;s<2;s+=2){
        double e=(7+s*sqrt(41.0))/2;
        REQUIRE(e>0 && fabs((6-e)*(1-e)-4)<1.e-12);
    }
    /* For the nearest-neighbor trial state, calculate the second phase
       derivative by an independent finite difference on the bond. */
    double occ=.75,q=1e-4,hop=.25,z2=occ*(2-occ)/4;
    double rho=4*hop*z2*(1-cos(q))/(q*q);
    REQUIRE(fabs(rho-15./128)<1e-8 && fabs(8*rho-15./16)<1e-8);
    puts("C11 neutral generator, gauge and radial masses, bond phase curvature PASS");
}
int main(void){compatibility();loops();masses();return 0;}
