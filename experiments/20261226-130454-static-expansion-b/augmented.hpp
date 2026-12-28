// Called from two.cpp with -DAUGMENT -DCERTIFICATE.
// Preserve the entire two-view graph. Add only links from the two
// remaining starts. A literal vertex pays at most two path edges per
// omitted window. A pair cap controls fill without losing connectivity.
namespace aug {
struct Quad {int a,b,c,d;};
vector<vector<Quad>> words;
const int keep=getenv("KEEP")?atoi(getenv("KEEP")):16;
LL total_literal_mass=0,all_comps=0,classes=0,links=0,eligible=0;
int max_vertices=0,most=0;
map<int,LL> counts;
void init() {
    require(keep>0,"cap");
    words.resize(D);
    for(int a=0;a<d;++a)for(int b=0;b<d;++b)for(int c=0;c<d;++c)for(int t=0;t<d;++t)
        words[label.at(compose(compose(gate[a],gate[b]),compose(gate[c],gate[t])))].push_back({a,b,c,t});
    for(int i=0;i<D;++i) require(int(words[i].size())==count4[i],"bad table");
}
int key(int a,int b,int c,int e,int f) {return (((a*d+b)*d+c)*d+e)*d+f;}
}
void compute_augmented(P x,const vector<Index>& rows,const vector<int>& group,const vector<int>& local,
                       const vector<Component>& parts,int orbit) {
    using namespace aug;
    if(words.empty()) init();
    int k=parts.size();
    if(k==1) {
        const auto& c=parts[0];
        max_vertices=max(max_vertices,c.size());total_literal_mass+=LL(c.weight)*orbit;
        all_comps+=orbit;++classes;
        analyze(c,orbit);
        return;
    }
    UF u;
    int m=0;
    for(const auto& part:parts) {m+=part.weight;u.add();}
    vector<int> used(k*k);
    vector<pair<int,int>> added;
    vector<pair<int,int>> a;
    a.reserve(m);
    for(int h=0;h<2;++h) {
        a.clear();
        // Hold the product and all five exterior values fixed. This
        // determines the omitted window product by cancellation.
        for(int i=0;i<int(rows.size());++i) {
            Index z=rows[i];
            int b=z/d/D,c=z/d%D,w=z%d;
            for(auto l:words[b]) for(auto r:words[c]) {
                int t=h?key(l.a,l.b,l.c,r.d,w):key(l.a,l.b,r.c,r.d,w);
                a.emplace_back(t,i);
            }
        }
        require(int(a.size())==m,"literal count");
        sort(a.begin(),a.end());
        for(int i=1;i<m;++i) if(a[i].first==a[i-1].first) {
            int v=a[i-1].second,w=a[i].second;
            int p=group[v],q=group[w];
            if(p==q)continue;
            eligible+=orbit;
            int j=min(p,q)*k+max(p,q);
            if(used[j]>=keep) continue;
            ++used[j];u.link(p,q);added.emplace_back(v,w);
        }
    }
    links+=LL(orbit)*added.size();
    vector<vector<int>> idx(k);
    vector<int> base(k);
    for(int i=0;i<k;++i) idx[u.root(i)].push_back(i);
    for(int i=0;i<k;++i) if(!idx[i].empty()) {
        Component c;
        c.ordinal=i;c.total=x;
        // nl and nr only serve to identify trivial one-sided graphs.
        for(int j:idx[i]) {
            auto& v=parts[j];
            c.nl+=v.nl;c.nr+=v.nr;c.weight+=v.weight;
            base[j]=c.deg.size();
            c.deg.insert(c.deg.end(),v.deg.begin(),v.deg.end());
            for(auto [l,r,z]:v.e) c.e.push_back({l+base[j],r+base[j],z});
        }
        int z=0;
        for(auto [l,r]:added) if(u.root(group[l])==i) {
            int a=base[group[l]]+local[l], b=base[group[r]]+local[r];
            require(a!=b,"loop");
            c.e.push_back({a,b,1});++c.deg[a];++c.deg[b];++z;
        }
        require(c.size()==int(c.deg.size()) && z+1>=int(idx[i].size()),"composition");
        max_vertices=max(max_vertices,c.size());most=max(most,z);
        total_literal_mass+=LL(c.weight)*orbit;all_comps+=orbit;++classes;
        analyze(c,orbit);
    }
}
void finish_augmented() {
    using namespace aug;
    require(total_literal_mass==stats.words,"all masses");
    if(n==3)require(all_comps==12,"classes3");
    if(n==4)require(all_comps==74796841,"classes4");
    cout<<"{\"width\":"<<n<<",\"merged_graphs\":"<<all_comps<<",\"representatives\":"<<classes
        <<",\"physical_mass\":"<<total_literal_mass<<",\"link_cap\":"<<keep<<",\"total_links\":"<<links
        <<",\"eligible_links\":"<<eligible<<",\"max_links\":"<<most<<",\"largest_graph\":"<<max_vertices<<"}"<<endl;
}
