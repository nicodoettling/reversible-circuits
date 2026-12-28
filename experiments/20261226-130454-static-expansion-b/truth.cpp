// Independent verification. Read a word in displayed order, controls first.
// Store parallel truth vectors for batches of 64 assignments. No polynomials.
#include <cstdint>
#include <bit>
#include <algorithm>
#include <cstdio>
#include <stdexcept>

using Bits=uint64_t;
constexpr int width=15, maxlen=5;
int wire[width];
uint64_t count[maxlen+1][width+1][width+1][3];
Bits basis[width][512], delta[width][512];

uint64_t tested[maxlen+1][width+1],residual[maxlen+1][width+1];
bool delete_two(int len,int n,int total) {
    for(int u=0;u<3*len;u+=3) for(int v=u+3;v<3*len;v+=3) {
        if(wire[u+2]!=wire[v+2] ||
            ((1u<<wire[u]) | (1u<<wire[u+1])) !=
            ((1u<<wire[v]) | (1u<<wire[v+1]))) continue;
        bool same=true;
        for(int batch=0;batch<total && same;++batch) {
            Bits y[width];
            for(int t=0;t<n;++t) y[t]=basis[t][batch];
            for(int j=3*len-3;j>=0;j-=3) if(j!=u && j!=v)
                y[wire[j+2]] ^= y[wire[j]] & y[wire[j+1]];
            for(int t=2;t<3*len;t+=3)
                if((y[wire[t]]^basis[wire[t]][batch])!=delta[wire[t]][batch]) {
                    same=false; break;
                }
        }
        if(same) return true;
    }
    return false;
}
void evaluate(int len,int n) {
    unsigned possible=0;
    for(int i=2;i<len*3;i+=3) possible|=1u<<wire[i];
    int total=1<<std::max(0,n-6);
    unsigned changed=0, support=0;
    for(int b=0;b<total;++b) {
        Bits y[width];
        for(int i=0;i<n;++i) y[i]=basis[i][b];
        for(int i=3*len-3;i>=0;i-=3) y[wire[i+2]]^=y[wire[i]]&y[wire[i+1]];
        for(unsigned s=possible;s;s&=s-1) {
            int t=std::countr_zero(s);
            Bits z=y[t]^basis[t][b]; delta[t][b]=z;
            if(z) changed|=1u<<t;
            for(int j=0;j<std::min(6,n);++j)
                if(((z>> (1<<j)) ^ z)&~basis[j][b]) support|=1u<<j;
            for(int j=6;j<n;++j)
                if((b & (1<<(j-6))) && z!=delta[t][b^(1<<(j-6))]) support|=1u<<j;
        }
    }
    support|=changed;
    int type=(changed?2:0);
    if(std::popcount(support)==3 && std::has_single_bit(changed)) {
        int t=std::countr_zero(changed);
        unsigned con=support^changed;
        int a=std::countr_zero(con),b=std::countr_zero(con&(con-1));
        type=1;
        for(int j=0;j<total;++j)
            if(delta[t][j]!=(basis[a][j]&basis[b][j])) {type=2;break;}
    }
    int hidden=n-std::popcount(support);
    ++count[len][n][hidden][type];
    if(len>=4 && hidden>=1 && type==2) {
        ++tested[len][hidden];
        if(!delete_two(len,n,total)) ++residual[len][hidden];
    }
}

void enumerate(int i, int alphabet) {
    if(i>0 && i%3==0) evaluate(i/3,alphabet);
    if(i==width) return;
    for(int x=0;x<=alphabet;++x) {
        if(i%3>=1 && x==wire[i-1]) continue;
        if(i%3==2 && x==wire[i-2]) continue;
        wire[i]=x;
        enumerate(i+1,alphabet+(x==alphabet));
    }
}

int main() {
    for(int v=0;v<width;++v)
        for(unsigned t=0;t<(1u<<width);++t) if(t&(1u<<v))
            basis[v][t/64]|=Bits(1)<<(t%64);
    enumerate(0,0);
    std::puts("len,used,hidden,kind,oriented_patterns");
    for(int j=1;j<=maxlen;++j)
        for(int v=3;v<=width;++v)
            for(int h=0;h<=v;++h)
                for(int t=0;t<3;++t) if(count[j][v][h][t])
                    std::printf("%d,%d,%d,%d,%llu\n",j,v,h,t,
                       static_cast<unsigned long long>(count[j][v][h][t]));
    std::fprintf(stderr,"len,hidden,tested,no_deletion\n");
    for(int j=4;j<=maxlen;++j)
        for(int h=1;h<=width;++h) if(tested[j][h])
            std::fprintf(stderr,"%d,%d,%llu,%llu\n",j,h,
                (unsigned long long)tested[j][h],(unsigned long long)residual[j][h]);
}
