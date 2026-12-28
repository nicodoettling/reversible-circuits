// Independent fixed-alphabet check. No relators, renaming or free cancellation.
// A window is uniquely determined up to a refill by the exterior and global product.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <string>
using namespace std;
using P=uint64_t;
struct G{int control,change;};
int n,m,d;
vector<G> letters;
P power_d[13];
void require(bool b){if(!b)throw runtime_error("failed check");}
int index_of(int t,int a,int b){
    for(int i=0;i<d;++i)if(letters[i].control==((1<<a)|(1<<b))&&letters[i].change==(1<<t))return i;
    throw runtime_error("bad gate");
}
P pack(vector<int> a){
    while(int(a.size())<m)a.push_back(a.front());
    P w=0;for(auto it=a.rbegin();it!=a.rend();++it)w=w*d+*it;return w;
}
inline int gate(int g,int x){
    auto [c,h]=letters[g];return ((x&c)==c)?x^h:x;
}
int eval(P w,int k,int x){
    // Leftmost first. Equality of these inverse maps is equivalent.
    for(int j=0;j<k;++j){x=gate(w%d,x);w/=d;}
    return x;
}
bool equal(P a,P b,int k){
    for(int x=0;x<(1<<n);++x)if(eval(a,k,x)!=eval(b,k,x))return false;
    return true;
}
using Sample=array<P,8>;
Sample base{};
void apply_letter(Sample& x,int g){
    auto [c,h]=letters[g];int i=countr_zero(unsigned(c));
    x[countr_zero(unsigned(h))]^=x[i]&x[countr_zero(unsigned(c^(1<<i)))];
}
P key(const Sample& s){
    P h=23498521;for(int j=0;j<n;++j)h=(h^(s[j]+5009)) * 0x9E3779B97F4A7C15ULL;
    return h;
}
unordered_map<P,vector<int>> mates;
unordered_map<P,vector<P>> groups;
unordered_map<P,vector<P>> classes;
const vector<P>& options(P w){
    Sample u=base;
    P l=w;
    for(int j=0;j<4;++j){apply_letter(u,l%d);l/=d;}
    auto& q=groups[key(u)];
    for(P v:q)if(equal(v,w,4))return classes.at(v);
    q.push_back(w);
    auto& result=classes[w];
    // For inverse action A,B,C,D in chronological order, U=D C B A.
    // Test A,B against C D U, computed by applying D,C to the result.
    for(int h=0;h<d;++h){
        apply_letter(u,h);
        for(int g=0;g<d;++g){
            apply_letter(u,g);auto it=mates.find(key(u));
            if(it!=mates.end())for(int p:it->second){
                P z=p+power_d[2]*(g+d*h);
                if(equal(z,w,4))result.push_back(z);
            }
            apply_letter(u,g);
        }
        apply_letter(u,h);
    }
    require(find(result.begin(),result.end(),w)!=result.end());
    return result;
}
void close_component(P from,P to,int limit){
    vector<P> words={from};unordered_set<P> seen={from};
    array<unordered_set<P>,12> outside;
    P counters=0;
    for(size_t j=0;j<words.size();++j){
        if((j+1)%500000==0)cerr<<"expanded "<<j+1<<" seen "<<words.size()<<endl;
        require(int(j)<limit);
        P w=words[j];
        for(int k=0;k<=m-4;++k){
            P a=w%power_d[k],b=w/power_d[k+4];
            if(!outside[k].insert(a+power_d[k]*b).second)continue;
            P v=w/power_d[k]%power_d[4];P rest=w-power_d[k]*v;
            for(P r:options(v)){
                ++counters;
                P y=rest+power_d[k]*r;
                if(y==to){
                    cout<<"{\"width\":"<<n<<",\"length\":"<<m<<",\"reached\":true,\"expanded\":"<<j+1<<"}"<<endl;
                    return;
                }
                if(seen.insert(y).second)words.push_back(y);
            }
        }
    }
    require(counters==words.size()*(m-3));
    cout<<"{\"width\":"<<n<<",\"length\":"<<m<<",\"reached\":false,\"size\":"<<words.size()
        <<",\"edge_slots\":"<<counters<<",\"stored_classes\":"<<classes.size()<<"}"<<endl;
}
int main(int argc,char** argv){
    require(argc==4);
    n=stoi(argv[1]);m=stoi(argv[2]);int limit=stoi(argv[3]);
    require(5<=n&&n<=8&&(m==7||(m==9&&n==5)));
    for(int t=0;t<n;++t)for(int j=1;j<n;++j)for(int i=0;i<j;++i)
        if(t!=i&&t!=j)letters.push_back({(1<<i)|(1<<j),1<<t});
    d=int(letters.size());
    power_d[0]=1;for(int i=1;i<=m;++i)power_d[i]=d*power_d[i-1];
    // Sample all two-one states and all states with at most two zeros, as space permits.
    // This filter never rejects a true equality. Full verification follows every match.
    int p=0;
    for(int r:{2,1,0,3,4})for(int x=0;x<(1<<n)&&p<64;++x)
        if(min(popcount(unsigned(x)),n-popcount(unsigned(x)))==r){
            for(int j=0;j<n;++j)if(x>>j&1)base[j]|=P(1)<<p;
            ++p;
        }
    for(int i=0;i<d;++i)for(int j=0;j<d;++j){
        Sample u=base;apply_letter(u,i);apply_letter(u,j);mates[key(u)].push_back(i+d*j);
    }
    int a=index_of(0,2,3),b=index_of(0,1,4),c=index_of(1,0,4),h=index_of(1,2,3);
    P left=pack({a,b,c,a,b}),right=pack({h,b,c,b,h});
    require(equal(left,right,m));
    close_component(left,right,limit);close_component(right,left,limit);
    return 0;
}
