// On the classes of layer 1, use one of the other three layers, then
// return to layer 1. Only the integer inequality in certify() gives evidence.
struct AllLayers {
    const vector<int>& mass;
    const int count;
    struct Row {int lo,hi,m;};
    struct Point {int i,k;};
    UF comps;
    vector<Row> active;
    vector<Point> items;
    vector<int> ground,idx;
    vector<double> x,v,s,r;
    vector<int> tmp;
    LL observations=0;
    explicit AllLayers(const vector<int>& dl):mass(dl),count(dl.size()) {
        for(int i=0;i<count;++i)comps.add();
    }
    void add(const vector<Record13>& rows,const vector<Observation13>& obs,int a,int b) {
        observations+=b-a;
        if(b==a+1)return;
        tmp.clear();
        for(int i=a;i<b;++i)tmp.push_back(rows[obs[i].pos].name);
        sort(tmp.begin(),tmp.end());
        if(tmp.front()==tmp.back())return;
        int lo=items.size(),m=b-a;
        for(int i=0;i<m;) {
            int j=i+1;
            while(j<m && tmp[i]==tmp[j])++j;
            comps.link(tmp.front(),tmp[i]);
            items.push_back({tmp[i],j-i});
            i=j;
        }
        active.push_back({lo,int(items.size()),m});
    }
    void apply(const vector<double>& z) {
        fill(s.begin(),s.end(),0);
        for(auto [lo,hi,m]:active) {
            double u=0;
            for(int j=lo;j<hi;++j) u+=z[items[j].i]*items[j].k;
            u/=m;
            for(int j=lo;j<hi;++j) {
                auto [i,k]=items[j];
                s[i]+=k*(z[i]-u);
            }
        }
        for(int i:ground)s[i]=0;
    }
    double residual() {
        apply(x);
        double h=0;
        for(int i=0;i<count;++i)r[i]=3.0*mass[i]-s[i];
        for(int i:ground)r[i]=0;
        for(int i=0;i<count;++i)h=max(h,abs(r[i])/mass[i]);
        return h;
    }
    void bound(P goal,int expected) {
        require(observations==3*accumulate(mass.begin(),mass.end(),0LL),"three complete projections");
        vector<int> name(count,-1);
        idx.resize(count);
        for(int i=0;i<count;++i) {
            int a=comps.root(i);
            if(name[a]<0) {
                name[a]=ground.size();
                ground.push_back(i);
            }
            int id=idx[i]=name[a];
            int& pin=ground[id];
            if(mass[pin]<mass[i])pin=i;
        }
        require(int(ground.size())==expected,"compressed components");
        vector<LL> sizes(expected);
        for(int i=0;i<count;++i)sizes[idx[i]]+=mass[i];
        cout<<"{\"check\":\"compression\",\"target\":"<<goal<<",\"classes\":"<<expected
            <<",\"names\":"<<count<<",\"rows\":"<<active.size()<<",\"entries\":"<<items.size()
            <<",\"max_mass\":"<<*max_element(sizes.begin(),sizes.end())<<"}"<<endl;
        x.assign(count,0);s.resize(count);r.resize(count);v.assign(count,0);
        double err=residual(),prev=0;
        int t=0;
        while(t<3000 && err>1e-4) {
            ++t;
            double q=0;
            for(int i=0;i<count;++i)q+=r[i]*r[i]/mass[i];
            require(q>0 && isfinite(q),"residual norm");
            double beta=prev?q/prev:0;
            for(int i=0;i<count;++i)v[i]=r[i]/mass[i]+beta*v[i];
            apply(v);
            double zz=0;
            for(int i=0;i<count;++i)zz+=v[i]*s[i];
            require(zz>0 && isfinite(zz),"quadratic form");
            double a=q/zz;
            err=0;
            for(int i=0;i<count;++i) {
                x[i]+=v[i]*a;r[i]-=s[i]*a;
                err=max(err,abs(r[i])/mass[i]);
            }
            prev=q;
            if(err<=1e-4) {err=residual();prev=0;}
            if(t%100==0 || t==10 || err<=1e-4)
                cerr<<"layers "<<t<<" residual "<<err<<" sec "<<elapsed()<<" rss_kib "<<rss_kib()<<endl;
        }
        certify(goal,t,sizes);
    }
    void certify(P goal,int t,const vector<LL>& sizes) {
        constexpr LL unit=1LL<<20;
        vector<LL> f(count),peak(ground.size()),b(ground.size(),unit);
        vector<Big> a(count);
        for(int i=0;i<count;++i) {
            require(isfinite(x[i]) && x[i]>=-1e-6 && x[i]<double(1LL<<39),"potential");
            f[i]=max(0LL,llround(x[i]*unit));
            peak[idx[i]]=max(peak[idx[i]],f[i]);
        }
        for(auto [lo,hi,m]:active) {
            Big total=0;
            LL check=0;
            for(int j=lo;j<hi;++j) {
                auto [i,k]=items[j];
                total+=Big(k)*f[i];check+=k;
            }
            require(check==m,"row weights");
            LL top=LL((total+m-1)/m); // exact upward rounding
            for(int j=lo;j<hi;++j) {
                auto [i,k]=items[j];
                a[i]+=Big(k)*(f[i]-top);
            }
        }
        LL minb=unit,maxf=0;
        int nonzero=0,worst=-1;
        for(int i=0;i<count;++i) {
            int c=idx[i];
            if(ground[c]==i) {require(f[i]==0,"pinned");continue;}
            require(a[i]>0,"integer subsolution");
            Big den=3*Big(mass[i]);
            if(a[i]<unit*den)b[c]=min(b[c],LL(a[i]/den));
            require(b[c]>0,"integer lower bound");
        }
        for(int c=0;c<int(ground.size());++c)if(peak[c]>0) {
            ++nonzero;
            if(Big(b[c])*maxf<Big(minb)*peak[c]) {minb=b[c];maxf=peak[c];worst=c;}
        }
        require(worst>=0 && minb>0 && maxf>=minb,"nontrivial projections");
        int k=0;
        while((Big(minb)<<k)<maxf)++k;
        cout<<"{\"check\":\"all_layers\",\"target\":"<<goal<<",\"iterations\":"<<t
            <<",\"nontrivial\":"<<nonzero<<",\"worst_component\":"<<worst
            <<",\"worst_mass\":"<<sizes[worst]<<",\"drift\":"<<minb<<",\"peak\":"<<maxf
            <<",\"exp\":"<<k<<"}"<<endl;
#ifdef QUOTIENT
        vector<LL> z(count);
        Big sq=0,sum=0;
        for(int i=0;i<count;++i)if(idx[i]==worst) {
            z[i]=LL((Big(f[i])<<30)/maxf);
            sq+=Big(mass[i])*z[i]*z[i];
            sum+=Big(mass[i])*z[i];
        }
        Big energy=0;
        for(auto [lo,hi,m]:active) {
            Big t=0;
            for(int j=lo;j<hi;++j) {
                auto [i,w]=items[j];
                t+=Big(w)*z[i];energy+=Big(w)*z[i]*z[i];
            }
            energy-=(t*t)/m;
        }
        Big num=energy*sizes[worst],den=3*(sq*sizes[worst]-sum*sum);
        require(num>0 && den>0,"positive Rayleigh quotient");
        cout<<"{\"check\":\"coarse_upper\",\"target\":"<<goal<<",\"numerator\":"<<integer_decimal(num)
            <<",\"denominator\":"<<integer_decimal(den)<<"}"<<endl;
#endif
    }
};
