// Input = physical words (target,control,control). Group by exact exterior orbit.
// Separate calculation from the local moves that discovered the component.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <numeric>
#include <vector>
#include <stdexcept>
using namespace std;
using K=uint64_t;
using Gate=array<uint8_t,3>;
using Word=array<Gate,9>;
using Ext=array<Gate,5>;
constexpr Gate a={0,2,3},b={0,1,4},c={1,0,4},h={1,2,3},p={5,6,7},q={8,9,10};
void require(bool v){if(!v)throw runtime_error("invalid barrier instance");}
int altitude(const Word& w){
    unsigned seen=31;
    for(const Gate& g:w) for(auto v:g)seen|=1u<<v;
    return popcount(seen)-5;
}
// Two extra wires may be interchanged iff their columns are identical.
// For each slot store the target as two and a control as one.
template<size_t L> auto label(const array<Gate,L>& w){
    int roles[16]={};
    for(size_t i=0;i<L;++i){
        auto g=w[i];
        for(int j=0;j<3;++j)roles[g[j]]|=(j==0?2:1)<<(2*i);
    }
    int order[16]={},rank[16]={0,1,2,3,4};
    int count=5;
    for(int i=5;i<16;++i)if(roles[i]){
        int j=count++;
        while(j>5&&roles[order[j-1]]<roles[i]){
            order[j]=order[j-1];--j;
        }
        order[j]=i;
    }
    for(int i=5;i<count;++i)rank[order[i]]=i;
    unsigned __int128 z=0;
    for(const Gate& g:w){
        int u=rank[g[1]],v=rank[g[2]];
        z=(z<<12)|(rank[g[0]]<<8)|(min(u,v)<<4)|max(u,v);
    }
    return z;
}
struct UF{
    vector<int> p;
    UF(int n):p(n,-1){}
    int root(int v){
        int x=v;
        while(p[x]>=0)x=p[x];
        while(v!=x){int w=p[v];p[v]=x;v=w;}
        return x;
    }
    void join(int v,int w){
        v=root(v);w=root(w);if(v==w)return;
        if(p[w]<p[v])swap(w,v);
        p[v]+=p[w];p[w]=v;
    }
};
int main(int argc,char** argv){
    require(argc==3);
    int cut=stoi(argv[1]);require(cut==0||cut==1);
    auto src=label(cut?Word{b,c,a,b,h,p,p,q,q}:Word{a,b,c,a,b,p,p,q,q});
    auto dst=label(cut?Word{a,h,b,c,b,p,p,q,q}:Word{h,b,c,b,h,p,p,q,q});
    ifstream in(argv[2],ios::binary|ios::ate);require(bool(in));
    int n=in.tellg()/sizeof(Word);in.seekg(0);
    vector<Word> words(n);
    require(bool(in.read((char*)words.data(),n*sizeof(Word))));
    require(in.peek()==EOF);
    int lo=-1,hi=-1,H=0;
    vector<int8_t> levels(n),reach(n,-1);
    for(int i=0;i<n;++i){
        levels[i]=altitude(words[i]);
        H=max(H,int(levels[i]));
        auto id=label(words[i]);
        if(id==src)lo=i;
        if(id==dst)hi=i;
    }
    require(H==6&&lo>=0&&levels[lo]==6);
    require(cut?hi<0:hi>=0);
    vector<array<int,6>> stars(n);
    for(int pos=0;pos<6;++pos){
        vector<pair<K,int>> entries(n);
        for(int i=0;i<n;++i){
            Ext e;int k=0;
            for(int j=0;j<9;++j)if(j<pos||j>=pos+4)e[k++]=words[i][j];
            entries[i]={K(label(e)),i};
        }
        sort(entries.begin(),entries.end());
        int stars_count=0;
        for(int start=0,stop;start<n;start=stop){
            int best=entries[start].second;
            stop=start+1;
            while(stop<n&&entries[stop].first==entries[start].first){
                int k=entries[stop++].second;
                if(levels[best]<levels[k])best=k;
            }
            ++stars_count;
            for(int j=start;j<stop;++j)stars[entries[j].second][pos]=best;
        }
        cerr<<"cut "<<cut<<" position "<<pos<<" orbits "<<stars_count<<endl;
    }
    UF uf(n);
    for(int level=H;level>=0;--level){
        int sets=0,total=0;
        for(int i=0;i<n;++i)if(levels[i]==level)for(int j:stars[i]){
            require(levels[j]>=levels[i]);
            uf.join(i,j);
        }
        int top=uf.root(lo);
        for(int i=0;i<n;++i)if(levels[i]>=level){
            ++total;
            int k=uf.root(i);
            if(k==i)++sets;
            if(k==top&&reach[i]<0)reach[i]=level;
        }
        cout<<"{\"cut\":"<<cut<<",\"threshold\":"<<level<<",\"orbits\":"<<total
            <<",\"components\":"<<sets<<",\"at_source\":"<<-uf.p[top]
            <<",\"at_target\":"<<(hi<0?0:-uf.p[uf.root(hi)])<<"}"<<endl;
    }
    int bound=0,counts[7][7]={};
    for(int i=0;i<n;++i){
        require(reach[i]>=0&&reach[i]<=levels[i]);
        int k=levels[i]-reach[i];bound=max(bound,k);
        ++counts[int(levels[i])][int(reach[i])];
    }
    cout<<"{\"cut\":"<<cut<<",\"barrier\":"<<bound<<",\"target_floor\":"<<(hi<0?-1:int(reach[hi]))<<",\"bins\":[";
    bool comma=false;
    for(int i=0;i<=6;++i)for(int k=0;k<=i;++k)if(counts[i][k]){
        if(comma)cout<<",";comma=true;
        cout<<"["<<i<<","<<k<<","<<counts[i][k]<<"]";
    }
    cout<<"]}"<<endl;
}
