// Low eigenfunctions on the actual finite graph plus moving position.
// Author numerical check only. Constants are projected out, followed by
// previously converged vectors. A projected positive correction uses CG
// with an inverse one-dimensional path on group means.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <ctime>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Real=long double;
using Vec=vector<Real>;
struct Terms{
    vector<int> data;
    void read(){
        int k;cin>>k;
        while(k--){int n;cin>>n;data.push_back(n);
            for(int j=0;j<n;j++){int t;cin>>t;data.push_back(t);}}
    }
    void add(const Real*x,Real*y)const{
        for(auto p=data.data(),last=data.data()+data.size();p<last;){
            int d=*p++;Real a=0;
            for(int j=0;j<d;j++)a+=x[p[j]];
            a/=d;
            for(int j=0;j<d;j++)y[p[j]]+=x[p[j]]-a;
            p+=d;
        }
    }
} G,C;
int n,L,h,id,sz,ops;
Real dot(const Vec&x,const Vec&y){
    Real a=0,b=0;
    for(int i=0;i<sz;i++){
        b+=x[i]*y[i];
        if((i&127)==127){a+=b;b=0;}
    }
    return a+b;
}
Real norm(const Vec&x){return sqrtl(dot(x,x));}
Real sum(const Vec&x,int l,int r){
    Real a=0;for(int i=l;i<r;i++)a+=x[i];return a;
}
void scale(Vec&x,Real a){for(Real&v:x)v*=a;}
void add(Vec&y,Real a,const Vec&x){
    for(int i=0;i<sz;i++)y[i]+=a*x[i];
}
void center(Vec&x){
    Real a=0;for(int i=0;i<sz;i+=L)a+=sum(x,i,min(sz,i+L));
    a/=sz;for(auto&v:x)v-=a;
}
void project(Vec&x,const vector<Vec>&fixed,const Vec*current=nullptr){
    center(x);
    for(const Vec&v:fixed)add(x,-dot(x,v),v);
    if(current)add(x,-dot(x,*current),*current);
}
void heat_action(const Vec&x,Vec&y){
    ++ops;
    fill(y.begin(),y.end(),0);
    C.add(x.data(),y.data());
    for(int j=h+3*L;j<sz;j+=L)G.add(x.data()+j,y.data()+j);
    // Intersections starting exactly at or beyond the first interval slot.
    for(int j=h;j<sz-L;j+=L){
        int count=min(4,(sz-j)/L);
        for(int i=j;i<j+L;i++){
            Real u=x[i]+x[i+L];
            if(count>2)u+=x[i+2*L];
            if(count>3)u+=x[i+3*L];
            u/=count;
            y[i]+=x[i]-u;
            y[i+L]+=x[i+L]-u;
            if(count>2)y[i+2*L]+=x[i+2*L]-u;
            if(count>3)y[i+3*L]+=x[i+3*L]-u;
        }
    }
}
void precondition(const Vec&x,Vec&y){
    // One group for the first three slices and the cap. Each other
    // slice is a group. Precondition differences of means by weight 5L.
    Real prefix=0,level=0;
    for(int i=0;i<sz;){
        int j=i?i+L:h+3*L;
        Real f=sum(x,i,j);
        Real mean=f/(j-i);
        for(int t=i;t<j;t++)y[t]=level+(x[t]-mean)/5;
        prefix+=f;
        level-=prefix/(5*L);
        i=j;
    }
}
int main(int argc,char**argv){
    assert(argc==4);
    n=atoi(argv[1]);int cut=atoi(argv[2]),modes=atoi(argv[3]);
    cin>>id>>h>>L;assert(L>0&&n>cut&&cut>=3);
    G.read();C.read();assert(cin);
    sz=h+L*n;
    vector<Vec> locked;
    cout<<setprecision(18);
    for(int k=1;k<=modes;k++){
        int outer=0;ops=0;
        Real residual=0,lambda=0;
        Vec x(sz),y(sz),r(sz),z(sz),p(sz),q(sz),u(sz);
        Real a=Real(h)/L;
        for(int i=0;i<sz;i++){
            Real t=i<h?a/2:a+(i-h)/L+.5L;
            x[i]=cosl(k*acosl(-1.0L)*t/(n+a));
        }
        for(;outer<9;outer++){
            project(x,locked);scale(x,1/norm(x));
            heat_action(x,y);
            lambda=dot(x,y);
            r=y;scale(r,-1);add(r,lambda,x);
            residual=norm(r);
            if(residual<2e-16L)break;
            project(r,locked,&x);
            precondition(r,p);project(p,locked,&x);
            Real rz=dot(r,p),initial=rz;
            fill(u.begin(),u.end(),0);
            for(int i=0;i<220;i++){
                heat_action(p,q);add(q,-lambda,p);project(q,locked,&x);
                Real den=dot(q,p);assert(den>0);
                Real step=rz/den;
                add(u,step,p);add(r,-step,q);
                precondition(r,z);project(z,locked,&x);
                Real next=dot(r,z);
                assert(next>=-1e-32L);
                if(next<max(initial*1e-24L,1e-36L))break;
                scale(p,next/rz);add(p,1,z);rz=next;
            }
            add(x,1,u);
        }
        if(!(residual<1e-12L)){cerr<<"residual "<<residual<<"\n";return 2;}
        locked.push_back(x);
        auto mean=[&](int j){return sum(x,h+L*(j-1),h+L*j)/L;};
        Real m=mean(cut+1);
        Real ratio=0,dev=0;
        for(int j=cut+1;j<=n;j++){
            Real mj=mean(j);
            ratio-=mj/m;
            for(int i=h+L*(j-1);i<h+L*j;i++)dev=max(dev,fabsl((x[i]-mj)/m));
        }
        Real check=sum(x,0,h+L*cut)/(L*m);
        Real flux=0;
        for(int d=1;d<=3;d++)for(int j=cut+1-d;j<=cut;j++)
            flux+=Real(4-d)/4*(mean(j)-mean(j+d));
        flux=fabsl(flux-lambda*check*m);
        cout<<"{\"case\":"<<id<<",\"N\":"<<n<<",\"J\":"<<cut<<",\"k\":"<<k
            <<",\"L\":"<<L<<",\"cap\":"<<h<<",\"states\":"<<sz<<",\"lambda\":"<<lambda
            <<",\"N2lambda\":"<<n*n*lambda<<",\"h_direct\":"<<a<<",\"F_minus_J\":"<<(ratio-cut)
            <<",\"sum_disagreement\":"<<fabs(check-ratio)<<",\"flux_error\":"<<flux
            <<",\"max_relative_fluctuation\":"<<dev<<",\"residual\":"<<residual
            <<",\"outer\":"<<outer<<",\"matvec\":"<<ops<<"}"<<endl;
        cerr<<"completed "<<id<<" "<<n<<" "<<k<<" "<<ops<<" "<<(double)clock()/CLOCKS_PER_SEC<<"\n";
    }
}
