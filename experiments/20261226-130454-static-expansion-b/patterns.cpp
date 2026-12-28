// Enumerate oriented-control equality patterns. No quotient by switching controls.
// Append a gate to the left of the current list (rightmost acts first).
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint32_t;
using Polynomial = std::vector<Mask>;
using Count = std::uint64_t;
constexpr int L = 5, N = 3*L;
struct Bucket {
    Count total = 0;
    std::string first;
};
Bucket counts[L+1][N+1][N+1][3];
std::array<Polynomial,N> state_polynomial;
std::array<std::array<int,3>,L> gates;
int maxlen, width, verify_width;
Count direct_count[L+1][N+1];

std::string code(int len) {
    std::string val;
    for(int i=len-1; i>=0; --i) {
        if(i<len-1) val += '.';
        for(int v: gates[i]) val += char('a'+v);
    }
    return val;
}

void toggle(Polynomial& p, Mask term) {
    auto t = std::find(p.begin(),p.end(),term);
    if(t==p.end()) p.push_back(term);
    else { *t=p.back(); p.pop_back(); }
}

void direct_check(int len,int used,Mask essential,int kind) {
    const Mask size=1u<<used;
    std::vector<Mask> out(size);
    Mask actual=0;
    for(Mask i=0;i<size;++i) {
        Mask y=i;
        for(int step=0;step<len;++step) {
            auto [t,a,b]=gates[step];
            y ^= (((y>>a)&(y>>b))&1u)<<t;
        }
        out[i]=y^i;
        actual |= out[i];
        Mask y2=0;
        for(int t=0;t<used;++t)
            for(auto m: state_polynomial[t]) if((i&m)==m) y2^=1u<<t;
        if(y!=y2) throw std::logic_error("truth table");
    }
    for(int t=0;t<used;++t)
        for(Mask i=0;i<size;++i)
            if(out[i]!=out[i^(1u<<t)]) {actual|=1u<<t; break;}
    int direct_kind=actual?2:0;
    if(std::popcount(actual)==3) {
        for(int t=0;t<used;++t) if((actual>>t)&1u) {
            Mask con=actual^(1u<<t);
            bool same=true;
            for(Mask i=0;i<size;++i)
                if(out[i]!=(((i&con)==con)?1u<<t:0u)) {same=false;break;}
            if(same) direct_kind=1;
        }
    }
    if(actual!=essential || direct_kind!=kind) throw std::logic_error("essential wires");
    ++direct_count[len][used];
}

#ifdef EXTRA_PATTERN_TEST
void check_extra(int len,int used,int hidden,int kind);
#endif
void visit(int len, int used, Mask changes) {
    Mask essential=changes;
    int kind=0;
    if(changes!=0) {
        kind=2;
        for(Mask bits=changes;bits;bits &= bits-1) {
            int t=std::countr_zero(bits);
            for(Mask m: state_polynomial[t]) {
                essential |= m;
                if(std::has_single_bit(changes) && state_polynomial[t].size()==2 &&
                    std::popcount(m)==2 && (changes&m)==0 &&
                    (state_polynomial[t][0]==changes || state_polynomial[t][1]==changes)) kind=1;
            }
        }
    }
#ifdef EXTRA_PATTERN_TEST
    check_extra(len,used,used-std::popcount(essential),kind);
#endif
    if(used<=verify_width) direct_check(len,used,essential,kind);
    auto& bucket=counts[len][used][used-std::popcount(essential)][kind];
    if(bucket.total++==0) bucket.first=code(len);
}

void traverse(int len, int used, Mask changes) {
    if(len>=maxlen) return;
    Polynomial previous;
    previous.reserve(24);
    for(int t=0;t<std::min(used+1,width);++t) {
        const int u=std::max(used,t+1);
        for(int a=0;a<std::min(u+1,width);++a) if(a!=t) {
            const int v=std::max(u,a+1);
            for(int b=0;b<std::min(v+1,width);++b) if(b!=a && b!=t) {
                const int next=std::max(v,b+1);
                gates[len]={t,a,b};
                previous=state_polynomial[t];
                for(auto x:state_polynomial[a])
                    for(auto y:state_polynomial[b]) toggle(state_polynomial[t],x|y);
                Mask new_changes=changes | (1u<<t);
                if(state_polynomial[t].size()==1 && state_polynomial[t][0]==(1u<<t))
                    new_changes ^= 1u<<t;
                visit(len+1,next,new_changes);
                if(len+1<maxlen) traverse(len+1,next,new_changes);
                state_polynomial[t].swap(previous);
            }
        }
    }
}

#ifndef EXTRA_PATTERN_TEST
int main(int argc, char **argv) {
    if(argc!=4) return 1;
    maxlen=std::stoi(argv[1]); width=std::stoi(argv[2]); verify_width=std::stoi(argv[3]);
    if(maxlen<1||maxlen>L||width<3||width>N||verify_width>width) return 2;
    for(int t=0;t<N;++t) state_polynomial[t].push_back(1u<<t);
    traverse(0,0,0);
    std::cout << "len,used,hidden,kind,oriented_patterns,direct_checked,first_output_word_target_first\n";
    for(int len=1;len<=maxlen;++len)
        for(int i=3;i<=width;++i)
            for(int j=0;j<=i;++j)
                for(int h=0;h<3;++h) {
                    auto& b=counts[len][i][j][h];
                    if(b.total) std::cout<<len<<','<<i<<','<<j<<','<<h<<','<<b.total<<','
                       << (direct_count[len][i]?b.total:0)<<','<<b.first<<'\n';
                }
    return 0;
}
#endif
