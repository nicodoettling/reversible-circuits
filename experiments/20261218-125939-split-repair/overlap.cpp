#include "game.hpp"
int main(int argc,char** argv){
    assert(argc==2);int seed=stoi(argv[1]);
    Task g;
    Rng rng(seed);
    Word tests[3];
    for(auto& w:tests)for(int j=0;j<26;++j){
        int a,b,c;cin>>a>>b>>c;assert(cin.good());
        w.push_back(g.full.g(a,b,c));
    }
    g.full.verify(tests[0],tests[1]);g.full.verify(tests[0],tests[2]);
    int hits[3]{};
    for(int rep=0;rep<128;++rep)for(int arm=0;arm<3;++arm){
        auto w=tests[arm];
        g.run(w,rng);
        hits[arm]+=count(w.begin(),w.end(),g.full.g(5,6,9))!=0;
    }
    cout<<"{\"case\":\"overlap\",\"seed\":"<<seed<<",\"per_arm\":128,\"hits\":["<<hits[0]<<","<<hits[1]<<","<<hits[2]<<"]}"<<endl;
}
