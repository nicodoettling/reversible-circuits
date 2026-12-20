#include "../20261218-113701-public-identity-test/pattern.hpp"

int main(int argc,char** argv){
    assert(argc==2);
    u64 seed=stoull(argv[1]);
    Rng rng(seed);
    Pattern full(26),half(25);
    int a=full.g(3,4,5),c=full.g(6,5,7),e=full.g(3,4,8),d=full.g(6,8,7);
    int r=full.g(7,2,1),s=full.g(7,1,0);
    vector<int> core{r,s,r,s};
    full.verify(core,{full.g(7,2,0)});
    const int k=26,M=2*k,T=M*M*M;
    vector<int> p;
    for(int j=0;j<7;++j)p.push_back(full.g(1,2+j,3+j));
    // H is the literal concatenation U^{-1} V.
    auto input=[&](const vector<int>& h){
        vector<int> w(h.begin(),h.begin()+4);
        w.insert(w.end(),p.rbegin(),p.rend());
        w.insert(w.end(),core.begin(),core.end());
        w.insert(w.end(),p.begin(),p.end());
        w.insert(w.end(),h.begin()+4,h.end());
        assert(w.size()==k);
        w.resize(M,full.g(0,1,2));
        return w;
    };
    auto walk=[&](vector<int> w){
        auto start=w;
        for(int t=0;t<T;++t){
            int pos=rng.pick(2*(M-3));
            if(pos<M-3)full.redraw(w.data()+pos,rng);
        }
        full.verify(w,start);
        return w;
    };
    array<vector<int>,3> select{input({c,a,c,a,a,c,a,c}),input({c,a,c,a,e,d,e,d}),input({d,e,d,e,e,d,e,d})};
    full.verify(select[0],select[1]);full.verify(select[1],select[2]);
    int hits[3]{};
    for(int rep=0;rep<256;++rep)for(int j=0;j<3;++j){
        auto w=walk(select[j]);
        hits[j]+=count(w.begin(),w.end(),a)||count(w.begin(),w.end(),c);
    }
    int counts[2][4]={};int updates=0;
    for(int rep=0;rep<512;++rep){
        auto h=half.eight(rng);
        auto b=h;
        half.redraw(b.data()+4*rng.pick(2),rng);
        updates+=(b!=h);
        half.verify(h,{});half.verify(b,{});
        for(auto* q:{&h,&b})for(int& x:*q){
            auto [u,v,t]=half.letter[x];
            x=full.g(u+1,v+1,t+1);
        }
        auto w=input(h);
        full.verify(w,input(b));
        w=walk(w);
        auto score=[&](const vector<int>& l){
            array<int,2> f{};
            for(int j=0;j<8;++j){
                f[0]+=count(w.begin(),w.end(),l[j])!=0;
                f[1]+=w[(j<4)?j:(k-8+j)]==l[j];
            }
            return f;
        };
        auto s0=score(h),s1=score(b);
        for(int j=0;j<2;++j){
            int t=s0[j]-s1[j];
            counts[j][0]+=s0[j];counts[j][1]+=s1[j];counts[j][2]+=t*t;counts[j][3]+=(t!=0);
        }
    }
    cout<<"{\"seed\":"<<seed<<",\"n\":26,\"kappa\":26,\"T\":"<<T<<",\"selected_per_arm\":256,\"public\":512,\"changed\":"<<updates<<",\"J\":"<<decimal(half.total)<<",\"hits\":["<<hits[0]<<","<<hits[1]<<","<<hits[2]<<"]";
    for(int j=0;j<2;++j){
        cout<<(j?",\"aligned\":[":",\"present\":[");
        for(int k=0;k<4;++k)cout<<(k?",":"")<<counts[j][k];
        cout<<"]";
    }
    cout<<"}"<<endl;
}
