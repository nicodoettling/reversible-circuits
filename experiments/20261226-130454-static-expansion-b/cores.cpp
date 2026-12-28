// Check classification of large four-block fibers and identity edge types.
#define EXTRA_PATTERN_TEST
#include "patterns.cpp"
#include <map>
#include <tuple>

using Triple = std::array<int,3>;
std::map<std::tuple<int,int,int>, Count> inventory;
std::map<std::tuple<int,int,int,int>, Count> identity;

bool two(int used) {
    // Algebraically compare the candidate word with every ordered two-gate word.
    Polynomial x[N];
    for(int i=0;i<used;++i) x[i].push_back(1u<<i);
    auto apply = [&](int t,int a,int b) {
        for(auto u:x[a]) for(auto v:x[b]) toggle(x[t],u|v);
    };
    for(int t=0;t<used;++t) for(int a=0;a<used;++a) if(t!=a)
      for(int b=a+1;b<used;++b) if(t!=b) {
        apply(t,a,b);
        for(int z=0;z<used;++z) for(int c=0;c<used;++c) if(z!=c)
          for(int d=c+1;d<used;++d) if(z!=d) {
            apply(z,c,d);
            bool same=true;
            for(int i=0;i<used && same;++i)
              same=std::is_permutation(x[i].begin(),x[i].end(),
                               state_polynomial[i].begin(),state_polynomial[i].end());
            if(same) return true;
            apply(z,c,d);
          }
        apply(t,a,b);
      }
    return false;
}

bool cubic(int n) {
    int diff=0;
    for(int i=0;i<n;++i) {
        const auto& p=state_polynomial[i];
        if(p.size()==1 && p[0]==(1u<<i)) continue;
        if(++diff>1 || p.size()!=2) return false;
        int k= p[0]==(1u<<i);
        if(p[1-k]!=(1u<<i) || (p[k]&(1u<<i)) || std::popcount(p[k])!=3) return false;
    }
    return diff==1;
}

void check_extra(int len,int used,int hidden,int kind) {
    if(len==4 && hidden>0 && kind!=0) {
        const int cat=kind==1?1:(cubic(used)?3:(two(used)?2:4));
        ++inventory[{used,hidden,cat}];
        if(cat==4) throw std::logic_error(code(4));
    }
    if(len==5 && kind==0) {
        auto [t,a,b]=gates[0];
        auto [s,c,d]=gates[4];
        int cross=(t==c || t==d)+(s==a || s==b);
        int common=(a==c || a==d)+(b==c || b==d);
        ++identity[{used,s==t,cross,common}];
    }
}

int main() {
    maxlen=L; width=9; verify_width=0;
    for(int t=0;t<N;++t) state_polynomial[t].push_back(1u<<t);
    traverse(0,0,0);
    std::cout<<"type,names,hidden,kind,same_target,cross,common_controls,patterns\n";
    for(auto [key,num]:inventory) {
        auto [u,h,k]=key;
        std::cout<<"four,"<<u<<','<<h<<','<<k<<",,,,"<<num<<'\n';
    }
    for(auto [key,num]:identity) {
        auto [u,s,x,c]=key;
        std::cout<<"five,"<<u<<",,,"<<s<<','<<x<<','<<c<<','<<num<<'\n';
    }
}

