/* Exact integer tests for the exchange symmetry of local pair matrices.
   Strip the global i from E*tau2. This preserves its exchange parity.
   Use twice the energies for integer arithmetic on the finite model. */
#include <stdio.h>
#include <math.h>
static int skew(int a,int b){return (a/2==b/2) ? b-a : 0;}
int main(void){
    const int factors[4][2][2]={{{0,1},{-1,0}},{{1,0},{0,-1}},{{1,0},{0,1}},{{0,-1},{-1,0}}};
    for(int k=0;k<4;++k){
        int norm=0;
        for(int i=0;i<8;++i) for(int j=0;j<8;++j){
            int a=skew(i/2,j/2)*factors[k][i%2][j%2];
            int b=skew(j/2,i/2)*factors[k][j%2][i%2];
            if(a!=(k ? -b:b)) return 1;
            norm+=(a-b)*(a-b);
        }
        printf("C2 channel %d antisymmetrized squared norm %d\n",k,norm);
        if(norm!=(k?32:0)) return 2;
    }
    /* s blocked orbitals give s single particles. For the other 4-s
       pseudospins use j=(4-s)/2-r and m=k-(4-s)/2. */
    int low=100,next=100;
    for(int s=0;s<=4;s++) for(int k=0;k<=4-s;k++)
        for(int r=0;r<=k && r<=4-s-k;r++){
            int value=s+2*k-2*(k-r)*(5-s-k-r);
            if(value<low){next=low;low=value;}
            else if(value>low && value<next) next=value;
        }
    double x=sqrt(15.0)/2.0, pole=hypot(0.5,x);
    printf("C5 levels %.1f %.1f, saddle pole %.8f\n",low/2.,next/2.,pole);
    return low!=-8 || next!=-6 || fabs(pole-2)>1e-12;
}
