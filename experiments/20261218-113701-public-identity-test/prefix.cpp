#include "pattern.hpp"
// Exact marginal on the first eight output gates for the uncapped chain.
// Generate all attempt locations backwards. The only required windows are
// those meeting the current needed prefix. Draw blocks forwards on that cone.
int main(int argc,char** argv){
    assert(argc==4);
    int trials=stoi(argv[1]);u64 seed=stoull(argv[2]);int multiple=stoi(argv[3]);
    Pattern model(26);
    Rng rng(seed);
    int k=26*26*26*26,m=2*k;
    int pos=0,peak=0;long long updates=0;
    array<long long,13> sums{};
    for(int rep=0;rep<trials;++rep){
        vector<int> locations;
        int need=8;
        for(int t=0;t<m*multiple;++t){
            int p=rng.pick(2*(m-3));
            if(p<min(need,m-3)){locations.push_back(p);need=max(need,p+4);}
        }
        peak=max(peak,need);updates+=locations.size();
        auto h=model.eight(rng),v=h;
        int j=rng.pick(5);model.redraw(v.data()+j,rng);model.verify(h,{});model.verify(v,{});
        vector<int> word(need,0);
        copy(h.begin(),h.end(),word.begin());
        for(int i=8;i<min(need,k);++i)word[i]=model.g(0,1+i%25,1+(i+1)%25);
        auto before=word;
        for(auto it=locations.rbegin();it!=locations.rend();++it)model.redraw(word.data()+*it,rng);
        model.verify(before,word);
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
            int z=a[l]-c[l];sums[3*l]+=z;sums[3*l+1]+=z*z;sums[3*l+2]+=a[l];
        }
        sums[12]+=(v!=h);
    }
    cout<<"{\"case\":\"prefix\",\"n\":26,\"k\":"<<k<<",\"seed\":"<<seed<<",\"trials\":"<<trials<<",\"mode\":\"cycle\",\"peak\":"<<peak<<",\"blocks\":"<<updates<<",\"records\":[["<<m*multiple;
    for(auto x:sums)cout<<","<<x;cout<<"]]}"<<endl;
}
