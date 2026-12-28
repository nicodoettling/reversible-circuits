// Measure one fixed integer function on the literal product fiber.
// Keys are mixed words of literal gates and four-gate product labels.
// A gate uses 4 bits and a label uses 13. At thirteen slots <= 49 bits suffice.
unordered_map<int,int> observation_left;
string integer_decimal(Big z) {
    if(z<0) return "-"+integer_decimal(-z);
    string s;
    do {s.push_back('0'+int(z%10));z/=10;} while (z);
    reverse(s.begin(),s.end());
    return s;
}
struct Record13 { P word; int name,score; };
struct Observation13 {
    P key;
    int pos,weight;
    bool operator<(const Observation13& o)const {return key<o.key;}
};
#ifdef COARSE
#include "all_layers.hpp"
#endif
void observation_test(P target,const vector<LL>& h,const vector<int>& dl,
                      const vector<int>& part,int who,const vector<int>& mass) {
    const int size=accumulate(mass.begin(),mass.end(),0);
    require(size<8000000 && 0<=who && who<int(mass.size()),"follow-up size");
    LL total=0;
    for(int i=0;i<int(dl.size());++i) if(part[i]==who)total+=h[i]*dl[i];
    int center=(total+mass[who]/2)/mass[who];
    vector<int> lookup(65536,-1),observed(dl.size());
    vector<vector<P>> quad(D);
    unordered_map<P,vector<P>> five;
    for (int i=0;i<65536;++i) {
        P prod=::identity();
        bool valid=true;
        for(int j=0;j<4;++j) {
            int k=at(i,j);
            if(k>=d) {valid=false;break;}
            prod=compose(prod,gate[k]);
        }
        if(!valid)continue;
        int id=label.at(prod);
        lookup[i]=id;
        quad[id].push_back(i);
        for(int j=0;j<d;++j)
            five[compose(prod,gate[j])].push_back(P(i)+(P(j)<<16));
    }
    vector<Record13> rows;
    rows.reserve(size);
    for(int i=0;i<D;++i) {
        require(int(quad[i].size())==count4[i],"literal multiplicities");
        P rem=compose(inv4[i],target);
        for(int j=0;j<D;++j) {
            auto f=five.find(compose(rem,inv4[j]));
            if(f==five.end())continue;
            for(P m:f->second)for(P end:quad[j]) {
                int name=observation_left.at((i*D+lookup[m&65535])*d+int(end>>12));
                int score=part[name]==who?int(h[name])-center:0;
                for(P first:quad[i]) {
                    ++observed[name];
                    rows.push_back({first+(m<<16)+(end<<36),name,score});
                }
            }
        }
    }
    require(int(rows.size())==size && observed==dl,"left observations");
    LL sum=0;
    Big square=0;
    for(auto line:rows) {
        sum+=line.score;
        square+=Big(line.score)*line.score;
    }
    require(sum==total-LL(center)*mass[who],"centering");
    cout<<"{\"check\":\"score\",\"target\":"<<target<<",\"class\":"<<who<<",\"mass\":"<<mass[who]
        <<",\"mean_rounded\":"<<center<<",\"sum\":"<<sum<<",\"square\":"<<integer_decimal(square)<<"}"<<endl;
    UF bylayer,bysingle;
    for(size_t i=0;i<mass.size();++i) {bylayer.add();bysingle.add();}
    vector<Observation13> obs;
#ifdef COARSE
    AllLayers compressed(dl);
#endif
    obs.reserve(size);
    for(int run=0;run<14;++run) {
        bool layer=run<4;
        int begin=layer?run:run-4;
        UF& uf=layer?bylayer:bysingle;
        obs.clear();
        for(int a=0;a<size;++a) {
            P z=rows[a].word;
            P key=z&((1ULL<<(4*begin))-1);
            int i=begin,bits=4*begin,weight=1;
            do {
                int type=lookup[(z>>(4*i))&65535];
                require(type>=0,"quad label");
                key|=P(type)<<bits;bits+=13;i+=4;
                weight*=count4[type];
            } while(layer && i+4<=13);
            key|=(z>>(4*i))<<bits;
            require(bits+4*(13-i)<=49,"observation key");
            obs.push_back({key,a,weight});
        }
        sort(obs.begin(),obs.end());
        map<int,Big> numer;
        int names=0;
        for(int a=0;a<size;) {
            int b=a;
            LL s=0;Big sq=0;
            int c=part[rows[obs[a].pos].name];
            while(b<size && obs[a].key==obs[b].key) {
                auto z=rows[obs[b].pos];
                s+=z.score;sq+=Big(z.score)*z.score;
                uf.link(c,part[z.name]);
                ++b;
            }
            int m=b-a;
            require(obs[a].weight==m,"complete fibers");
#ifdef COARSE
            if(layer && begin>0) compressed.add(rows,obs,a,b);
#endif
            numer[m]+=Big(m)*sq-Big(s)*s;
            a=b;++names;
        }
        cout<<"{\"check\":\"energy\",\"target\":"<<target<<",\"layer\":"<<layer<<",\"first\":"<<begin+1
            <<",\"names\":"<<names<<",\"nonzero_by_size\":[";
        bool comma=false;
        for(auto [m,v]:numer)if(v>0) {
            if(comma)cout<<',';
            comma=true;
            cout<<'['<<m<<','<<integer_decimal(v)<<']';
        }
        cout<<"]}"<<endl;
    }
    // Equivalence of the two ways of including the four additional starts.
    map<int,int> f,g;
    map<int,LL> merged;
    for(int c=0;c<int(mass.size());++c) {
        int a=bylayer.root(c),b=bysingle.root(c);
        require(f.emplace(a,b).first->second==b && g.emplace(b,a).first->second==a,"same components");
        merged[a]+=mass[c];
    }
    cout<<"{\"check\":\"merge\",\"target\":"<<target<<",\"classes\":"<<merged.size()
        <<",\"mass\":"<<merged.at(bylayer.root(who))<<"}"<<endl;
    cerr<<"follow-up seconds "<<elapsed()<<" rss_kib "<<rss_kib()<<endl;
#ifdef COARSE
    compressed.bound(target,int(merged.size()));
#endif
}
