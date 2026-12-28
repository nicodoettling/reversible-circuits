// Incidence of two views on the essential wires and one exterior wire.
#include <cstdint>
#include <bit>
#include <array>
#include <iostream>
#include <vector>
#include <unordered_set>
#include <set>
#include <algorithm>
#include <numeric>
#include <stdexcept>
#include <string>
using namespace std;
struct Gate {
    int t,k;
    int mask() const { return (1<<t)|k; }
};
using Perm = array<uint8_t,256>;
struct H {
    size_t operator()(const Perm& v) const {
        uint64_t a=37;
        for(int i=0;i<256;i+=8)
            a=(a^bit_cast<uint64_t>(array<uint8_t,8>{
                  v[i],v[i+1],v[i+2],v[i+3],v[i+4],v[i+5],v[i+6],v[i+7]}))*0x9e3779b97f4a7c15ULL;
        return a;
    }
};
Perm compose(const Perm &x,const Perm &y) {
    Perm z;
    for(int i=0;i<256;++i) z[i]=x[y[i]];
    return z;
}
Perm action(Gate g) {
    Perm x;
    for(int i=0;i<256;++i) x[i]=i ^ (((i&g.k)==g.k)<<g.t);
    return x;
}
int support(Perm x) {
    int m=0;
    for(int i=0;i<256;++i) {
        m|=i^x[i];
        for(int j=1;j<256;j*=2) if((x[i]^x[i^j])!=j) m|=j;
    }
    return m;
}
struct UF {
    vector<int> par;
    UF(int n) : par(n) { iota(par.begin(),par.end(),0); }
    int root(int i) {while(i!=par[i]) i=par[i]=par[par[i]]; return i;}
    void link(int i,int j) {par[root(i)]=root(j);}
};
struct Layer {
    int u;
    vector<Gate> g;
    vector<Perm> p;
    unordered_set<Perm,H> pairs;
    void setup(int w) {
        if(!p.empty()) return;
        u=w;
        for(int t=0;t<u;++t) for(int a=0;a<u;++a) if(t!=a)
          for(int b=a+1;b<u;++b) if(t!=b) {
            g.push_back({t,(1<<a)|(1<<b)});
            p.push_back(action(g.back()));
          }
        for(const auto& x:p) for(const auto& y:p) pairs.insert(compose(x,y));
    }
    bool triple(const Perm& s) const {
        int mask=support(s);
        if(mask==0) return false;
        for(int i=0;i<int(g.size());++i) if((mask&g[i].mask())==g[i].mask())
            if(pairs.contains(compose(p[i],s))) return true;
        return false;
    }
};
Layer layers[9];
string code(const Gate& g) {
    string s(1,char('a'+g.t));
    for(int i=0;i<8;++i) if((g.k>>i)&1) s+=char('a'+i);
    return s;
}
void analyze(int u, Gate q, Gate c) {
    Perm orig=compose(action(q),action(c));
    int ess=support(orig);
    if(ess==0) return;
    if(ess!=((1<<u)-1)) throw logic_error("support");
    Layer &w=layers[u+1]; w.setup(u+1);
    if(w.triple(orig)) return;
    const int d=w.g.size();
    vector<bool> hubs(2*d);
    UF full(2*d), ext(2*d);
    int edges=0,outside=0;
    for(int i=0;i<d;++i) {
        Perm pc=compose(orig,w.p[i]);
        for(int j=0;j<d;++j) {
            if(!w.triple(compose(w.p[j],pc))) continue;
            full.link(i,d+j);
            ++edges;
            bool l=w.g[i].mask()>>u,r=w.g[j].mask()>>u;
            if(l || r) {
                ext.link(i,d+j); ++outside;
                if(!l) hubs[i]=true;
                if(!r) hubs[d+j]=true;
            }
        }
    }
    int h=0;
    set<int> fullclasses, extclasses;
    string ids;
    for(int i=0;i<2*d;++i) if(hubs[i]) {
        ++h;
        fullclasses.insert(full.root(i));
        extclasses.insert(ext.root(i));
        ids+=(i<d?"L":"R")+code(w.g[i%d])+"."+to_string(full.root(i))+"."+to_string(ext.root(i))+" ";
    }
    cout<<code(q)<<','<<code(c)<<','<<u<<','<<edges-outside<<','<<outside<<','<<h<<','
        <<fullclasses.size()<<','<<extclasses.size()<<','<<ids<<endl;
}
int main() {
    cout<<"Q,c,essential,internal_edges,external_edges,hubs,all_classes,external_classes,vertices"<<endl;
    for(int b:{3,4}) {
        Gate q{0,(1<<b)-2};
        set<array<int,3>> done;
        for(int t=0;t<b+3;++t) for(int j=0;j<b+3;++j) if(t!=j)
          for(int k=j+1;k<b+3;++k) if(k!=t) {
            Gate c{t,(1<<j)|(1<<k)};
            int mask=q.mask()|c.mask(), u=popcount((unsigned)mask);
            if(mask!=(1<<u)-1) continue;
            auto id=[b](int x) {return x==0 ? 0 : (x<b ? 1 : 2);};
            if(done.insert({id(t),id(j),id(k)}).second) analyze(u,q,c);
          }
    }
}
