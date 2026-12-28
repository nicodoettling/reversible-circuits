// A search for positive certificates. The separate replay verifies transformations.
// Gate numbers in paths use the fixed 9-wire table, even on smaller supports.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <stdexcept>
#include <unordered_map>
#include <vector>
#include <sstream>
using namespace std;
#ifdef NINE
using P=unsigned __int128;
ostream& operator<<(ostream& o,P x){
    if(x>=10)o<<(x/10);
    return o<<int(x%10);
}
struct DictHash{
    size_t operator()(P x) const {
        return uint64_t(x)^(uint64_t(x>>64)*0x9E3779B97F4A7C15ULL);
    }
};
#else
using P=uint64_t;
using DictHash=std::hash<P>;
#endif
struct G{int a,b,t;};
using W=vector<G>;
using Code=array<int,10>;
constexpr int maxwidth=9;
G gate[256];
int gid[10][10][10];
bool ok[256][256];
int n;
void check(bool b,const char* s){if(!b)throw runtime_error(s);}
void setup(){
    int k=0;
    for(int t=0;t<maxwidth;++t)for(int a=0;a<maxwidth;++a)for(int b=a+1;b<maxwidth;++b)if(t!=a&&t!=b){
        gid[a][b][t]=gid[b][a][t]=++k;gate[k]={a,b,t};
    }
    for(int j=1;j<=k;++j)for(int h=1;h<=k;++h){
        auto x=gate[j],y=gate[h];
        ok[j][h]=x.t!=y.a&&x.t!=y.b&&x.a!=y.t&&x.b!=y.t;
    }
}
int len(P x){
#ifdef NINE
    if(x>>64)return 8+(bit_width(uint64_t(x>>64))+7)/8;
#endif
    return (bit_width(uint64_t(x))+7)/8;
}
int at(P x,int j){return (x>>(8*j))&255;}
P mask(int j){return j>=int(sizeof(P))?~P(0):((P(1)<<(8*j))-1);}
P rev(P x){P y=0;while(x){y=(y<<8)+(x&255);x>>=8;}return y;}
P encode(const W& w,int l,int r){
    P v=0;
    for(int i=r-1;i>=l;--i){
        auto [a,b,t]=w[i];v=v*256+gid[a][b][t];
    }
    return v;
}
P canon(P x,Code& decode,int& used,int pattern=0){
    Code forward;forward.fill(-1);used=0;
    auto assign=[&](int a){
        if(forward[a]<0){forward[a]=used;decode[used++]=a;}return forward[a];
    };
    P y=0;
    for(int l=0;x;++l,x>>=8){
        auto [a,b,t]=gate[x&255];if((pattern>>l)&1)swap(a,b);
        int u=assign(t),v=assign(a),s=assign(b);
        y|=P(gid[v][s][u])<<(8*l);
    }
    return y;
}
P relabel(P x,const Code& z){
    P t=0;
    for(int i=0;x;++i,x>>=8){
        auto [a,b,c]=gate[x&255];
        t|=P(gid[z[a]][z[b]][z[c]])<<(8*i);
    }
    return t;
}
struct Rule{P v;int need;};
unordered_map<P,vector<Rule>,DictHash> rules;
void make(const W& w,int length,int cut,int width){
    P u=encode(w,0,cut),v=rev(encode(w,cut,length));
    for(int code=0;code<(1<<cut);++code){
        Code dec,inv;int reach=0;
        P x=canon(u,dec,reach,code);
        inv.fill(-1);
        for(int j=0;j<reach;++j)inv[dec[j]]=j;
        for(int j=0;j<width;++j)if(inv[j]<0)inv[j]=reach++;
        P y=relabel(v,inv);
        auto& b=rules[x];
        bool hit=false;
        for(auto& q:b)if(q.v==y){hit=true;break;}
        if(!hit)b.push_back({y,reach});
    }
}
void register_rel(W a,int width){
    int m=a.size();check(m<=8&&m>=6,"size");
    for(int op=0;op<2;++op){
        reverse(a.begin(),a.end());
        for(int j=0;j<m;++j){
            rotate(a.begin(),a.begin()+1,a.end());
#ifdef SINGLE
            for(int cut=1;cut<=m-1;++cut)make(a,m,cut,width);
#else
            for(int cut=2;cut<=m-2;++cut)make(a,m,cut,width);
#endif
        }
    }
}
P normal(P x){ // cancel any commuting pairs, leave swaps as explicit edges
    int j=0;
    while(j<len(x)){
        int u=at(x,j);
        for(int k=j-1;k>=0;--k){
            int v=at(x,k);
            if(u==v){
                P a=x&mask(k),b=(x&mask(j))>>(8*(k+1)),c=x>>(8*(j+1));
                x=a+(b<<(8*k))+(c<<(8*(j-1)));
                j=-1;break;
            }
            if(!ok[u][v])break;
        }
        ++j;
    }
    return x;
}
struct Node{P x,via;int prev;};
struct Frontier{
    unordered_map<P,int,DictHash> pos;
    vector<Node> nodes;
    size_t read=0;
    void start(P x){pos.clear();nodes.clear();read=0;push(x,x,-1);}
    int push(P x,P via,int prev){
        int k=nodes.size();
        if(!pos.emplace(x,k).second)return -1;
        nodes.push_back({x,via,prev});return k;
    }
    vector<P> path(int j){
        vector<P> l;
        while(j>=0){
            auto a=nodes[j];l.push_back(a.x);
            if(a.via!=a.x)l.push_back(a.via);
            j=a.prev;
        }
        return l;
    }
};
Frontier sides[2];
int meeting[2],usedWidth,capLength;
#ifdef NINE
int targetMask=0;
#endif
long long visits=0;
bool expand(int s,int j){
    P x=sides[s].nodes[j].x;
    auto step=[&](P v){
#ifdef NINE
        if(targetMask)for(P e=v;e;e>>=8)if(!(targetMask>>gate[e&255].t&1))return false;
#endif
        P y=normal(v);int z=sides[s].push(y,v,j);
        if(z<0)return false;
        auto it=sides[1-s].pos.find(y);
        if(it==sides[1-s].pos.end())return false;
        meeting[s]=z;meeting[1-s]=it->second;return true;
    };
    int l=len(x);
    for(int j=0;j<l-1;++j){
        int a=at(x,j),b=at(x,j+1);
        if(ok[a][b]){
            P y=P(a^b);
            if(step(x^(y<<(8*j))^(y<<(8*j+8))))return true;
        }
    }
#ifdef SINGLE
    for(int c=min(7,l);c>=1;--c)for(int j=0;j<=l-c;++j){
#else
    for(int c=min(6,l);c>=2;--c)for(int j=0;j<=l-c;++j){
#endif
        P u=x>>(8*j)&mask(c);Code dec;int top;
        P key=canon(u,dec,top);auto it=rules.find(key);
        if(it==rules.end())continue;
        int taken=0;for(int k=0;k<top;++k)taken|=1<<dec[k];
        P h=x&mask(j),t=x>>(8*(j+c));
        for(auto [v,width]:it->second){
            if(width>usedWidth||l-c+len(v)>capLength)continue;
            auto run=[&](auto& run,int k,int forbidden)->bool{
                if(k==width){
                    P z=relabel(v,dec);
                    return step(h+(z<<(8*j))+(t<<(8*(j+len(v)))));
                }
                for(int r=0;r<usedWidth;++r)if(!(forbidden>>r&1)){
                    dec[k]=r;
                    if(run(run,k+1,forbidden|(1<<r)))return true;
                }
                return false;
            };
            if(run(run,top,taken))return true;
        }
    }
    return false;
}
vector<P> solve(P a,P b,int limit,int width,int slots){
    capLength=slots;usedWidth=width;
    if(a==b)return {a};
    sides[0].start(a);sides[1].start(b);
    while(int(sides[0].nodes.size()+sides[1].nodes.size())<limit){
        size_t used[2];
        for(int j=0;j<2;++j)used[j]=sides[j].nodes.size()-sides[j].read;
        if(!used[0]&&!used[1])break;
        int s=!used[0]?1:!used[1]?0:used[0]<=used[1]?0:1;
        ++visits;
        if(expand(s,sides[s].read++)){
            auto l=sides[0].path(meeting[0]),r=sides[1].path(meeting[1]);
            reverse(l.begin(),l.end());l.insert(l.end(),r.begin()+1,r.end());return l;
        }
    }
    return {};
}

vector<int> get_ints(const string& s){
    vector<int> out;int x=-1;
    for(char c:s){
        if('0'<=c&&c<='9'){x=max(x,0)*10+c-'0';}
        else if(x>=0){out.push_back(x);x=-1;}
    }
    if(x>=0)out.push_back(x);
    return out;
}
#ifndef NINE
int main(int argc,char** argv){
    if(argc!=8){cerr<<"file first last step limit max-extra width-floor\n";return 1;}
    setup();string path=argv[1];ifstream in(path);check(in.is_open(),"input");
    int first=stoi(argv[2]),last=stoi(argv[3]),stride=stoi(argv[4]),limit=stoi(argv[5]);
    int extra=stoi(argv[6]),floor_w=stoi(argv[7]);
    string line;int id=0,work=0,hard=0,good=0;
    while(getline(in,line)){
        if(line.find("remaining\"")!=9)continue;
        auto v=get_ints(line);int m=v[0],w=v[1];check(int(v.size())==2+3*m,"parse");
        W a;for(int j=0;j<m;++j)a.push_back({v[2+3*j],v[3+3*j],v[4+3*j]});
        if(m<=8){register_rel(a,w);continue;}
        ++id;
        if(id==1){int count=0;for(auto& x:rules)count+=x.second.size();cerr<<"keys "<<rules.size()<<" rules "<<count<<endl;}
        if(id>last)break;
        if(id<first||(id-first)%stride)continue;
        if(w>maxwidth){cerr<<"too wide "<<id<<" "<<w<<endl;continue;}
        for(int cut=0;cut<5;++cut){
            ++work;
            P u=encode(a,0,5),v=rev(encode(a,5,10));
            rotate(a.begin(),a.begin()+1,a.end());
            auto p=solve(u,v,min(1000,limit),max(w,floor_w),5);
            if(p.empty()){
                ++hard;
                if(extra>=2)p=solve(u,v,limit,max(w,floor_w),7);
            }
            if(!p.empty())++good;
            cout<<id<<" "<<cut<<" "<<w;
            for(P x:p)cout<<" "<<x;
            cout<<"\n";
        }
        if(work%500==0)cerr<<"goal "<<id<<" count "<<work<<" nontrivial "<<hard<<" proved "<<good<<" visits "<<visits<<endl;
    }
    cerr<<"total "<<work<<" nontrivial "<<hard<<" proved "<<good<<" visits "<<visits<<endl;
}
#endif
