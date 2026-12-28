// Reuse only the equality-pattern iterator and Boolean ring arithmetic.
// The main of patterns.cpp is disabled.
#define EXTRA_PATTERN_TEST
#include "patterns.cpp"

bool reducible(int len,int used) {
    for(int i=0;i<len;++i) for(int j=i+1;j<len;++j) {
        auto [t,a,b]=gates[i];
        auto [u,c,d]=gates[j];
        if(t!=u || !((a==c && b==d)||(a==d && b==c))) continue;
        Polynomial current[N];
        for(int w=0;w<used;++w) current[w].push_back(1u<<w);
        for(int z=0;z<len;++z) if(z!=i && z!=j) {
            auto [s,l,r]=gates[z];
            for(auto x:current[l]) for(auto y:current[r]) toggle(current[s],x|y);
        }
        bool equal = true;
        for(int w=0;w<used;++w) equal &= std::is_permutation(current[w].begin(),current[w].end(),
                                  state_polynomial[w].begin(),state_polynomial[w].end());
        if(equal) return true;
    }
    return false;
}

Bucket tested[L+1][N+1], residual[L+1][N+1];
void check_extra(int len,int used,int hidden,int kind) {
    if(len>=4 && hidden>=1 && kind==2) {
        ++tested[len][hidden].total;
        if(!reducible(len,used)) {
            auto& target=residual[len][hidden];
            if(target.total++==0) target.first=code(len);
        }
    }
}

int main() {
    maxlen=L; width=N; verify_width=0;
    for(int t=0;t<N;++t) state_polynomial[t].push_back(1u<<t);
    traverse(0,0,0);
    std::cout<<"len,hidden,tested,no_deletion,example\n";
    for(int l=4;l<=L;++l) for(int h=1;h<=N;++h)
        if(tested[l][h].total)
           std::cout<<l<<','<<h<<','<<tested[l][h].total<<','
                    <<residual[l][h].total<<','<<residual[l][h].first<<'\n';
}
