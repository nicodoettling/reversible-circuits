#include "game.hpp"
int main(int argc,char** argv){
    assert(argc==2);int seed=stoi(argv[1]);
    Task g;
    Rng rng(seed);
    Word tests[2];
    for(auto& w:tests)for(int j=0;j<26;++j){
        int a,b,c;cin>>a>>b>>c;assert(cin.good());
        w.push_back(g.full.g(a,b,c));
    }
    assert(tests[0]!=tests[1]);
    g.full.verify(tests[0],tests[1]);
    int hits[2]{};
    for(int rep=0;rep<256;++rep)for(int arm=0;arm<2;++arm){
        auto w=tests[arm];
        g.run(w,rng);
        hits[arm]+=count(w.begin(),w.end(),g.a)>=3;
    }
    cout<<"{\"case\":\"residual\",\"seed\":"<<seed<<",\"per_arm\":256,\"hits\":["<<hits[0]<<","<<hits[1]<<"]}"<<endl;
}
