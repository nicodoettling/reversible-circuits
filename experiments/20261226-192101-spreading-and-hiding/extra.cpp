// Use the literal physical graph on short words for selected macro crossings.
#define main initial_case
#include "literal.cpp"
#undef main
P fill(string s){
    vector<int> w;
    require(s.size()%3==0);
    for(size_t j=0;j<s.size();j+=3)
        w.push_back(index_of(s[j+2]-'0',s[j]-'0',s[j+1]-'0'));
    require(w.size()<=size_t(m)&&(m-w.size())%2==0);
    return pack(w);
}
void path(P from,P to,int limit,int idx){
    vector<pair<P,int>> words={{from,-1}};unordered_map<P,int> seen{{from,0}};
    array<unordered_set<P>,12> outside;
    for(size_t j=0;j<words.size();++j){
        if(int(j)>=limit)break;
        P w=words[j].first;
        for(int k=0;k<=m-4;++k){
            P a=w%power_d[k],b=w/power_d[k+4];
            if(!outside[k].insert(a+power_d[k]*b).second)continue;
            P v=w/power_d[k]%power_d[4];P rest=w-power_d[k]*v;
            for(P r:options(v)){
                P y=rest+power_d[k]*r;
                if(y==to){
                    vector<P> p={y};
                    for(int h=int(j);h!=-1;h=words[h].second)p.push_back(words[h].first);
                    reverse(p.begin(),p.end());
                    cout<<idx;for(auto u:p)cout<<" "<<u;cout<<endl;
                    cerr<<"id "<<idx<<" peak "<<m<<" reached "<<j+1<<" nodes "<<p.size()<<endl;
                    return;
                }
                if(seen.emplace(y,words.size()).second)words.emplace_back(y,j);
            }
        }
    }
    cout<<idx<<endl;
    cerr<<"id "<<idx<<" peak "<<m<<" missed "<<words.size()<<" cap "<<limit<<endl;
}
int main(int argc,char** argv){
    require(argc==3);
    n=stoi(argv[1]);int limit=stoi(argv[2]);
    require(5<=n&&n<=6);
    for(int t=0;t<n;++t)for(int j=1;j<n;++j)for(int i=0;i<j;++i)
        if(t!=i&&t!=j)letters.push_back({(1<<i)|(1<<j),1<<t});
    d=int(letters.size());
    power_d[0]=1;for(int i=1;i<=10;++i)power_d[i]=d*power_d[i-1];
    // Exhaustive assignments at both widths.
    for(int x=0;x<(1<<n);++x)
        for(int j=0;j<n;++j)if(x>>j&1)base[j]|=P(1)<<x;
    for(int i=0;i<d;++i)for(int j=0;j<d;++j){
        Sample u=base;apply_letter(u,i);apply_letter(u,j);mates[key(u)].push_back(i+d*j);
    }
    string a,b;int idx;
    while(cin>>idx>>m>>a>>b){
        require(4<=m&&m<=10);
        P left=fill(a),right=fill(b);
        require(equal(left,right,m));
        path(left,right,limit,idx);
    }
    return 0;
}
