#include "game.hpp"
int main(int argc,char** argv){
    assert(argc==4);
    int seed=stoi(argv[1]),k=stoi(argv[2]),N=stoi(argv[3]);
    Task g;
    Rng rng(seed);
    assert(k==26); g.c=g.full.g(6,5,9); g.u={g.a,g.c,g.a,g.c}; Word P{g.full.g(1,9,2)}; for(int j=10;j<=15;++j)P.push_back(g.full.g(1,j,j+1));
    Word Q;
    auto w0=g.start(P,Q,g.u,g.u);
    assert(int(w0.size())==k);
    int hits[2]{},holds=0,sides[2]{};
    auto chk=g.u;for(int& x:chk)x=g.toData(x);
    auto r=g.data.size(chk.data());
    for(int rep=0;rep<N;++rep)for(int b=0;b<2;++b){
        auto x=g.u,y=g.u;
        if(b){
            int side=rng.pick(2);auto& f=side?x:y;
            f=g.refresh(f,rng);++sides[side];holds+=f==g.u;
        }
        auto w=g.start(P,Q,x,y);g.full.verify(w,w0);
        g.run(w,rng);hits[b]+=g.has(w,g.u);
    }
    cout<<"{\"case\":\"conditional\",\"seed\":"<<seed<<",\"n\":26,\"k\":"<<k<<",\"per_arm\":"<<N<<",\"J\":"<<decimal(g.data.total)<<",\"r\":"<<r<<",\"holds\":"<<holds<<",\"left\":"<<sides[1]<<",\"hits\":["<<hits[0]<<","<<hits[1]<<"]}"<<endl;
}
