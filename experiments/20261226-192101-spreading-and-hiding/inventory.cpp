// Check any proposed separating set supplied as 27-byte words (t,i,j)*9.
// This verifier shares no gate, move, orbit or enumeration code with the search.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <string>
#include <iostream>
#include <fstream>
#include <set>
#include <map>
#include <stdexcept>
#include <vector>
using namespace std;
using K=uint64_t;
using Wide=unsigned __int128;
using Letter=array<uint8_t,3>;
using Word=array<Letter,9>;
constexpr Word I={{{0,1,4},{1,0,4},{0,2,3},{0,1,4},{1,2,3},{0,2,3},{0,2,3},{0,2,3},{0,2,3}}};
constexpr Word J={{{0,2,3},{1,2,3},{0,1,4},{1,0,4},{0,1,4},{0,2,3},{0,2,3},{0,2,3},{0,2,3}}};
void ensure(bool b){if(!b)throw runtime_error("invalid certificate");}
static_assert(sizeof(Word)==27);
constexpr int first=5;
constexpr int width=16;

struct Shape{
    Wide id;
    K mass;
    int high;
};
Shape shape(const Letter* a,int l,int fixed){
    // Name at first occurrence. The only ties are fresh controls in one gate.
    // Order tied controls by the first position with unequal roles.
    int index[width];fill_n(index,width,-1);
    for(int j=0;j<fixed;++j)index[j]=j;
    int next=fixed;
    Wide serial=0;
    int doubles=0;
    for(int h=0;h<l;++h){
        int t=a[h][0],u=a[h][1],v=a[h][2];
        if(index[t]<0)index[t]=next++;
        if(index[u]<0&&index[v]<0){
            int d=0;
            for(int k=h+1;k<l&&!d;++k){
                auto role=[&](int w){return a[k][0]==w?1:(a[k][1]==w||a[k][2]==w)?2:0;};
                d=role(u)-role(v);
            }
            if(d<0)swap(u,v);
            if(!d)++doubles;
        }
        if(index[u]<0)index[u]=next++;
        if(index[v]<0)index[v]=next++;
        serial=(serial<<12)|(index[t]<<8)|(min(index[u],index[v])<<4)|max(index[u],index[v]);
    }
    K mass=1;
    for(int j=fixed;j<next;++j)mass*=width-j;
    ensure((mass%(1<<doubles))==0);
    return {serial,mass>>doubles,next};
}
void action(const Word& w,K* a){
    for(auto g:w)a[g[0]]^=a[g[1]]&a[g[2]];  // inverse word
}
void validate_product(const Word& w){
    int high=first;
    for(auto g:w){
        int t=g[0],x=g[1],y=g[2];
        ensure(t<width&&x<y&&y<width&&t!=x&&t!=y);
        high=max({t+1,y+1,high});
    }
    for(int p=0;p<(1<<high);p+=64){
        K a[width]={0xAAAAAAAAAAAAAAAAULL,0xCCCCCCCCCCCCCCCCULL,0xF0F0F0F0F0F0F0F0ULL,
            0xFF00FF00FF00FF00ULL,0xFFFF0000FFFF0000ULL,0xFFFFFFFF00000000ULL};
        for(int j=6;j<high;++j)a[j]=((p>>j)&1)?~K(0):0;
        K b[width];copy_n(a,high,b);
        action(w,a);action(I,b);
        for(int j=0;j<high;++j)ensure(a[j]==b[j]);
    }
}
struct Row{K exterior,product;unsigned int units,extsize;};
int main(int argc,char** argv){
    ensure(argc==3||argc==4); // candidate, pattern list, [pattern counts]
    bool verify=argc==4;
    ifstream in(argv[1],ios::binary);
    ensure(bool(in));
    map<K,K> expected;
    if(verify){
        ifstream counts(argv[3]);ensure(bool(counts));K code,num;
        while(counts>>code>>num)ensure(expected.emplace(code,num).second);
        ensure(counts.eof()&&!expected.empty());
    }
    set<K> need;
    vector<Word> words;
    Word a;
    while(in.read(reinterpret_cast<char*>(&a),27)){
        validate_product(a);words.push_back(a);
    }
    ensure(in.eof()&&in.gcount()==0);
    validate_product(J);
    vector<unsigned int> masses;
    K volume=0;
    {
        vector<Wide> ids;
        for(auto& w:words){
            auto e=shape(&w[0],9,first);
            ids.push_back(e.id);
            ensure(e.mass<=(1ULL<<32)-1);
            masses.push_back(e.mass);
            volume+=e.mass;
        }
        sort(ids.begin(),ids.end());
        ensure(adjacent_find(ids.begin(),ids.end())==ids.end());
        ensure(binary_search(ids.begin(),ids.end(),shape(&I[0],9,first).id));
        ensure(!binary_search(ids.begin(),ids.end(),shape(&J[0],9,first).id));
    }
    cout<<"{\"kind\":\"separating set\",\"direction\":\"left\",\"orbits\":"<<words.size()
        <<",\"volume\":"<<volume<<",\"source\":true,\"target\":false,\"verified_products\":true}"<<endl;
    for(int pos=0;pos<6;++pos){
        vector<Row> rows(words.size());
        for(size_t j=0;j<words.size();++j){
            Letter outside[5];int h=0;
            for(int l=0;l<9;++l)if(l<pos||l>=pos+4)outside[h++]=words[j][l];
            auto e=shape(outside,5,first);
            auto g=shape(&words[j][pos],4,0);
            ensure(e.mass<(1ULL<<32));
            rows[j]={K(e.id),K(g.id),masses[j],unsigned(e.mass)};
        }
        sort(rows.begin(),rows.end(),[](auto& a,auto& b){
            return a.exterior==b.exterior?a.product<b.product:a.exterior<b.exterior;
        });
        K count=0,total=0;
        for(size_t j=0;j<rows.size();){
            auto r=rows[j];K n=0;
            do{ensure(r.extsize==rows[j].extsize);n+=rows[j++].units;}while(j<rows.size()&&rows[j].exterior==r.exterior);
            ++count;total+=n;
            ensure(n%r.extsize==0);
            need.insert(r.product);
            if(verify)ensure(expected.at(r.product)==n/r.extsize);
        }
        ensure(total==volume);
        cout<<"{\"window\":"<<pos<<",\"exterior_orbits\":"<<count<<",\"patterns_so_far\":"<<need.size()
            <<",\"mass\":"<<total<<",\"all_fibers_checked\":"<<(verify?"true":"false")<<"}"<<endl;
    }
    if(!verify){
        ofstream out(argv[2]);
        for(K h:need)out<<h<<"\n";
        out.flush();ensure(bool(out));
    }else ensure(need.size()==expected.size());
}
