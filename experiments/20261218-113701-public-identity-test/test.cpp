#include "common.hpp"
#ifdef LARGE
#include "pattern.hpp"
#endif
template<class Model>
void test(Model& model,u64 seed,int k,int trials,string mode,int denom){
    Rng rnd(seed);
    int m=2*k,n=model.n;
    assert(k>=8&&k%2==0&&denom>=1);
    int pos=mode=="middle"?k/2-4:0;
    u64 cube=u64(m)*m*m;
    vector<u64> times{0,u64(m),u64(m)*m,cube/denom};
    for(u64 x:{8ull,32ull})if(cube/x<cube/denom)times.push_back(cube/x);
    sort(times.begin(),times.end());times.erase(unique(times.begin(),times.end()),times.end());
    int pathlen=n-1;
    vector<int> word(m,0);
    vector<array<long long,13>> sums(times.size());
    cout<<"{\"case\":\"walk\",\"n\":"<<n<<",\"k\":"<<k<<",\"mode\":\""<<mode<<"\",\"trials\":"<<trials<<",\"seed\":"<<seed<<",\"J\":"<<decimal(model.total)<<",\"records\":[";
    for(int rep=0;rep<trials;++rep){
        // Winding path on n-1 data wires. Gate 0 is T(0,1 -> 2).
        for(int i=0;i<k;++i)word[i]=mode=="flat"?0:model.g(0,1+i%pathlen,1+(i+1)%pathlen);
        fill(word.begin()+k,word.end(),0);
        auto h=model.eight(rnd),v=h;
        int j=rnd.pick(5);model.redraw(v.data()+j,rnd);
        copy(h.begin(),h.end(),word.begin()+pos);
        auto before=word;
        vector<int> stripped=word; stripped.erase(stripped.begin()+pos,stripped.begin()+pos+8);
        model.verify(stripped,word);copy(v.begin(),v.end(),word.begin()+pos);model.verify(stripped,word);word=before;
        u64 t=0;
        for(size_t b=0;b<times.size();++b){
            for(;t<times[b];++t){
                unsigned i=rnd.pick(2*(m-3));
                if(i<unsigned(m-3))model.redraw(word.data()+i,rnd);
            }
            // In one draw Y from PHQ compare the test with public H and public V.
            // Reversibility makes (V,Y) exactly the alternative world.
            auto feature=[&](const vector<int>& u){
                int first=(word[pos]==u[0]),aligned=0,matches=0,adj=0;
                for(int l=0;l<8;++l){
                    aligned+=(word[pos+l]==u[l]);
                    if(l<7)adj+=word[pos+l]==u[l]&&word[pos+l+1]==u[l+1];
                    for(int z=0;z<8;++z)matches+=word[pos+l]==u[z];
                }
                return array<int,4>{first,aligned,matches,adj};
            };
            auto a=feature(h),c=feature(v);
            for(int l=0;l<4;++l){
                int z=a[l]-c[l];sums[b][3*l]+=z;sums[b][3*l+1]+=z*z;sums[b][3*l+2]+=a[l];
            }
            sums[b][12]+=(v!=h);
        }
        model.verify(before,word);
    }
    for(size_t b=0;b<times.size();++b){
        if(b)cout<<",";
        cout<<"["<<times[b];for(auto val:sums[b])cout<<","<<val;cout<<"]";
    }cout<<"]}"<<endl;
}
int main(int argc,char** argv){
    assert(argc==7);
    int n=stoi(argv[1]);u64 seed=stoull(argv[2]);int k=stoi(argv[3]),trials=stoi(argv[4]),denom=stoi(argv[6]);
    assert(u64(2*k)*2*k*2*k/denom>=u64(2*k)*2*k);
#ifdef LARGE
    Pattern model(n);
#else
    Dense model(n);
#endif
    test(model,seed,k,trials,argv[5],denom);
}
