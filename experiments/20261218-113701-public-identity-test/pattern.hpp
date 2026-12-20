#pragma once
#include "common.hpp"
// Each oriented encoding is a restricted-growth pattern on 12 positions.
// Sort old controls by local number. If both controls are new, count a factor 1/2.
struct Pattern:Gates {
    using Line=array<int,12>;
    struct Row {Line w,canon;int wires,both,id;};
    struct Fiber {vector<int> members;vector<u64> cum;vector<Line> autom;int active;u64 mass=0;};
    vector<Row> reps;
    vector<Fiber> blocks;
    vector<wide> cumulative;
    unordered_map<u64,int> loc;
    map<vector<int>,int> lookup;
    wide total=0;
    u64 fall(int n,int r)const{u64 x=1;for(int i=0;i<r;++i)x*=n-i;return x;}
    static u64 code(const Line& line){u64 w=0;for(int i:line)w=(w<<4)+i;return w;}

    // Canonicalize the algebraic normal forms of the changes to coordinates.
    // Order changed targets, then bucket read-only inputs by incidence.
    // All ties are enumerated. 'canon' maps canonical names to local names.
    struct Shape {vector<int> key;vector<Line> maps;};
    static Shape shape(const Line& w,int v){
        array<vector<int>,12> f;
        for(int i=0;i<v;++i)f[i]={1<<i};
        auto flip=[](auto& t,int b){
            auto it=find(t.begin(),t.end(),b);
            if(it==t.end())t.push_back(b);else t.erase(it);
        };
        for(int i=9;i>=0;i-=3){
            for(int u:f[w[i]])for(int e:f[w[i+1]])flip(f[w[i+2]],u|e);
        }
        Line p{};
        int used=0,dst=0;
        for(int i=0;i<v;++i){
            flip(f[i],1<<i);
            if(!f[i].empty()){
                p[dst++]=i;used|=1<<i;
                for(int m:f[i])used|=m;
            }
        }
        int a=__builtin_popcount(used);
        vector<int> others;
        for(int i=0;i<v;++i)if((used>>i&1)&&f[i].empty())others.push_back(i);
        Shape result;
        do{
            vector<pair<u64,int>> rank;
            for(int u:others){
                u64 cnt=0;
                for(int i=0;i<dst;++i){
                    cnt<<=12;
                    for(int m:f[p[i]])cnt+=(m>>u)&1;
                }
                rank.emplace_back(cnt,u);
            }
            sort(rank.begin(),rank.end());
            vector<pair<int,int>> ranges;
            for(int i=0;i<int(rank.size());++i){
                p[dst+i]=rank[i].second;
                if(i==0||rank[i].first!=rank[i-1].first)ranges.emplace_back(dst+i,dst+i+1);
                else ++ranges.back().second;
            }
            auto visit=[&](auto&& self,int r)->void{
                if(r<int(ranges.size())){
                    auto [l,h]=ranges[r];
                    do{ self(self,r+1); }while(next_permutation(p.begin()+l,p.begin()+h));return;
                }
                Line rename;
                for(int i=0;i<a;++i)rename[p[i]]=1<<i;
                vector<int> key{a,dst};
                for(int i=0;i<dst;++i){
                    const auto& terms=f[p[i]];
                    key.push_back(terms.size());
                    for(int m:terms){
                        int val=0;
                        while(m){val|=rename[__builtin_ctz(m)];m&=m-1;}
                        key.push_back(val);
                    }
                    sort(key.end()-terms.size(),key.end());
                }
                if(result.key.empty()||key<result.key){
                    result.key=key;result.maps.clear();
                }
                if(key==result.key)result.maps.push_back(p);
            };
            visit(visit,0);
        }while(next_permutation(p.begin(),p.begin()+dst));
        return result;
    }
    void enumerate(Line& w,int k,int v,int both){
        if(k<12){
            for(int i=0;i<=v&&i<n;++i)
              for(int j=i+1;j<=v+(i==v)&&j<n;++j){
                int r=max(v,j+1);
                for(int l=0;l<=r&&l<n;++l)if(l!=i&&l!=j){
                    w[k]=i;w[k+1]=j;w[k+2]=l;
                    enumerate(w,k+3,max(r,l+1),both+(i==v));
                }
              }
            return;
        }
        auto s=shape(w,v);
        auto [it,fresh]=lookup.emplace(s.key,blocks.size());
        int id=it->second, a=s.key[0],j=reps.size();
        if(fresh){
            blocks.emplace_back();
            auto& z=blocks.back();z.active=a;
            Line back{};
            for(int i=0;i<a;++i)back[s.maps.front()[i]]=i;
            for(auto& q:s.maps){
                Line aut{};
                for(int i=0;i<a;++i)aut[i]=back[q[i]];
                z.autom.push_back(aut);
            }
        }
        auto& z=blocks[id];
        assert(z.autom.size()==s.maps.size());
        z.members.push_back(j);
        z.mass+=fall(n-a,v-a)<<(4-both);
        z.cum.push_back(z.mass);
        reps.push_back({w,s.maps.front(),v,both,id});
        bool unique=loc.emplace(code(w),j).second;assert(unique);
    }
    explicit Pattern(int n):Gates(n){
        assert(n<=26);
        Line w{};enumerate(w,0,0,0);
        u64 count=0;
        for(auto& z:blocks){
            auto number=wide(z.mass)*z.autom.size();
            assert(number%16==0);
            auto words=wide(z.mass)*fall(n,z.active);
            assert(words%16==0);
            count+=words/16; total+=(words/16)*(number/16);
            cumulative.push_back(total);
        }
        assert(count==u64(d)*d*d*d);
    }
    const Row& normalize(const int* p,Line& names)const{
        int ren[40];fill_n(ren,n,-1);int v=0;
        Line w;
        for(int r=0;r<4;++r){
            Gate u=letter[p[r]];
            for(int j=0;j<3;++j){
                int x=u[j];
                if(ren[x]<0){names[v]=x;ren[x]=v++;}
                w[3*r+j]=ren[x];
            }
            if(w[3*r]>w[3*r+1])swap(w[3*r],w[3*r+1]);
        }
        return reps[loc.at(code(w))];
    }
    u64 size(const int* p)const{
        Line names;auto& z=blocks[normalize(p,names).id];
        return z.mass*z.autom.size()/16;
    }
    Quad draw(const Fiber& z,const Line& active,Rng& rng)const{
        int a=z.active;
        int idx=upper_bound(z.cum.begin(),z.cum.end(),rng.pick(z.mass))-z.cum.begin();
        auto& r=reps[z.members[idx]];auto& perm=z.autom[rng.pick(z.autom.size())];
        Line w;unsigned assigned=0,used=0;
        for(int j=0;j<a;++j){
            w[r.canon[j]]=active[perm[j]];assigned|=1u<<r.canon[j];used|=1u<<active[perm[j]];
        }
        if(a<r.wires)for(int j=0;j<r.wires;++j)if(!(assigned>>j&1)){
            int x;do{x=rng.pick(n);}while(used>>x&1);
            w[j]=x;used|=1u<<x;
        }
        Quad q;for(int j=0;j<4;++j)q[j]=g(w[r.w[3*j]],w[r.w[3*j+1]],w[r.w[3*j+2]]);
        return q;
    }
    vector<int> eight(Rng& rng)const{
        auto& z=blocks[upper_bound(cumulative.begin(),cumulative.end(),rng.big(total))-cumulative.begin()];
        Line names{};unsigned used=0;
        for(int j=0;j<z.active;++j){
            int x;do{x=rng.pick(n);}while(used>>x&1);
            names[j]=x;used|=1u<<x;
        }
        Quad q=draw(z,names,rng),r=draw(z,names,rng);
        vector<int> out(q.begin(),q.end());out.insert(out.end(),r.rbegin(),r.rend());return out;
    }
    void redraw(int* p,Rng& rng)const{
        Line names,active;const Row& row=normalize(p,names);
        auto& z=blocks[row.id];
        for(int i=0;i<z.active;++i)active[i]=names[row.canon[i]];
        Quad q=draw(z,active,rng);copy(q.begin(),q.end(),p);
    }
};
