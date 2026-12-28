// Called after reconstructing the exact support weights of a two-factor component.
#include <queue>
#include <unordered_set>
#include <limits>
#include <cstdlib>
namespace certify {
const int floor_size=getenv("FROM")?atoi(getenv("FROM")):0;
const int ceil_size=getenv("TO")?atoi(getenv("TO")):100000;
using I=int64_t;
struct Order {
    vector<int> rank, seq;
    vector<vector<int>> next;
    int peak=0;
    LL links=0, work=0;
    explicit Order(const Component& c) {
        const int v=c.size();
        const int stride=(v+63)/64;
        vector<uint64_t> storage(size_t(v)*stride);
        auto row=[&](int i) { return storage.data()+size_t(i)*stride; };
        auto bit=[](int j) {return uint64_t(1)<<(j%64);};
        vector<int> degree(v,0);
        auto add=[&](int i,int j) {
            uint64_t &r=row(i)[j/64];
            if(!(r&bit(j))) {++degree[i];r|=bit(j);}
        };
        for(auto [i,j,m]:c.e) {add(i,j);add(j,i);}
        next.resize(v);
        vector<int> bounds(v);
        priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> q;
        auto push=[&](int i) {
            bounds[i]=degree[i]; q.emplace(bounds[i],i);
        };
        rank.assign(v,-1);
        for(int i=0;i<v;++i) push(i);
        vector<int> active_blocks;
        while(int(seq.size())<v) {
            require(!q.empty(),"lost vertex");
            auto [k,i]=q.top(); q.pop();
            if(rank[i]>=0 || k!=bounds[i]) continue;
            if(k!=degree[i]) {push(i);continue;}
            int pos=int(seq.size()); rank[i]=pos;seq.push_back(i);
            auto& nb=next[pos];nb.reserve(k);
            uint64_t* ri=row(i);
            active_blocks.clear();
            for(int t=0;t<stride;++t) if(ri[t]) {
                active_blocks.push_back(t);
                for(auto y=ri[t];y;y&=y-1) nb.push_back(64*t+countr_zero(y));
            }
            require(int(nb.size())==k,"degree");
            peak=max(peak,k); links+=k; work+=LL(k)*(k+1)/2;
            for(int j:nb) {
                uint64_t* rj=row(j);
                // Replace the edge to i by the diagonal tag marking j.
                rj[i/64]^=bit(i);
                rj[j/64]|=bit(j);
                int extra=0;
                for(int t:active_blocks) {
                    auto z=rj[t], y=ri[t]; extra+=popcount(y&~z); rj[t]=z|y;
                }
                rj[j/64]^=bit(j);
                degree[j]+=extra-1;
                if(degree[j]<bounds[j]) push(j);
            }
        }
        for(auto& nb:next) {
            for(int& i:nb) i=rank[i];
            sort(nb.begin(),nb.end());
        }
    }
};
// Check inertia of (D-W) - 2^{-k} D by scaled, signed integer elimination.
// Truncate each rank-one correction towards zero and charge enough diagonal
// to force a negative semidefinite error in the original coordinates.
// A nonzero pivot with a known sign is then eliminated by exact congruence.
constexpr I Limit = I(1)<<62;
constexpr int Kmax=26;
using Wide=__int128;
struct Numeric {
    const Component& c;
    const Order& o;
    vector<vector<I>> z;
    vector<I> diag,cost;
    vector<int> locate;
    LL passes=0;
    explicit Numeric(const Component& g,const Order& plan):c(g),o(plan) {
        z.resize(c.size());diag.resize(c.size());cost.resize(c.size());locate.resize(c.size());
        for(int i=0;i<c.size();++i) z[i].resize(o.next[i].size());
    }
    // Return 1 if second eigenvalue is above threshold. Return -1 if it
    // is below threshold plus the explicitly recorded allowance.
    // 0 signals that this choice of scale would exceed an integer limit.
    int test(int k, int scale, I& relative) {
        ++passes;
        const I unit=I(1)<<scale,delta=unit>>k;
        int v=c.size(),neg=0;
        for(int i=0;i<v;++i) {
            if(c.deg[o.seq[i]]>=Limit/unit) return 0;
            diag[i]=(unit-delta)*c.deg[o.seq[i]]; cost[i]=0;
            fill(z[i].begin(),z[i].end(),0);
        }
        for(auto [l,r,m]:c.e) {
            int i=o.rank[l],j=o.rank[r]; if(j<i) swap(i,j);
            auto it=lower_bound(o.next[i].begin(),o.next[i].end(),j);
            require(it!=o.next[i].end() && *it==j,"missing original edge");
            z[i][it-o.next[i].begin()]-=I(m)*unit;
        }
        for(int i=0;i<v;++i) {
            if(!diag[i]) {--diag[i];++cost[i];}
            I piv=diag[i];
            if(piv<0 && ++neg==2) {
                // Outward ceiling of relative enlargement in millionths.
                relative=0;
                for(int j=0;j<v;++j) {
                    Wide den=Wide(delta)*c.deg[o.seq[j]];
                    Wide val=(Wide(cost[j])*1000000+den-1)/den;
                    require(val<Limit,"error budget");
                    relative=max(relative,I(val));
                }
                return -1;
            }
            const auto& nb=o.next[i];
            int t=nb.size();
            for(int a=0;a<t;++a) {
                int j=nb[a];
                I x=z[i][a];
                if(x==0) continue;
                Wide u=Wide(diag[j])-Wide(x)*x/piv-t;
                if(u<=-Limit || u>=Limit) return 0;
                diag[j]=I(u); cost[j]+=2*t;
                if(a+1==t) continue;
                const auto& second=o.next[j];
                for(int b=0;b<int(second.size());++b) locate[second[b]]=b;
                for(int b=a+1;b<t;++b) {
                    int s=locate[nb[b]];
                    require(s<int(second.size()) && second[s]==nb[b],"missing fill");
                    Wide y=Wide(z[j][s])-Wide(x)*z[i][b]/piv;
                    if(y<=-Limit || y>=Limit) return 0;
                    z[j][s]=I(y);
                }
            }
        }
        require(neg==1,"missing negative eigenvalue");
        return 1;
    }
    int compare(int k,I& ppm) {
        for(int scale:{42,39,36,33,30,27}) {
            int decision=test(k,scale,ppm);
            if(decision) return decision;
        }
        return 0;
    }
};
struct Bucket {
    LL words=0,components=0,check_count=0,passes=0,work=0,largest=0;
    I worst=0;
    P example=0;
    int ordinal=0;
    void add(const Component& c,int orbit,LL t,LL count,I ppm) {
        words+=LL(c.weight)*orbit;components+=orbit;++check_count;passes+=t;work+=count;
        if(largest<c.size()) {
            largest=c.size();example=c.total;ordinal=c.ordinal;
        }
        worst=max(worst,ppm);
    }
};
map<int,Bucket> bins;
LL calls=0,total_work=0;
int peak=0;
LL peak_work=0;
int start_exp=getenv("START")?atoi(getenv("START")):9;
}
void analyze(const Component& c,int orbit) {
    using namespace certify;
    if(c.size()<floor_size || c.size()>ceil_size) return;
    if(c.nl==1 || c.nr==1) {
        bins[0].add(c,orbit,0,0,0);return;
    }
    Order o(c);
    peak=max(peak,o.peak);
    if(o.work>peak_work) {
        peak_work=o.work;
        cerr<<"P="<<c.total<<" V="<<c.size()<<" peak="<<o.peak<<" work="<<o.work<<endl;
    }
    Numeric num(c,o);
    I allowance=0;
    int lo=0,hi=Kmax+1,k=start_exp;
    int old=-1;
    while(lo+1<hi) {
        I ppm=0;
        int answer=num.compare(k,ppm);
        if(answer==0) {cerr<<"overflow "<<c.total<<" "<<c.ordinal<<" "<<k<<endl;hi=-1;break;}
        if(answer>0) hi=k;
        else {lo=k;allowance=ppm;}
        if(old==-1) {
            old=k; k=answer>0 ? k-2 : k+2;
            if(k<=lo || k>=hi) k=(lo+hi)/2;
        } else k=(lo+hi)/2;
    }
    if(hi==Kmax+1 || hi<0) cerr<<"unresolved "<<c.total<<" "<<c.ordinal<<endl;
    bins[hi].add(c,orbit,num.passes,o.work*num.passes,allowance);
    ++calls;total_work+=num.passes*o.work;
    if(c.size()>10000) cerr<<"completed "<<c.total<<" V="<<c.size()<<" exponent="<<hi
                              <<" allowance="<<allowance<<" cumulative_work="<<total_work<<endl;
}
void finish() {
    using namespace certify;
    cout<<"{\"width\":"<<n<<",\"cases\":"<<calls<<",\"min_v\":"<<floor_size<<",\"max_v\":"<<ceil_size
        <<",\"work\":"<<total_work<<",\"peak\":"<<peak<<"}"<<endl;
    for(auto& [k,b]:bins) {
        cout<<"{\"width\":"<<n<<",\"bin\":"<<k<<",\"words\":"<<b.words<<",\"components\":"<<b.components
            <<",\"checked\":"<<b.check_count<<",\"passes\":"<<b.passes<<",\"worst_ppm\":"<<b.worst
            <<",\"work\":"<<b.work<<",\"largest\":"<<b.largest<<",\"example\":"<<b.example
            <<",\"example_component\":"<<b.ordinal<<"}"<<endl;
    }
}
