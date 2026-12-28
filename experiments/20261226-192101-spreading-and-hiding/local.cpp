// Search for consequences of physical relations of length <=4 per side.
// Input/output words use letters A..Zabcd at width five.
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <stdexcept>
#include <tuple>
#include <vector>
#include <queue>
#include <unordered_map>
#include <unordered_set>
using namespace std;
void check(bool b,const char* m){if(!b)throw runtime_error(m);}
constexpr int n=5,N=1<<n;
using Perm=array<unsigned char,N>;
string labels="ABCDEFGHIJKLMNOPQRSTUVWXYZabcd";
vector<Perm> gen;
map<tuple<int,int,int>,char> key;
array<int,128> wires;
Perm id(){ Perm p; iota(p.begin(),p.end(),0);return p;}
Perm mul(const Perm& a,const Perm& b){ Perm c;for(int i=0;i<N;++i)c[i]=a[b[i]];return c;}
Perm prod(const string& s){ Perm x=id();for(auto c:s)x=mul(x,gen.at(labels.find(c)));return x; }
void init(){
    for(int t=0;t<n;++t)for(int a=0;a<n;++a)for(int b=a+1;b<n;++b)if(t!=a&&t!=b){
        Perm p=id();int mask=(1<<a)|(1<<b);
        for(int i=0;i<N;++i)if((i&mask)==mask)p[i]^=1<<t;
        char c=labels.at(gen.size());gen.push_back(p);
        key[{a,b,t}]=key[{b,a,t}]=c;wires[int(c)]=mask|(1<<t);
    }
}
string g(int a,int b,int c){return string(1,key.at({a,b,c}));}
string rev(string x){reverse(x.begin(),x.end());return x;}
string com(string x,string y){return x+y+rev(x)+rev(y);}
string canon(string a){
    string b=a;
    for(int r=0;r<2;++r){
        reverse(a.begin(),a.end());
        for(size_t j=0;j<a.size();++j){rotate(a.begin(),a.begin()+1,a.end());b=min(b,a);}
    }
    return b;
}
struct Hash{
    size_t operator()(const Perm& x)const{
        size_t k=0;
        for(auto c:x)k=(k*1000003)^c;
        return k;
    }
};
using Bucket=vector<string>;
unordered_map<string,int> cls;
vector<Bucket> words;
int mask(const string& w){int m=0;for(char c:w)m|=wires[int(c)];return m;}
void classes(){
    unordered_map<Perm,int,Hash> by;
    auto visit=[&](auto& visit,string a,Perm p)->void{
        int k=by.size();
        if(by.emplace(p,k).second)words.emplace_back();
        int i=by.at(p);cls[a]=i;words[i].push_back(a);
        if(a.size()<4)for(size_t j=0;j<gen.size();++j)if(a.empty()||labels[j]!=a.back())
            visit(visit,a+labels[j],mul(p,gen[j]));
    };
    visit(visit,"",id());
    for(Bucket& b:words)sort(b.begin(),b.end(),[](auto& a,auto& b){
        return a.size()==b.size()?a<b:a.size()<b.size();
    });
    cerr<<"dictionary "<<by.size()<<" words "<<cls.size()<<endl;
}
string red(string a){
    string b;
    for(char c:a){
        if(!b.empty()&&c==b.back())b.pop_back();else b+=c;
    }
    while(b.size()>=2&&b.front()==b.back())b=b.substr(1,b.size()-2);
    return canon(b);
}
struct Path{
    int prev,idx;
    string word,u;
};
int search(string w,int extra,int limit,int mode){
    int len=int(w.size())+extra;
    vector<Path> h;
    priority_queue<tuple<int,int,int>> open;
    unordered_set<string> seen;
    auto add=[&](string a,int prev,int idx,string u){
        a=red(a);
        if(!seen.insert(a).second)return;
        int now=h.size();
        open.emplace(-int(a.size()),-popcount(unsigned(mask(a))),-now);
        h.push_back({prev,idx,a,u});
    };
    add(w,-1,-1,"");
    int work=0,best=99;
    while(!open.empty()){
        int x=-get<2>(open.top());open.pop();
        string a=h[x].word;
        if(int(a.size())<best){best=a.size();cerr<<"best "<<a<<" after "<<work<<" states "<<h.size()<<endl;}
        if(!best||popcount(unsigned(mask(a)))<=4){
            cout<<"{\"width\":5,\"input\":\""<<w<<"\",\"seen\":"<<h.size()<<",\"work\":"<<work<<",\"witness\":[";
            vector<int> path;for(int t=x;t>=0;t=h[t].prev)path.push_back(t);
            reverse(path.begin(),path.end());
            for(int t:path){auto& p=h[t];if(t)cout<<",";cout<<"[\""<<p.word<<"\","<<p.idx<<",\""<<p.u<<"\"]";}
            cout<<"]}"<<endl;
            return 0;
        }
        if(int(h.size())>limit)break;
        ++work;
        for(int m=4;m>=1;--m)if(m<=int(a.size())){
            for(int j=0;j<int(a.size());++j){
                string prefix=a.substr(0,m),tail=a.substr(m);
                auto& b=words.at(cls.at(prefix));int p=mask(prefix);
                for(const string& u:b){
                    if(int(u.size()+tail.size())>len)break;
                    if(u==prefix)continue;
                    if((u.size()+m)%2&&(!mode||popcount(unsigned(mask(u)|p))>4))continue;
                    add(u+tail,x,10*j+m,u);
                }
                rotate(a.begin(),a.begin()+1,a.end());
            }
        }
        if(work%10000==0)cerr<<"work "<<work<<" queue "<<open.size()<<endl;
    }
    cerr<<"gave up "<<w<<" after "<<work<<" seen "<<h.size()<<endl;return 3;
}
int main(int argc,char** argv){
    init();int i=0,a=1,b=2,c=3,d=4;
    string C=g(i,c,d), X=g(a,b,c),Y=g(a,b,d);
    string U=com(g(i,a,d),g(b,d,c)), V=com(g(i,a,c),g(b,c,d));
    map<string,string> goals={{"nat",C+U+C+V+U},{"comm",com(C,X+U)},{"opp",com(g(i,c,a),X+U)},{"same",com(U,Y+V)}};
    if(argc!=5){for(auto [k,w]:goals)cerr<<k<<" "<<w<<endl;return 1;}
    string aim=argv[1];
    if(goals.contains(aim))aim=goals[aim];
    check(prod(aim)==id(),"wrong goal");classes();
    return search(aim,stoi(argv[2]),stoi(argv[3]),stoi(argv[4]));
}
