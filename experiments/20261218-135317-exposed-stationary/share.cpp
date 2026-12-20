#define EXPOSED_LIBRARY
#include "exposure.cpp"
int main(int argc,char** argv){
    assert(argc==2);
    u64 seed=stoull(argv[1]);
    Trial t(26,22,seed);
    int a=t.g(0,1,4),b=t.g(0,4,3);
    t.verify({a,b,a,b},{t.g(0,1,3)});
    int hist[2]={};
    for(int bit=0;bit<2;++bit)for(int j=0;j<128;++j){
        auto left=t.fresh(22);
        auto right=t.fresh(22);
        auto w=t.link(left,bit?a:0,right);
        hist[bit]+=find(w.begin(),w.end(),a)!=w.end();
    }
    cout<<"{\"seed\":"<<seed<<",\"N\":128,\"n\":26,\"L\":22,\"hits\":["
        <<hist[0]<<","<<hist[1]<<"]}\n";
}
