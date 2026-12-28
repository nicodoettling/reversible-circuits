// Join the two list components at the remaining nonwrapping window locations.
#include <bit>
namespace allstarts {
using I=uint64_t;
using Wide=__uint128_t;
constexpr I sc=I(1)<<32;
constexpr I inf=I(1)<<62;
constexpr int max_parts=256;
struct Literal {
    int a,b,c,d;
};
struct Entry {
    int key,cell,count;
    bool operator<(const Entry& z) const {
        return key<z.key || (key==z.key && cell<z.cell);
    }
};
vector<vector<Literal>> representations;
vector<int> size_by_quad;
LL totals=0,all_products=0,cases=0,split=0,unchanged_words=0,different_words=0;
LL verified_windows=0,fibers=0;
int max_weights=0,max_pieces=0,max_at=0;
map<int,array<I,4>> table;
P example=0;
int exponent=-1;
int digits(int a,int b,int c,int e) {return ((a*d+b)*d+c)*d+e;}
void prepare() {
    representations.resize(D);
    size_by_quad.resize(d*d*d*d);
    for(int a=0;a<d;++a) for(int b=0;b<d;++b) for(int c=0;c<d;++c) for(int e=0;e<d;++e) {
        int k=label.at(compose(compose(gate[a],gate[b]),compose(gate[c],gate[e])));
        representations[k].push_back({a,b,c,e});
        size_by_quad[digits(a,b,c,e)]=count4[k];
    }
}
void merge(vector<Entry>& batch, UF& uf,vector<I>& capacities,int k,int orbit) {
    sort(batch.begin(),batch.end());
    vector<pair<int,int>> mult;
    size_t i=0;
    while(i<batch.size()) {
        size_t j=i;
        mult.clear();
        while(j<batch.size() && batch[j].key==batch[i].key) {
            int g=batch[j].cell, z=0;
            do {
                ++z;++j;
            } while(j<batch.size() && batch[j].key==batch[i].key && batch[j].cell==g);
            mult.emplace_back(g,z);
        }
        // At fixed total product and exterior, all possible middle quadruples occur.
        require(j-i==size_t(batch[i].count),"incomplete window fiber");
        verified_windows+=LL(j-i)*orbit;fibers+=orbit;
        for(auto [u,m]:mult) for(auto [v,t]:mult) if(u<v) {
            uf.link(u,v);
            I incr=(sc*I(m)*t)/(j-i);
            require(incr>0,"capacity precision");
            capacities[u*k+v]+=incr;capacities[v*k+u]+=incr;
        }
        i=j;
    }
}
// The quotient energy is sum_{u<v} c(u,v)(g(u)-g(v))^2 / W.
// Approximate each positive c down by a fixed-point integer. Compute
// an upper bound on the reciprocal conductance length of the shortest path.
int price(const vector<int>& ids, const vector<Component>& parts, const vector<I>& cap,int k,int weight) {
    int h=ids.size();
    if(h==1) return -1;
    vector<I> a(h*h,inf);
    for(int i=0;i<h;++i) {
        a[i*h+i]=0;
        for(int j=0;j<h;++j) {
            I x=cap[ids[i]*k+ids[j]];
            if(x) a[i*h+j]=I(((Wide(sc)*sc)+x-1)/x);
        }
    }
    for(int z=0;z<h;++z) for(int i=0;i<h;++i) if(a[i*h+z]!=inf)
        for(int j=0;j<h;++j)
            a[i*h+j]=min(a[i*h+j],a[i*h+z]+a[z*h+j]);
    Wide bill=0;
    for(int i=0;i<h;++i) for(int j=0;j<i;++j) {
        require(a[i*h+j]<inf,"disconnected quotient");
        bill+=Wide(a[i*h+j])*parts[ids[i]].weight*parts[ids[j]].weight;
    }
    int e=0;
    while(bill>((Wide(sc)*weight)<<e)) {
        ++e;require(e<60,"overflow");
    }
    return e;
}
}
void measure_full(P x, const vector<Index>& rows, const vector<int>& group,
                  const vector<Component>& parts,int orbit) {
    using namespace allstarts;
    if(representations.empty()) prepare();
    int k=parts.size(); require(k<max_parts,"parts");
    // Process both omitted windows, even for one-part products, to check
    // every physical window size and to count all the resulting classes.
    vector<I> cap(k*k);
    UF uf;
    int count=0;
    for(const auto& part:parts) {uf.add();count+=part.weight;}
    vector<Entry> third,fourth;
    third.reserve(count);fourth.reserve(count);
    for(size_t i=0;i<rows.size();++i) {
        int z=rows[i],u=z/d/D,v=z/d%D,w=z%d;
        for(auto l:representations[u]) for(auto r:representations[v]) {
            int key3=digits(l.a,l.b,r.c,r.d)*d+w;
            int key4=digits(l.a,l.b,l.c,r.d)*d+w;
            third.push_back({key3,group[i],size_by_quad[digits(l.c,l.d,r.a,r.b)]});
            fourth.push_back({key4,group[i],size_by_quad[digits(l.d,r.a,r.b,r.c)]});
        }
    }
    require(third.size()==size_t(count),"classes");
    merge(third,uf,cap,k,orbit);merge(fourth,uf,cap,k,orbit);
    map<int,vector<int>> components;
    for(int j=0;j<k;++j) components[uf.root(j)].push_back(j);
    all_products+=orbit;
    if(components.size()>1) split+=orbit;
    max_at=max(max_at,int(components.size()));
    for(auto& [key,ls]:components) {
        int weight=0;
        for(int j:ls) weight+=parts[j].weight;
        max_pieces=max(max_pieces,int(ls.size()));max_weights=max(max_weights,weight);
        int e=price(ls,parts,cap,k,weight);
        if(e>exponent) {exponent=e;example=x;}
        ++cases;totals+=orbit;
        if(ls.size()==1) unchanged_words+=LL(weight)*orbit;else different_words+=LL(weight)*orbit;
        auto& rec=table[e];
        rec[0]+=orbit;rec[1]+=LL(weight)*orbit;rec[2]+=ls.size()*orbit;
        rec[3]=max(rec[3],I(ls.size()));
    }
}
void finish_full() {
    using namespace allstarts;
    require(stats.words==unchanged_words+different_words,"totals");
    require(verified_windows==2*stats.words,"all windows");
    require(all_products==stats.products,"products");
    cout<<"{\"width\":"<<n<<",\"full_components\":"<<totals<<",\"full_cases\":"<<cases
        <<",\"split_products\":"<<split<<",\"words_unchanged\":"<<unchanged_words
        <<",\"words_joined\":"<<different_words<<",\"max_components_at_product\":"<<max_at
        <<",\"max_weight\":"<<max_weights<<",\"max_pieces\":"<<max_pieces
        <<",\"verified_windows\":"<<verified_windows<<",\"refill_fibers\":"<<fibers
        <<",\"worst_exponent\":"<<exponent<<",\"example\":"<<example<<"}"<<endl;
    for(auto [e,r]:table)
        cout<<"{\"width\":"<<n<<",\"exponent\":"<<e<<",\"full_classes\":"<<r[0]
            <<",\"full_mass\":"<<r[1]<<",\"original_classes\":"<<r[2]
            <<",\"max_merged\":"<<r[3]<<"}"<<endl;
}
