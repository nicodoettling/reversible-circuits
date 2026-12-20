#pragma once
#include <bits/stdc++.h>
using namespace std;
using u64=uint64_t;
using wide=__uint128_t;
using Quad=array<int,4>;
string decimal(wide x){return x>=10?decimal(x/10)+char('0'+x%10):string(1,'0'+x);}
struct Rng {
    mt19937_64 mt;
    explicit Rng(u64 seed):mt(seed){}
    // Uniform integers from independent uniform 64-bit draws. Reject a short residue.
    inline u64 pick(u64 d){
        wide p=wide(mt())*d;
        if(u64(p)<d) while(u64(p)<(-d)%d) p=wide(mt())*d;
        return p>>64;
    }
    wide big(wide d){
        if(d<=numeric_limits<u64>::max())return pick(u64(d));
        wide p;
        do{p=wide(mt())<<64; p|=mt();}while(p<(-d)%d);
        return p%d;
    }
};
using Gate=array<int,3>;
struct Gates {
    int n,d;
    vector<Gate> letter;
    int tab[40][40][40]={};
    Gates(int n):n(n){
        assert(3<=n&&n<=40);
        for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)for(int k=0;k<n;++k)if(k!=i&&k!=j){
            tab[i][j][k]=tab[j][i][k]=letter.size();
            letter.push_back({i,j,k});
        }
        d=letter.size();
    }
    int g(int i,int j,int k)const{ assert(i!=j&&i!=k&&j!=k);return tab[i][j][k]; }
    u64 eval(const int* w,int len,u64 x)const{
        for(int i=len;i-->0;){auto [a,b,c]=letter[w[i]]; x^=(((x>>a)&(x>>b))&1)<<c;}
        return x;
    }
    void verify(const vector<int>& x,const vector<int>& y)const{
        // Word checks at all states for small n. For larger n check deterministic inputs in addition to the local proof.
        for(int i=0;i<(n<=10?1<<n:16);++i){
            u64 a=(n<=10?u64(i):u64(i)*11400714819323198485ull) & ((1ull<<n)-1);
            assert(eval(x.data(),x.size(),a)==eval(y.data(),y.size(),a));
        }
    }
};
struct Dense:Gates {
    int dd;
    vector<int> group;
    vector<Quad> table;
    vector<int> offset;
    vector<u64> cum;
    wide total;
    explicit Dense(int n):Gates(n){
        assert(n<=5); dd=d*d*d*d;
        // A 4-word is grouped by its literal action on every assignment.
        unordered_map<string,int> where;
        vector<int> count;
        for(int p=0;p<dd;++p){
            Quad q=decode(p);
            string s;
            for(int x=0;x<(1<<n);++x)s+=char(eval(q.data(),4,x));
            auto [it,fresh]=where.emplace(s,where.size());
            if(fresh) count.push_back(0);
            group.push_back(it->second);
            ++count[it->second];
        }
        offset.push_back(0);total=0;
        for(int v:count){offset.push_back(offset.back()+v);total+=u64(v)*v;cum.push_back(total);}
        auto idx=offset;table.resize(dd);
        for(int p=0;p<dd;++p)table[idx[group[p]]++]=decode(p);
    }
    inline int encode(const int* p)const{return ((p[0]*d+p[1])*d+p[2])*d+p[3];}
    Quad decode(int p)const{Quad q;for(int i=3;i>=0;--i){q[i]=p%d;p/=d;}return q;}
    int size(const int* q)const{int j=group[encode(q)];return offset[j+1]-offset[j];}
    vector<int> eight(Rng& rnd)const{
        int j=upper_bound(cum.begin(),cum.end(),rnd.pick(total))-cum.begin();
        int a=offset[j],len=offset[j+1]-a;
        auto& u=table[a+rnd.pick(len)];auto& v=table[a+rnd.pick(len)];
        vector<int> h(u.begin(),u.end());h.insert(h.end(),v.rbegin(),v.rend());return h;
    }
    inline void redraw(int* p,Rng& rnd)const{
        int j=group[encode(p)],a=offset[j];
        Quad w=table[a+rnd.pick(offset[j+1]-a)];
        memcpy(p,w.data(),sizeof(Quad));
    }
};
