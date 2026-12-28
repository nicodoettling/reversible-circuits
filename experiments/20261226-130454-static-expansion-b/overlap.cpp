// Two overlapping nine-letter subproblems of a thirteen-letter word.
// Product order, four-gate table and certificate machinery shared with two.cpp.
#define TEST_TWO
#define CERTIFICATE
#include "two.cpp"
#include <chrono>
P inverse_perm(P x) {
    P y=0;
    for(int i=0;i<N;++i)y|=P(i)<<(4*at(x,i));
    return y;
}
int key_id(unordered_map<P,int>& m,UF& uf,P x) {
    auto it=m.find(x);
    if(it!=m.end()) return it->second;
    int i=uf.add();m.emplace(x,i);return i;
}
int copy_name(unordered_map<int,int>& m,UF& uf,int key) {
    auto it=m.find(key);
    if(it!=m.end()) return it->second;
    int i=uf.add();m.emplace(key,i);return i;
}
struct Mid { int a2,a3,d2,e2,weight; };
struct Join { int p,s,wt; };
unordered_map<P,vector<Mid>> middle;
vector<vector<pair<int,int>>> end_letters;
vector<P> inv4;
void make_middle() {
    for(P v:prod4) {
        inv4.push_back(inverse_perm(v));
        auto& table=end_letters.emplace_back();
        for(int i=0;i<d;++i) {
            auto it=triple.find(compose(v,gate[i]));
            if(it!=triple.end())table.emplace_back(i,it->second);
        }
    }
    LL count=0;
    for(int a2=0;a2<d;++a2)for(auto [b,m]:triple)for(int a3=0;a3<d;++a3) {
        int d2=label.at(compose(gate[a2],b));
        int e2=label.at(compose(b,gate[a3]));
        middle[compose(prod4[d2],gate[a3])].push_back({a2,a3,d2,e2,m});
        count+=m;
    }
    require(count==LL(d)*d*d*d*d,"middle size");
}
P code(int letter,int u,int v,int z) {
    return ((P(letter)*D+u)*D+v)*D+z;
}
void fixed_thirteen(P target,bool do_cert) {
    UF pref,suff,joint;
    unordered_map<P,int> pc,sc;
    vector<Join> splits;
    LL words=0, left_names=0, right_names=0, edges=0, hits=0, cells=0;
    for(int d1=0;d1<D;++d1) {
        P after=compose(inv4[d1],target);
        for(int e3=0;e3<D;++e3) {
            auto it=middle.find(compose(after,inv4[e3]));
            if(it==middle.end()) continue;
            ++hits;
            int by_a2[MAXG],by_a3[MAXG];
            fill(by_a2,by_a2+d,-1);
            fill(by_a3,by_a3+d,-1);
            for(auto [a2,a3,d2,e2,m2]:it->second) {
                ++cells;
                int &u=by_a3[a3],&v=by_a2[a2];
                // At fixed total, d1,e3,a3 determine d2. They
                // represent one nine-letter left observation plus e3.
                if(u==-1) {u=pref.add();++left_names;}
                if(v==-1) {v=suff.add();++right_names;}
                for(auto [a1,m1]:choices[d1]) {
                    int e1=label.at(compose(gate[a1],compose(prod4[d1],gate[a2])));
                    int right=key_id(pc,pref,code(a1,e1,e2,e3));
                    pref.link(right,u);
                    (void)m1;
                }
                for(auto [a4,m3]:end_letters[e3]) {
                    int d3=label.at(compose(gate[a3],compose(prod4[e3],gate[a4])));
                    int left=key_id(sc,suff,code(a4,d1,d2,d3));
                    suff.link(left,v);
                    (void)m3;
                }
                LL wt=LL(m2)*count4[d1]*count4[e3];
                require(wt>0 && wt<INT32_MAX,"edge weight");
                words+=wt;
                splits.push_back({u,v,int(wt)});
                edges+=LL(choices[d1].size())*end_letters[e3].size();
            }
        }
    }
    require(words>0 && words<INT32_MAX,"selected product");
    unordered_map<int,int> pname,sname;
    map<pair<int,int>,int> combined;
    for(auto [a,b,m]:splits) {
        int p=copy_name(pname,joint,pref.root(a)),s=copy_name(sname,joint,suff.root(b));
        joint.link(p,s);
        combined[{p,s}]+=m;
    }
    vector<int> id(joint.p.size(),-1),local(joint.p.size()),which(joint.p.size());
    vector<Component> parts;
    auto visit=[&](auto& table,bool left) {
        vector<int> keys;
        for(auto [key,j]:table) keys.push_back(j);
        sort(keys.begin(),keys.end());
        for(int j:keys) {
            int k=joint.root(j);
            if(id[k]==-1) {
                id[k]=parts.size();parts.emplace_back();
                parts.back().total=target;parts.back().ordinal=id[k];
            }
            which[j]=id[k];
            auto& g=parts[id[k]];
            local[j]=g.deg.size();
            g.deg.push_back(0);
            if(left) ++g.nl;else ++g.nr;
        }
    };
    visit(pname,true);visit(sname,false);
    for(auto [ab,m]:combined) {
        auto [a,b]=ab;require(which[a]==which[b],"component");
        auto& g=parts[which[a]];
        int l=local[a],r=local[b];
        g.e.push_back({l,r,m});
        g.deg[l]+=m;g.deg[r]+=m;g.weight+=m;
    }
    int biggest=0,high=0,first=0;
    LL verify=0;
    for(auto& c:parts) {
        verify+=c.weight;
        if(c.size()>biggest) {biggest=c.size();first=c.ordinal;}
        high=max(high,c.weight);
    }
    require(verify==words,"total");
    cout<<"{\"width\":"<<n<<",\"length\":13,\"target\":"<<target<<",\"words\":"<<words
        <<",\"full_left\":"<<sc.size()<<",\"full_right\":"<<pc.size()<<",\"unmerged_incidents\":"<<edges
        <<",\"active_pairs\":"<<hits<<",\"middle_cells\":"<<cells
        <<",\"prefix_intermediate\":"<<left_names<<",\"suffix_intermediate\":"<<right_names
        <<",\"prefix\":"<<pname.size()<<",\"suffix\":"<<sname.size()
        <<",\"edges\":"<<combined.size()<<",\"classes\":"<<parts.size()
        <<",\"largest_vertices\":"<<biggest<<",\"largest_mass\":"<<high<<",\"ordinal\":"<<first<<"}"<<endl;
    if(do_cert) {
        for(auto& g:parts) {
            require(g.size()<59000,"bitset memory");
            analyze(g,1);
        }
    }
}
#ifndef OVERLAP_LIBRARY
int main(int argc,char**argv) {
    if(argc!=4) return 2;
    n=stoi(argv[1]);setup();make_middle();
    bool run=string(argv[2])=="cert";
    P x=stoull(argv[3]);
    if(x)fixed_thirteen(x,run);
    else {
        require(n==3,"all products only on three wires");
        for(auto [p,m]:triple)fixed_thirteen(p,run);
    }
    if(run)finish();
}
#endif
