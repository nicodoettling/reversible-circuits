#include "pattern.hpp"
using Trip=array<int,3>;
vector<int> signature(const Pattern& m,const Pattern::Row& r){
    const auto& b=m.blocks[r.id];
    int a=b.active;
    vector<int> odd;
    for(int k=0;k<12;k+=3){
        int x=m.g(r.w[k],r.w[k+1],r.w[k+2]);
        auto j=find(odd.begin(),odd.end(),x);if(j==odd.end())odd.push_back(x);else odd.erase(j);
    }
    Pattern::Line num;
    num.fill(-1);for(int i=0;i<a;++i)num[r.canon[i]]=i;
    vector<int> out;
    for(int x:odd){
        auto [i,j,k]=m.letter[x];
        if(min({num[i],num[j],num[k]})<0)return {-1};
        out.push_back(m.g(num[i],num[j],num[k]));
    }
    sort(out.begin(),out.end());
    return out;
}
int main(){
    Pattern m(26);int top=-1;
    array<u64,13> counts{},all{};int bads=0;
    array<u64,13> minority{};
    int maxminor=0;
    for(auto& b:m.blocks){
        bool bad=false;
        auto s=signature(m,m.reps[b.members[0]]);
        if(s==vector<int>{-1})bad=true;
        for(int i:b.members)bad|=(s!=signature(m,m.reps[i]));
        if(!bad)for(auto& perm:b.autom){
            vector<int> v;
            for(int x:s){auto [i,j,k]=m.letter[x];v.push_back(m.g(perm[i],perm[j],perm[k]));}
            sort(v.begin(),v.end());if(v!=s)bad=true;
        }
        bads+=bad;
        if(bad){
            int best=b.members.front();
            for(int j:b.members)if(m.reps[j].wires>m.reps[best].wires)best=j;
            auto common=signature(m,m.reps[best]);
            bool unique=common!=vector<int>{-1};
            if(unique)for(auto& perm:b.autom){
                vector<int> v;
                for(int x:common){auto [i,j,k]=m.letter[x];v.push_back(m.g(perm[i],perm[j],perm[k]));}
                sort(v.begin(),v.end());if(v!=common)unique=false;
            }
            for(int j:b.members){
                auto& r=m.reps[j];
                if(!unique||signature(m,r)!=common){
                    if(maxminor<r.wires){maxminor=r.wires;cerr<<"minor "<<maxminor<<" "; for(int w:r.w)cerr<<w<<" ";cerr<<endl;}
                    minority[r.wires]+=1<<(4-r.both);
                }
            }
        }
        for(int i:b.members){
            auto& r=m.reps[i];
            all[r.wires]+=1<<(4-r.both);
            if(!bad)continue;
            counts[r.wires]+=1<<(4-r.both);
            if(top<r.wires){top=r.wires;cerr<<top<<" "; for(int w:r.w)cerr<<w<<" ";cerr<<endl;}
        }
    }
    cout<<"{\"case\":\"parity\",\"patterns\":"<<m.reps.size()<<",\"classes\":"<<m.blocks.size()<<",\"badclasses\":"<<bads<<",\"counts16\":[";
    for(int i=0;i<=12;++i)cout<<(i?",":"")<<counts[i];cout<<"],\"all16\":[";
    for(int i=0;i<=12;++i)cout<<(i?",":"")<<all[i];cout<<"],\"exception16\":[";
    for(int i=0;i<=12;++i)cout<<(i?",":"")<<minority[i];cout<<"]}"<<endl;
}
