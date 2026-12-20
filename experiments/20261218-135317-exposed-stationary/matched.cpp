#define EXPOSED_LIBRARY
#include "exposure.cpp"
int main(int argc,char** argv){
    assert(argc==3);
    int mode=atoi(argv[1]);
    u64 seed=stoull(argv[2]);
    Trial t(26,22,seed);
    int g=t.g(0,1,3),h=t.g(1,2,3),z=t.g(0,1,2);
    assert(z==0);
    Word active=mode?Word{z,h,z,z,h,z,h,g}:Word{g,h};
    t.verify(active,{g,h});
    int cnt[4]={};
    for(int j=0;j<128;++j){
        int b=t.rng.pick(2);
        Word a=t.fresh(22),tail=t.fresh(22-active.size());
        Word q[2],raw[2];
        int idx=0;
        for(int k:{0,1}){
            Word s=(b^k)?active:Word(active.size(),z);
            s.insert(s.end(),tail.begin(),tail.end());
            raw[k]=s;raw[k].insert(raw[k].begin(),k?h:g);
            q[k]=t.link(a,k?h:g,s);
            idx|=int(find(q[k].begin(),q[k].end(),g)!=q[k].end())<<k;
        }
        t.verify(raw[0],raw[1]);
        t.verify(q[0],q[1]);
        ++cnt[idx];
    }
    cout<<"{\"mode\":"<<mode<<",\"seed\":"<<seed<<",\"paired\":["
        <<cnt[0]<<","<<cnt[1]<<","<<cnt[2]<<","<<cnt[3]<<"]}\n";
}
