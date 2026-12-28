// Integer subsolution certificate for the exact, full length-13 incidence graph.
// The floating-point solve only proposes a vector. No epsilon enters a lower test.
#define OVERLAP_LIBRARY
#include "overlap.cpp"
#include <cmath>
#include <iomanip>
#include <sys/resource.h>
using Big=__int128;
using namespace std::chrono;
auto begin_clock=steady_clock::now();
long elapsed() {return duration_cast<seconds>(steady_clock::now()-begin_clock).count();}
long rss_kib() {struct rusage v;getrusage(RUSAGE_SELF,&v);return v.ru_maxrss;}
#ifdef OBSERVATION
#include "observation.hpp"
#endif
struct PairGraph {
    int l,r;
    P goal;
    vector<int> dl,dr;
    vector<Edge> e;
    vector<int> pin,part,sizes,mass;
    vector<double> x,y,v,tmp,res;
    int cs=0,steps=0;
    explicit PairGraph(P t):goal(t) {
        unordered_map<int,int> left,right;
        if(n==4) {
            left.reserve(2200000);right.reserve(2200000);
            e.reserve(16000000);
        }
        auto get=[](unordered_map<int,int>& a,int k) {
            auto [it,ok]=a.emplace(k,int(a.size()));return it->second;
        };
        // At fixed total the last four-product on each side is redundant.
        for(int d1=0;d1<D;++d1) {
            P after=compose(inv4[d1],goal);
            for(int e3=0;e3<D;++e3) {
                auto set5=middle.find(compose(after,inv4[e3]));
                if(set5==middle.end()) continue;
                for(auto [a2,a3,d2,e2,m2]:set5->second) {
#ifdef SAMPLED
                    if(e.size()+choices[d1].size()*end_letters[e3].size()>16000000 ||
                       left.size()+d>2800000 || right.size()+d>2800000) {
                        cout<<"{\"target\":"<<goal<<",\"skip\":\"size\"}"<<endl;
                        exit(0);
                    }
#endif
                    int ix[MAXG],w[MAXG],z=0;
                    for(auto [a1,m1]:choices[d1]) {
                        ix[z]=get(right,(e3*D+e2)*d+a1);w[z++]=m1;
                    }
                    for(auto [a4,m3]:end_letters[e3]) {
                        int j=get(left,(d1*D+d2)*d+a4);
                        for(int k=0;k<z;++k)e.push_back({j,ix[k],w[k]*m2*m3});
                    }
                    (void)a2;(void)a3;
                }
            }
        }
        l=left.size();r=right.size();
#ifdef OBSERVATION
        observation_left.swap(left);
#endif
        cerr<<"target "<<t<<" e "<<e.size()<<" names "<<l<<" "<<r<<" seconds "<<elapsed()<<" rss_kib "<<rss_kib()<<endl;
    }
    void partition() {
        dl.assign(l,0);dr.assign(r,0);
        sort(e.begin(),e.end(),[](auto u,auto v){return u.l<v.l || (u.l==v.l && u.r<v.r);});
        UF uf;uf.p.resize(l+r);iota(uf.p.begin(),uf.p.end(),0);
        int last_l=-1,last_r=-1;
        for(auto [i,j,m]:e) {
            require(i!=last_l || j!=last_r,"repeated edge in the literal incidence graph");
            last_l=i;last_r=j;
            uf.link(i,l+j); dl[i]+=m;dr[j]+=m;
        }
        vector<int> keys(l+r,-1);
        part.resize(l+r);
        for(int i=0;i<l+r;++i) {
            int k=uf.root(i);
            if(keys[k]<0) {
                require(i<l,"empty class");
                keys[k]=cs++;pin.push_back(i);sizes.push_back(0);mass.push_back(0);
            }
            int q=part[i]=keys[k];++sizes[q];
            if(i<l) {
                mass[q]+=dl[i];
                if(dl[i]>dl[pin[q]])pin[q]=i;
            }
        }
        LL total=accumulate(mass.begin(),mass.end(),0LL);
        require(total<INT32_MAX && total==accumulate(dr.begin(),dr.end(),0LL),"mass limit");
        if(n==4) {
            if(goal==3334930014790ULL)require(total==120608194 && cs==43768 && l==1664397 && r==1648694,"first quotient");
            if(goal==3463796001040ULL)require(total==153134583 && cs==60227 && l==2090479 && r==2136347,"second quotient");
        } else require(cs==1,"three-wire parity component");
        cout<<"{\"width\":"<<n<<",\"length\":13,\"target\":"<<goal<<",\"full_left\":"<<l<<",\"full_right\":"<<r
            <<",\"edges\":"<<e.size()<<",\"words\":"<<total<<",\"components\":"<<cs
            <<",\"max_mass\":"<<*max_element(mass.begin(),mass.end())<<",\"max_vertices\":"<<*max_element(sizes.begin(),sizes.end())<<"}"<<endl;
    }
    void apply(const vector<double>& z) {
        fill(y.begin(),y.end(),0);
        for(auto [i,j,m]:e)y[j]+=z[i]*m;
        for(int j=0;j<r;++j)y[j]/=dr[j];
        for(int i=0;i<l;++i)tmp[i]=z[i]*dl[i];
        for(auto [i,j,m]:e)tmp[i]-=y[j]*m;
        for(int i:pin)tmp[i]=0;
    }
    double residual() {
        apply(x);
        for(int i=0;i<l;++i)res[i]=2.0*dl[i]-tmp[i];
        for(int i:pin)res[i]=0;
        double b=0;
        for(int i=0;i<l;++i)b=max(b,abs(res[i])/dl[i]);
        return b;
    }
    void solve(int limit) {
        x.assign(l,0);y.assign(r,0);tmp.resize(l);res.resize(l);v.resize(l);
        double prev=0;
        double err=residual();
        cerr<<"cg start "<<err<<" seconds "<<elapsed()<<" rss_kib "<<rss_kib()<<endl;
        for(int t=1;t<=limit && err>1e-4;++t) {
            double q=0;
            for(int i=0;i<l;++i)q+=res[i]*res[i]/dl[i];
            if(q==0)break;
            double beta=prev?q/prev:0;
            for(int i=0;i<l;++i)v[i]=res[i]/dl[i]+beta*v[i];
            apply(v);
            double zz=0;
            for(int i=0;i<l;++i)zz+=v[i]*tmp[i];
            require(zz>0 && isfinite(zz),"conjugate search");
            double scale=q/zz;
            err=0;
            for(int i=0;i<l;++i) {
                x[i]+=v[i]*scale;res[i]-=tmp[i]*scale;
                err=max(err,abs(res[i])/dl[i]);
            }
            steps=t;prev=q;
            if(t%100==0 || t==10 || err<=1e-4) {
                if(err<=1e-4) {err=residual();prev=0;}
                cerr<<"cg step "<<steps<<" maxrel "<<err<<" sec "<<elapsed()<<" rss_kib "<<rss_kib()<<endl;
            }
        }
        cerr<<"final maxrel "<<residual()<<endl;
        for(double& h:y)h+=1;
        vector<double>().swap(tmp);vector<double>().swap(res);vector<double>().swap(v);
    }
    // Propose integers at scale 2^20. Check every constraint exactly.
    // 0 <= f < 2^60 and total incidence weight < 2^31. Hence all
    // sums in the lower test use fewer than 94 signed bits.
    void check() {
        constexpr LL unit=1LL<<20;
        vector<LL> h(l+r),bound(cs,unit),peak(cs,0);
        vector<Big> a(l+r);
        for(int i=0;i<l+r;++i) {
            auto z=i<l?x[i]:y[i-l];
            require(isfinite(z) && z>=-1e-6 && z<double(1LL<<39),"potential magnitude");
            h[i]=max(0LL,llround(z*unit));
            a[i]=Big(h[i])*(i<l?dl[i]:dr[i-l]);
        }
        for(auto [i,j,m]:e) {
            a[i]-=Big(h[j+l])*m;
            a[j+l]-=Big(h[i])*m;
        }
        for(int i=0;i<l+r;++i) {
            int c=part[i];
            peak[c]=max(peak[c],h[i]);
            if(i==pin[c]) {require(h[i]==0,"ground");continue;}
            if(a[i]<=0) {
                cout<<"{\"target\":"<<goal<<",\"skip\":\"nonpositive\"}"<<endl;
                return;
            }
            Big den=i<l?dl[i]:dr[i-l];
            if(a[i]<unit*den) bound[c]=min(bound[c],LL(a[i]/den));
            require(bound[c]>0,"coarse precision");
        }
        vector<Big>().swap(a);
        map<int,array<LL,3>> tab;
        int worst=0;
        auto bucket=[](LL h,LL b) {int k=0;while(Big(b)<<k<h)++k;return k;};
        for(int c=0;c<cs;++c) {
            if(Big(peak[c])*bound[worst]>Big(peak[worst])*bound[c])worst=c;
            auto& out=tab[bucket(peak[c],bound[c])];++out[0];out[1]+=mass[c];out[2]+=sizes[c];
        }
        for(auto [k,b]:tab) cout<<"{\"target\":"<<goal<<",\"exp\":"<<k<<",\"classes\":"<<b[0]<<",\"words\":"<<b[1]<<",\"vertices\":"<<b[2]<<"}"<<endl;
        cout<<"{\"target\":"<<goal<<",\"iterations\":"<<steps<<",\"worst\":"<<worst<<",\"worst_class_mass\":"<<mass[worst]
            <<",\"peak\":"<<peak[worst]<<",\"drift\":"<<bound[worst]<<",\"gap_exp\":"<<bucket(peak[worst],bound[worst])<<"}"<<endl;
        // A separate integer upper test for the normalized gap. Scale
        // h independently on each component to [0,2^21]. A class has
        // mass <2^31, hence weighted quadratic products <2^107.
        vector<LL> sum(cs,0);vector<Big> sq(cs),en(cs);
        for(int i=0;i<l+r;++i) {
            int c=part[i],deg=i<l?dl[i]:dr[i-l];
            h[i]=LL((Big(h[i])<<21)/peak[c]);
            sum[c]+=h[i]*deg;
            sq[c]+=Big(h[i])*h[i]*deg;
        }
        for(auto [i,j,m]:e) {
            LL z=h[i]-h[l+j];en[part[i]]+=Big(m)*z*z;
        }
        int best=-1,who=-1;
        for(int c=0;c<cs;++c) {
            Big num=Big(2)*mass[c]*en[c],den=Big(2)*mass[c]*sq[c]-Big(sum[c])*sum[c];
            require(num>0 && den>0,"nonconstant");
            int k=-1;while(num<=den) {++k;num*=2;}
            if(k>best){best=k;who=c;}
        }
        cout<<"{\"target\":"<<goal<<",\"upper_exp\":"<<best<<",\"upper_class\":"<<who<<"}"<<endl;
#ifdef OBSERVATION
        observation_test(goal,h,dl,part,who,mass);
#endif
    }
};
int main(int argc,char**argv) {
    if(argc!=4)return 2;
    n=stoi(argv[1]);setup();make_middle();P p=stoull(argv[2]);
    auto run=[&](P t) {
        PairGraph g(t);g.partition();g.solve(stoi(argv[3]));g.check();
    };
    if(p)run(p);else {require(n==3,"all only at 3");for(auto [t,w]:triple)run(t);}
}
