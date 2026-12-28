// Test every equality pattern of a four-slot word for the pair-support condition.
#define EXTRA_PATTERN_TEST
#include "patterns.cpp"
using Gate = std::array<int,3>;
using Word = std::array<Gate,4>;
Count found=0,recovered=0,all=0,tested=0,equal=0,failed=0,other=0,pasch=0,ex=0;
Mask bit(int w){return 1u<<w;}
Mask control(Gate g){return bit(g[1])|bit(g[2]);}
Mask sites(Gate g){return control(g)|bit(g[0]);}
bool sparse(const Word &w) {
    for(int i=1;i<4;++i) for(int j=0;j<i;++j)
        if(std::popcount(sites(w[i])&sites(w[j]))>1) return false;
    return true;
}
bool dependent(Gate g,Gate h) {
    return (control(g)&bit(h[0])) || (control(h)&bit(g[0]));
}
Mask run(const Word& w,Mask in) {
    for(auto g:w) if((in&control(g))==control(g)) in^=bit(g[0]);
    return in;
}
bool reconstruct(const Word& w,int used) {
    Word z;
    int c=0;
    for(int a=0;a<used;++a) for(int b=a+1;b<used;++b) {
        Mask in=bit(a)|bit(b);
        Mask diff=run(w,in)^in;
        if(!diff) continue;
        if(!std::has_single_bit(diff) || (diff&in) || c==4) return false;
        z[c++]={std::countr_zero(diff),a,b};
    }
    if(c!=4 || !sparse(z)) return false;
    if(!std::is_permutation(z.begin(),z.end(),w.begin(),w.end()))
        throw std::logic_error(code(4));
    return true;
}

void check_extra(int len,int used,int,int) {
    if(len!=4) return;
    ++all;
    Word w;
    for(int i=0;i<4;++i) {
        w[i]=gates[i];
        if(w[i][1]>w[i][2]) std::swap(w[i][1],w[i][2]);
    }
    bool ok=sparse(w);
    if(reconstruct(w,used)) ++recovered;
    if(!ok) return;
    ++found;
    bool is_pasch=true;
    for(int t=0;t<used;++t) {
        int f=0; for(auto g:w) if(sites(g)&bit(t)) ++f;
        if(f!=2) is_pasch=false;
    }
    if(is_pasch) ++pasch;
    std::array<int,4> order={0,1,2,3};
    do {
        ++tested;
        Word z;
        bool inversion=false;
        for(int i=0;i<4;++i) {
            z[i]=w[order[i]];
            for(int j=0;j<i;++j)
                if(order[j]>order[i] && dependent(z[i],z[j])) inversion=true;
        }
        bool differs=false;
        if(inversion) {
            // Evaluation on a subset suffices for negative answers.
            for(Mask in=0;in<(1u<<used);++in)
                if(std::popcount(in)==3 && run(w,in)!=run(z,in)) {differs=true;break;}
            if(!differs) {
                ++other;
                for(Mask in=0;in<(1u<<used);++in)
                    if(run(w,in)!=run(z,in)) {differs=true;break;}
            }
        }
        if(!differs) ++equal;
        if(!differs && inversion) {
            if(!is_pasch) ++failed;
            if(ex++==0) {
                std::cerr<<code(4)<<" ";
                for(int pos=3;pos>=0;--pos) {
                    if(pos!=3) std::cerr<<".";
                    for(int t:gates[order[pos]]) std::cerr<<char('a'+t);
                }
                std::cerr<<std::endl;
            }
        }
    } while(std::next_permutation(order.begin(),order.end()));
}
int main() {
    maxlen=4;width=12;verify_width=0;
    for(int t=0;t<N;++t) state_polynomial[t].push_back(1u<<t);
    traverse(0,0,0);
    std::cout<<"{\"all\":"<<all<<",\"sparse\":"<<found<<",\"recovered\":"<<recovered
        <<",\"orders\":"<<tested<<",\"equal\":"<<equal<<",\"other\":"<<other
        <<",\"pasch\":"<<pasch<<",\"pasch_exceptions\":"<<ex<<",\"bad\":"<<failed<<"}"<<std::endl;
    return failed || recovered!=found;
}
