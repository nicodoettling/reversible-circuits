// Second integer implementation of heatcolumn.py. Signed two's complement,
// 320 bits for scaled Chebyshev vectors, 640 bits for the weighted column.
// Unsigned operations only. The Python driver supplies little-endian inputs.
#include <cstdint>
#include <vector>
#include <bit>
#include <cstdio>
#include <cassert>
#include <cstdlib>
#include <ctime>
#include <algorithm>
#include <chrono>
using namespace std;
using u=uint64_t;
using d=__uint128_t;
struct X{u a[5];};
struct Y{u a[10];};
static_assert(sizeof(X)==40&&sizeof(Y)==80);
static_assert(endian::native==endian::little);
static inline void add(X&x,const X&y){
    d c=0;
    for(int i=0;i<5;i++){
        c+=d(x.a[i])+y.a[i];x.a[i]=u(c);c>>=64;
    }
}
static inline X prod(const X&x,u b){
    X y;d c=0;
    for(int i=0;i<5;i++){
        c+=d(x.a[i])*b;y.a[i]=u(c);c>>=64;
    }
    return y;
}
static inline void negadd(X&x,const X&y){
    d c=1;
    for(int i=0;i<5;i++){
        c+=d(x.a[i])+(~y.a[i]);x.a[i]=u(c);c>>=64;
    }
}
static inline X shr(const X&x,int r){
    X y;
    for(int i=0;i<4;i++)y.a[i]=(x.a[i]>>r)|(x.a[i+1]<<(64-r));
    u sign=u(0)-(x.a[4]>>63);
    y.a[4]=(x.a[4]>>r)|(sign<<(64-r));
    return y;
}
static inline void accum(Y&v,const X&x,const X&weight){
    // For negative x, its unsigned representation exceeds x by 2^320.
    for(int j=0;j<5;j++){
        u b=weight.a[j];
        if(!b)continue;
        d c=0;
        for(int i=0;i<5;i++){
            c+=d(x.a[i])*b+v.a[i+j];v.a[i+j]=u(c);c>>=64;
        }
        for(int i=j+5;i<10&&c;i++){
            c+=v.a[i];v.a[i]=u(c);c>>=64;
        }
    }
    if(x.a[4]>>63){
        d c=1;
        for(int i=0;i<5;i++){
            c+=d(v.a[i+5])+(~weight.a[i]);v.a[i+5]=u(c);c>>=64;
        }
    }
}
static inline void get(void*dest,size_t bytes){
    if(fread(dest,1,bytes,stdin)!=bytes){fprintf(stderr,"short input\n");abort();}
}
int main(int argc,char **argv){
    unsigned h[5];get(h,sizeof(h));
    int n=h[0],degree=h[1],y=h[2],P=h[3],gsize=h[4];
    assert(n>0&&n<1000000&&degree<=100000&&y<n&&P<=280);
    vector<X> v(n),old(n),w(n),wt(degree+1);
    vector<Y> heat(n);
    get(wt.data(),40*wt.size());
    vector<unsigned> diag(n),g(gsize);
    get(diag.data(),4*n);
    get(g.data(),4*g.size());
    vector<int> mass(diag.begin(),diag.end());
    for(int i=0;i<gsize;){
        int k=g[i++],c=g[i++];
        assert(k>=2&&k<=24&&c*k==120&&k+i<=gsize);
        for(int j=0;j<k;j++){
            assert(g[i]<unsigned(n));mass[g[i++]]+=120;
        }
    }
    for(int x:mass)assert(x==2048);
    if(argc==1) v[y].a[P/64]=u(1)<<(P%64);
    else {
        assert(argc==3);
        int width=atoi(argv[1]),right=atoi(argv[2]);
        assert(width>0&&y>=0&&y+width<=right&&right+width<=n);
        for(int i=0;i<width;i++){
            v[y+i].a[P/64]=u(1)<<(P%64);
            v[right+i].a[P/64]=u(1)<<(P%64);
            for(int j=P/64;j<5;j++)v[right+i].a[j]=~v[right+i].a[j]+(j==P/64);
        }
    }
#ifdef _OPENMP
    // Each tile owns its segment of heat, w and old. v is read-only
    // until the barrier before swap. Recompute boundary group sums
    // from all members for each tile that owns part of the output.
    constexpr int tile=4096;
    int tiles=(n+tile-1)/tile;
    vector<vector<int>> middle(tiles),boundary(tiles);
    for(int i=0;i<gsize;){
        int k=g[i], touched[24],cnt=0;
        for(int z=0;z<k;z++){
            int t=g[i+2+z]/tile;
            if(find(touched,touched+cnt,t)==touched+cnt)touched[cnt++]=t;
        }
        if(cnt==1)middle[touched[0]].push_back(i);
        else for(int z=0;z<cnt;z++)boundary[touched[z]].push_back(i);
        i+=k+2;
    }
    auto started=chrono::steady_clock::now();
#endif
    for(int j=0;j<=degree;j++){
#ifdef _OPENMP
        if(j&&!(j%2500))fprintf(stderr,"tiled %d/%d %.3f\n",j,degree,chrono::duration<double>(chrono::steady_clock::now()-started).count());
#pragma omp parallel for schedule(static) num_threads(3)
        for(int t=0;t<tiles;t++){
            int lo=t*tile,hi=min(n,lo+tile);
            for(int i=lo;i<hi;i++){
                assert((v[i].a[4]>>25)==0||(v[i].a[4]>>25)==(~u(0)>>25));
                accum(heat[i],v[i],wt[j]);
                if(j!=degree)w[i]=prod(v[i],diag[i]);
            }
            if(j==degree)continue;
            for(int r:middle[t]){
                int k=g[r],c=g[r+1],i=r+2;
                X a=v[g[i]];for(int z=1;z<k;z++)add(a,v[g[i+z]]);
                a=prod(a,c);
                for(int z=0;z<k;z++)add(w[g[i+z]],a);
            }
            for(int r:boundary[t]){
                int k=g[r],c=g[r+1],i=r+2;
                X a=v[g[i]];for(int z=1;z<k;z++)add(a,v[g[i+z]]);
                a=prod(a,c);
                for(int z=0;z<k;z++){
                    int out=g[i+z];if(out>=lo&&out<hi)add(w[out],a);
                }
            }
            for(int i=lo;i<hi;i++){
                X a=shr(w[i],j?10:11);
                if(j)negadd(a,old[i]);
                old[i]=a;
            }
        }
        if(j==degree)break;
#else
        if(j&&!(j%2500))fprintf(stderr,"integer %d/%d %.3f\n",j,degree,double(clock())/CLOCKS_PER_SEC);
        for(int i=0;i<n;i++){
            // All values are strictly inside the 281-bit magnitude range.
            assert((v[i].a[4]>>25)==0||(v[i].a[4]>>25)==(~u(0)>>25));
            accum(heat[i],v[i],wt[j]);
        }
        if(j==degree)break;
        for(int i=0;i<n;i++)w[i]=prod(v[i],diag[i]);
        for(int i=0;i<gsize;){
            int k=g[i++],c=g[i++];
            X a=v[g[i]];for(int z=1;z<k;z++)add(a,v[g[i+z]]);
            a=prod(a,c);
            for(int z=0;z<k;z++)add(w[g[i+z]],a);
            i+=k;
        }
        for(int i=0;i<n;i++){
            X a=shr(w[i],j?10:11);
            if(j)negadd(a,old[i]);
            old[i]=a;
        }
#endif
        swap(old,v);
    }
    assert(fwrite(heat.data(),sizeof(Y),heat.size(),stdout)==heat.size());
}
