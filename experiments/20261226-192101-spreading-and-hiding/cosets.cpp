// An upper bound by forced entries in a right coset table.
// Only equality of physical products is deduced from permutations.
// Abstract equalities are derived solely from sound relator scans.
#include <algorithm>
#include <array>
#include <cstdint>
#include <deque>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <stdexcept>
#include <tuple>
#include <vector>
using namespace std;
using P=array<int,32>;
using Word=vector<int>;
using Rel=vector<Word>;
using LL=long long;
constexpr int maxD=12;
void check(bool b, const char* m){ if(!b)throw runtime_error(m); }
int target(int t){return t/3;}
int freeBit(int t){int j=t%3;return j+(j>=target(t));}
P id(){P p;iota(p.begin(),p.end(),0);return p;}
P mul(P a,P b){P c;for(int i=0;i<32;++i)c[i]=a[b[i]];return c;}
P letter(int t){
    P a=id();int flip=1<<target(t), mask=15-flip-(1<<freeBit(t));
    for(int i=0;i<16;++i)if((i&mask)==mask)a[i]^=flip;
    return a;
}
vector<P> gen;
P product(const Word& a) {
    P q=id();
    for(int t:a)q=mul(q,gen.at(t));
    return q;
}
Word dihedral(Word a){
    auto r=a;
    for(int flip=0;flip<2;++flip){
        reverse(a.begin(),a.end());
        for(size_t j=0;j<a.size();++j){
            rotate(a.begin(),a.begin()+1,a.end());
            r=min(r,a);
        }
    }
    return r;
}
Rel make_rel(int d){
    set<Word> rel;
    map<P,vector<Word>> seen;
    auto visit=[&](auto& visit,Word& v,int l)->void{
        if(int(v.size())<l){
            for(int t=0;t<d;++t)if(v.empty()||v.back()!=t){
                v.push_back(t);visit(visit,v,l);v.pop_back();
            }
            return;
        }
        auto& f=seen[product(v)];
        for(auto& u:f) if(v.front()!=u.front()&&v.back()!=u.back()){
            Word w=v;w.insert(w.end(),u.rbegin(),u.rend());
            rel.insert(dihedral(w));
        }
        f.push_back(v);
    };
    for(int i=2;i<=4;++i){
        seen.clear();Word a;visit(visit,a,i);
    }
    Rel r(rel.begin(),rel.end());
    for(const Word& a:r)check(product(a)==id()&&a.size()%2==0&&a.size()<=8,"relator");
    sort(r.begin(),r.end(),[](auto& a,auto& b){
        return a.size()==b.size()?a<b:a.size()<b.size();
    });
    return r;
}
struct Table{
    using Row=array<int,maxD>;
    vector<Row> t;
    vector<int> p;
    deque<pair<int,int>> q;
    int d,cap;
    LL links=0, drops=0, scans=0, defs=0;
    Table(int d,int cap):d(d),cap(cap){
        newrow(); // dummy name 0
        newrow(); // initial coset 1
    }
    int newrow(){
        int v=p.size();
        if(v>cap)throw runtime_error("name cap reached");
        t.emplace_back();t.back().fill(0);
        p.push_back(v);
        return v;
    }
    int root(int i){
        int j=i;while(j!=p[j])j=p[j];
        while(i!=j){int k=p[i];p[i]=j;i=k;}return j;
    }
    int go(int i,int g){int a=t[i][g];return a?root(a):0;}
    void rawset(int i,int g,int j){
        check(i>0&&j>0,"invalid coset");
        int a=go(i,g);
        if(!a){t[i][g]=j;++links;}
        else if(a!=j)q.emplace_back(a,j);
    }
    void merge(){
        while(!q.empty()){
            auto [u,v]=q.front();q.pop_front();
            int a=root(u),b=root(v);if(a==b)continue;
            if(a>b)swap(a,b);
            p[b]=a;++drops;
            for(int g=0;g<d;++g)if(t[b][g])rawset(a,g,root(t[b][g]));
        }
    }
    void edge(int i,int g,int j){
        rawset(i,g,j);rawset(j,g,i);merge();
    }
    void identify(int i,int j){if(i!=j){q.emplace_back(i,j);merge();}}
    void scan(int x,const Word& w,bool fill){
        ++scans;
        int i=0,j=int(w.size()),a=x,b=x;
        for(;i<j;++i){
            int c=go(a,w[i]);if(!c)break;a=c;
        }
        if(i==j){identify(a,b);return;}
        while(j>i+1){
            int c=go(b,w[j-1]);if(!c)break;b=c;--j;
        }
        if(!fill&&i+1<j)return;
        for(;i+1<j;++i){
            int y=newrow();edge(a,w[i],y);++defs;a=y;
        }
        edge(a,w[i],b);
    }
    void verify(const Rel& r,int k){
        check(root(1)==1,"initial");
        for(int g=0;g<k;++g)check(go(1,g)==1,"root loop");
        for(int i=1;i<int(p.size());++i) if(i==p[i]){
            for(int g=0;g<d;++g)check(go(i,g)&&go(go(i,g),g)==i,"involution");
            for(auto& w:r){
                int a=i;for(int g:w)a=go(a,g);
                check(a==i,"relation consistency");
            }
        }
    }
    void compute(const Rel& r,int k,int mode){
        for(int g=0;g<k;++g)edge(1,g,1);
        // HLT enumeration with a lookahead on all relators in each row.
        for(int i=1;i<int(p.size());++i){
            if(i!=p[i])continue;
            if(mode)for(auto& w:r){scan(i,w,false);if(i!=p[i])break;}
            for(auto& w:r){if(i!=p[i])break;scan(i,w,true);}
            for(int g=0;g<d&&i==p[i];++g)if(!go(i,g)){
                int y=newrow();edge(i,g,y);++defs;
            }
            if(i%10000==0)cerr<<"row "<<i<<" names "<<defs<<" merged "<<drops<<endl;
        }
        verify(r,k);
    }
};
#ifndef REUSE_TABLE
int main(int argc,char** argv){
    if(argc!=7){cerr<<"order first last subgroup_size_for_first lookahead name_cap\n";return 1;}
    string order=argv[1];
    check(set<char>(order.begin(),order.end()).size()==12&&order.size()==12,"ordering");
    for(char c:order){
        int j=c<='9'?c-'0':c-'a'+10;
        check(j>=0&&j<12,"label");
        gen.push_back(letter(j));check(mul(gen.back(),gen.back())==id(),"involution");
    }
    int first=stoi(argv[2]),last=stoi(argv[3]),k=stoi(argv[4]),mode=stoi(argv[5]),cap=stoi(argv[6]);
    check(first>0&&first<=last&&last<=12&&0<=k&&k<first,"args");
    for(int d=first;d<=last;++d){
        auto r=make_rel(d);array<int,5> counts={};
        for(auto& w:r)++counts[w.size()/2];
        cerr<<"d "<<d<<" k "<<k<<" rel "<<counts[2]<<" "<<counts[3]<<" "<<counts[4]<<endl;
        Table t(d,cap);
        try{t.compute(r,k,mode);}
        catch(exception& e){
            cerr<<e.what()<<" names "<<t.defs+1<<" merged "<<t.drops<<endl;return 3;
        }
        cout<<"{\"order\":\""<<order<<"\",\"mode\":"<<mode<<",\"d\":"<<d<<",\"k\":"<<k
            <<",\"relators\":["<<counts[2]<<","<<counts[3]<<","<<counts[4]<<"],\"names\":"<<t.defs+1
            <<",\"merged\":"<<t.drops<<",\"bound\":"<<t.defs+1-t.drops<<",\"scans\":"<<t.scans<<"}"<<endl;
        k=d;
    }
}
#endif
