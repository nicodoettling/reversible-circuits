// Two overlapping shared triples. All short products are permutations restricted
// to the invariant set of states of Hamming weight >= 2. Words act rightmost first.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <tuple>
#include <unordered_map>
#include <vector>
#include <stdexcept>
using namespace std;
using P=uint64_t;
using Index=uint32_t;
using LL=long long;
constexpr int MAXG=12, MAXD=6673, MAXS=24, states=11;
int n,d,N,S,D;
array<int,16> ids;
vector<int> active;
vector<P> gate,rename_wire,rename_back,prod4;
map<P,int> triple;
unordered_map<P,int> label;
int trans4[MAXS][MAXD],letter_id[MAXS][MAXG];
vector<vector<pair<int,int>>> choices;
vector<int> canonical;
vector<int> count4;
vector<array<int,MAXG>> second;
void require(bool cond,const char* msg) { if(!cond) throw runtime_error(msg); }
int at(P p,int i) {return (p>>(4*i))&15;}
template<class Fn> P perm(Fn op) {
    P v=0;
    for(int i=0;i<N;++i) v|=P(op(i))<<(4*i);
    return v;
}
P compose(P x,P y) { return perm([&](int i){return at(x,at(y,i));}); }
P rename(P x,int i) {return compose(rename_wire[i],compose(x,rename_back[i]));}
P identity() {return perm([](int i){return i;});}
void setup() {
    require(n==3 || n==4,"width");
    for(int i=0;i<(1<<n);++i) if(popcount(unsigned(i))>=2) {
        ids[i]=active.size(); active.push_back(i);
    }
    N=active.size();
    for(int t=0;t<n;++t) for(int a=0;a<n;++a) if(t!=a)
      for(int b=a+1;b<n;++b) if(t!=b) {
        int ctrl=(1<<a)|(1<<b);
        gate.push_back(perm([&](int i) {
            int x=active[i];
            return ids[x^(((x&ctrl)==ctrl)<<t)];
        }));
      }
    d=gate.size();
    vector<int> p(n);
    iota(p.begin(),p.end(),0);
    do {
        auto z=perm([&](int i) {
            int v=0;
            for(int j=0;j<n;++j) if(active[i]&(1<<j)) v|=1<<p[j];
            return ids[v];
        });
        rename_wire.push_back(z);
        P inv=0; for(int i=0;i<N;++i) inv|=P(i)<<(4*at(z,i));
        rename_back.push_back(inv);
    } while(next_permutation(p.begin(),p.end()));
    S=rename_wire.size();
    for(auto x:gate) for(auto y:gate) for(auto z:gate)
        ++triple[compose(x,compose(y,z))];
    map<P,vector<pair<int,int>>> inc;
    for(int i=0;i<d;++i) for(auto [b,m]:triple) inc[compose(gate[i],b)].emplace_back(i,m);
    for(auto& [x,list]:inc) {
        label.emplace(x,prod4.size());
        prod4.push_back(x); choices.push_back(list);
        int c=0;
        for(auto [i,m]:list) c+=m;
        count4.push_back(c);
    }
    D=prod4.size(); require(D<=MAXD,"width D");
    for(int s=0;s<S;++s) {
        for(int i=0;i<D;++i) trans4[s][i]=label.at(rename(prod4[i],s));
        for(int j=0;j<d;++j) {
            int a=find(gate.begin(),gate.end(),rename(gate[j],s))-gate.begin();
            require(a<d,"bad relabeling");
            letter_id[s][j]=a;
        }
    }
    for(int i=0;i<D;++i) {
        bool least=true;
        for(int s=0;s<S;++s) if(trans4[s][i]<i) least=false;
        if(least) canonical.push_back(i);
    }
    cerr<<"width="<<n<<" first_products="<<D<<" representatives="<<canonical.size()<<endl;
}
struct Record {
    P total;
    Index row;
    bool operator<(const Record& t) const {
        return total<t.total || (total==t.total && row<t.row);
    }
};
Index encode(int i,int j,int c) { return (i*D+j)*d+c; }
void generate(const string& path) {
    vector<Record> a;
    a.reserve(canonical.size()*D*d);
    vector<P> end;
    for(auto y:prod4) for(auto z:gate) end.push_back(compose(y,z));
    for(auto i:canonical) for(int j=0;j<D;++j) for(int c=0;c<d;++c) {
        P tot=compose(prod4[i],end[j*d+c]);
        P x=tot; int r=0;
        for(int s=1;s<S;++s) {
            P k=rename(tot,s);
            if(k<x) {x=k; r=s;}
        }
        a.push_back({x,encode(trans4[r][i],trans4[r][j],letter_id[r][c])});
    }
    cerr<<"sorting "<<a.size()<<" orbit seeds"<<endl;
    sort(a.begin(),a.end());
    FILE* f=fopen(path.c_str(),"wb"); require(f,"open output");
    size_t i=0;
    LL rows=0;
    while(i<a.size()) {
        size_t j=i+1;
        while(j<a.size() && a[j].total==a[i].total) ++j;
        uint32_t len=j-i;
        require(fwrite(&a[i].total,sizeof(P),1,f)==1,"write");
        require(fwrite(&len,sizeof(len),1,f)==1,"write");
        for(size_t t=i;t<j;++t) require(fwrite(&a[t].row,sizeof(Index),1,f)==1,"write");
        ++rows;i=j;
    }
    require(!fclose(f),"close");
    cerr<<"distinct products up to wire names "<<rows<<endl;
}
struct Edge { int l,r,m; };
struct Component {
    vector<Edge> e;
    vector<int> deg;
    int nl=0,nr=0, weight=0;
    P total;
    int ordinal;
    int size() const { return nl+nr; }
};
struct UF {
    vector<int> p;
    int add() {int i=p.size(); p.push_back(i); return i;}
    int root(int i) {while(p[i]!=i) {p[i]=p[p[i]]; i=p[i];}return i;}
    void link(int i,int j) {p[root(i)]=root(j);}
};
struct Stats {
    LL products=0, words=0, left=0, right=0, edges=0, components=0, nontriv=0;
    LL singleton=0,mult=0, sum_sq=0;
    int max_v=0,max_e=0,max_w=0,max_c=0;
    map<int,array<LL,4>> hist;
    map<int,pair<P,int>> largest;
    void print() {
        cout<<"{\"width\":"<<n<<",\"products\":"<<products<<",\"words\":"<<words
        <<",\"left\":"<<left<<",\"right\":"<<right<<",\"edges\":"<<edges
        <<",\"components\":"<<components<<",\"nontrivial\":"<<nontriv
        <<",\"singleton_words\":"<<singleton<<",\"multi_component_products\":"<<mult
        <<",\"max_components_at_product\":"<<max_c<<",\"max_vertices\":"<<max_v
        <<",\"max_edges\":"<<max_e<<",\"max_words\":"<<max_w
        <<",\"seed_sum_squares\":"<<sum_sq<<"}"<<endl;
        for(auto [k,v]:hist) {
            cout<<"{\"width\":"<<n<<",\"vertex_floor\":"<<(1<<k)<<",\"classes\":"<<v[0]<<",\"mass\":"<<v[1]
            <<",\"representative_classes\":"<<v[2]<<",\"representative_edges\":"<<v[3]<<"}"<<endl;
        }
        for(auto it=largest.rbegin();it!=largest.rend();++it) {
            auto [s,info]=*it;
            cerr<<"v="<<s<<" P="<<info.first<<" component="<<info.second<<'\n';
        }
    }
    void visit(const Component& c,int orbit) {
        auto length=c.size();
        max_v=max(max_v,length); max_e=max(max_e,int(c.e.size())); max_w=max(max_w,c.weight);
        edges+=c.e.size()*orbit;
        words+=c.weight*orbit; components+=orbit;
        if(c.weight==1) singleton+=orbit;
        if(c.nl>1 && c.nr>1) nontriv+=orbit;
        left+=c.nl*orbit;right+=c.nr*orbit;
        sum_sq+=LL(length)*length;
        auto& bin=hist[bit_width(unsigned(length))-1];
        bin[0]+=orbit;bin[1]+=c.weight*orbit;++bin[2];bin[3]+=c.e.size();
        if(largest.size()<5 || length>largest.begin()->first) {
            largest[length]={c.total,c.ordinal};
            if(largest.size()>5) largest.erase(largest.begin());
        }
    }
};
Stats stats;
#ifdef CERTIFICATE
#include "certificate.hpp"
#else
void analyze(const Component&,int) {}
#endif
#ifdef AUGMENT
#include "augmented.hpp"
#endif
#ifdef FULL_BENCH
#include "all_starts.hpp"
#endif
void product(P x,vector<Index>& rows) {
    int stab=1;
    auto k=rows.size();
    for(int t=1;t<S;++t) if(rename(x,t)==x) {
        ++stab;
        for(size_t i=0;i<k;++i) {
            int z=rows[i];
            rows.push_back(encode(trans4[t][z/d/D],trans4[t][z/d%D],letter_id[t][z%d]));
        }
    }
    sort(rows.begin(),rows.end());
    rows.erase(unique(rows.begin(),rows.end()),rows.end());
    int orbit=S/stab;
    int l=rows.size();
    UF uf; for(int i=0;i<l;++i) uf.add();
    unordered_map<int,int> idx;
    vector<Edge> block;
    for(int i=0;i<l;++i) {
        int z=rows[i], a=z/d/D, b=z/d%D, c=z%d;
        require(compose(prod4[a],compose(prod4[b],gate[c]))==x,"total");
        for(auto [y,m2]:choices[b]) {
            int e=label.at(compose(gate[y],compose(prod4[b],gate[c])));
            for(auto [f,m1]:choices[a]) {
                int id=f*D+e;
                if(!idx.contains(id)) idx.emplace(id,uf.add());
                int r=idx.at(id);
                block.push_back({i,r,m1*m2});
                uf.link(i,r);
            }
        }
    }
    vector<int> ids(uf.p.size(),-1),group(uf.p.size(),-1),local(uf.p.size());
    vector<Component> parts;
    for(size_t i=0;i<uf.p.size();++i) {
        int h=uf.root(i);
        if(ids[h]==-1) {
            int id=parts.size();ids[h]=id; parts.emplace_back();parts.back().total=x;parts.back().ordinal=id;
        }
        group[i]=ids[h];
        auto& t=parts[group[i]];
        local[i]=t.deg.size();
        t.deg.push_back(0);
        if(int(i)<l) ++t.nl;else ++t.nr;
    }
    for(auto [i,j,m]:block) {
        auto& part=parts[group[i]];
        part.e.push_back({local[i],local[j],m});
        part.deg[local[i]]+=m;part.deg[local[j]]+=m;
        part.weight+=m;
    }
    stats.products+=orbit; stats.max_c=max(stats.max_c,int(parts.size()));
    if(parts.size()>1) stats.mult+=orbit;
#ifdef FULL_BENCH
    measure_full(x,rows,group,parts,orbit);
#endif
#ifdef AUGMENT
    compute_augmented(x,rows,group,local,parts,orbit);
#endif
    for(auto& c:parts) {
        stats.visit(c,orbit);
#ifndef AUGMENT
        analyze(c,orbit);
#endif
    }
}
#ifndef TEST_TWO
int main(int argc,char** argv) {
    if(argc<4) return 2;
    n=stoi(argv[1]);setup();
    string mode=argv[2],path=argv[3];
    if(mode=="generate") {generate(path);return 0;}
    FILE* f=fopen(path.c_str(),"rb");require(f,"read");
    P x;int z=0;
    while(fread(&x,sizeof(x),1,f)==1) {
        uint32_t len;
        require(fread(&len,sizeof(len),1,f)==1,"header");
        vector<Index> rows(len);
        require(fread(rows.data(),sizeof(Index),len,f)==len,"index");
        product(x,rows);++z;
        if(z%100000==0) cerr<<z<<" products, "<<stats.words<<" words"<<endl;
    }
    require(feof(f) && !fclose(f),"end");
    stats.print();
#ifdef FULL_BENCH
    finish_full();
#endif
    LL words=1,keys=D*D*d;
    for(int i=0;i<9;++i) words*=d;
    require(stats.words==words && stats.left==keys && stats.right==keys,"bad total");
#ifdef AUGMENT
    finish_augmented();
#endif
#ifdef CERTIFICATE
    finish();
#endif
}
#endif
