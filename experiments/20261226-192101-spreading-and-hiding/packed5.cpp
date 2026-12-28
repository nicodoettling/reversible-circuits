// Seek short proofs on exactly five wires using compact priority searches.
// All output is replayed independently as full physical moves.
#define NINE
#include "paths.cpp"
#include <numeric>
#include <deque>
#ifdef LONGPATH
using Z=P;
constexpr int peak=15;
int length(Z u){
    if(u>>64)return (68+bit_width(uint64_t(u>>64)))/5;
    return (bit_width(uint64_t(u))+4)/5;
}
#else
using Z=uint64_t;
constexpr int peak=11;
int length(Z u){return (bit_width(u)+4)/5;}
#endif
Z masks[peak+1];int countLetters=0,local[256],globalId[31],bits[31],initial[31];
uint32_t blocked[31];
int allow,policy,slot,cap;
int get(Z u,int i){return (u>>(5*i))&31;}
Z convert(P u){
    Z z=0;
    for(int h=len(u)-1;h>=0;--h){
        int id=local[at(u,h)];check(id>0,"not local");
        z=(z<<5)|id;
    }
    return z;
}
P back(Z z){
    P u=0;
    for(int h=length(z)-1;h>=0;--h)u=(u<<8)|globalId[get(z,h)];
    return u;
}
Z reduce_word(Z v){
    int l=length(v);
    for(int j=1;j<l;++j){
        int a=get(v,j);
        uint32_t block=blocked[a];
        for(int i=j-1;i>=0;--i){
            int b=get(v,i);
            if(a==b){
                v=(v&masks[i])+(((v&masks[j])>>(5*i+5))<<(5*i))+((v>>(5*j+5))<<(5*j-5));
                l-=2;j-=2;break;
            }
            if((block>>b)&1)break;
        }
    }
    return v;
}
struct Range{int start=0,stop=0;};
struct Change{Z to;int n;};
unordered_map<uint64_t,Range> ruleRanges;
vector<Change> change;
int maxKey=6,minKey=2;
void store_table(string file,vector<W>& jobs,string letters){
    setup();
    int ambient=5;
    set<int> permit;
    if(!letters.empty()){
        ifstream input(letters);
        string g;
        while(input>>g){
            check(g.size()==3,"alphabet");
            int a=g[0]-'0',b=g[1]-'0',c=g[2]-'0';
            permit.insert(gid[a][b][c]);
            ambient=max({ambient,a+1,b+1,c+1});
        }
        check(!permit.empty()&&permit.size()<=30&&ambient<=6,"local table");
        minKey=1;
#ifdef NORMALIZED
        minKey=2;
#endif
    }
    for(int i=1;i<=peak;++i)masks[i]=(Z(1)<<(5*i))-1;
    for(int j=1;j<=252;++j){
        auto [a,b,t]=gate[j];if(max({a,b,t})>=ambient||(!permit.empty()&&!permit.count(j)))continue;
        local[j]=++countLetters;
        globalId[countLetters]=j;bits[countLetters]=1<<t;
    }
    check(countLetters<=30,"gate list");
    for(int i=1;i<=countLetters;++i)for(int j=1;j<=countLetters;++j)if(!ok[globalId[i]][globalId[j]])blocked[i]|=uint32_t(1)<<j;
    vector<pair<Z,Z>> pairs;
    ifstream in(file);check(in.is_open(),"data");
    string line;jobs.emplace_back();
    while(getline(in,line)){
        if(line.find("remaining\"")!=9)continue;
        auto v=get_ints(line);int m=v[0],w=v[1];check(int(v.size())==3*m+2,"record");
        W a;for(int j=0;j<m;++j)a.push_back({v[2+3*j],v[3+3*j],v[4+3*j]});
        if(m==10){jobs.push_back(a);continue;}
        if(w>ambient)continue;
        vector<int> d(ambient);iota(d.begin(),d.end(),0);
        do{
            W r;bool legal=true;
            for(auto [x,y,t]:a){
                if(local[gid[d[x]][d[y]][d[t]]]==0){legal=false;break;}
                r.push_back({d[x],d[y],d[t]});
            }
            if(!legal)continue;
            for(int j=0;j<m;++j){
                for(int l=m==6?minKey:2;l<=m/2;++l){
#ifdef NORMALIZED
                    if(l==2&&m==8)continue;
                    if(l==2&&m==7)continue;
#endif
                    Z x=convert(encode(r,0,l)),y=convert(rev(encode(r,l,m)));
                    pairs.emplace_back(x,y);pairs.emplace_back(y,x);
                    if(l*2<m){
                        x=convert(rev(encode(r,0,l)));y=convert(encode(r,l,m));
                        pairs.emplace_back(x,y);pairs.emplace_back(y,x);
                    }
                }
                rotate(r.begin(),r.begin()+1,r.end());
            }
        }while(next_permutation(d.begin(),d.end()));
    }
    for(int i=1;i<=countLetters;++i)for(int j=1;j<=countLetters;++j)if(i!=j&&!(blocked[i]>>j&1))pairs.emplace_back(i+32*j,j+32*i);
    sort(pairs.begin(),pairs.end());
    pairs.erase(unique(pairs.begin(),pairs.end()),pairs.end());
    for(size_t j=0;j<pairs.size();){
        Z a=pairs[j].first;
        auto& range=ruleRanges[a];range.start=change.size();
        do{
            Z b=pairs[j++].second;change.push_back({b,length(b)});
        }while(j<pairs.size()&&a==pairs[j].first);
        range.stop=change.size();
    }
    cerr<<"rules "<<change.size()<<" words "<<ruleRanges.size()<<endl;
}
struct Entry{Z word,via;int prev,side,next;};
struct Bin{int first=-1,last=-1;};
using Buckets=array<Bin,128>;
int score(Z u){
    if(!policy)return 0;
    int total=0,l=length(u);
    uint32_t used=0;
    for(Z q=u;q;q>>=5){
        int x=q&31;
        total+=!!(bits[x]&~allow);
        if(policy>=2)total+=!initial[x];
        if(policy>=5&&!initial[x])used|=uint32_t(1)<<x;
    }
    if(policy==5)return total+2*popcount(used);
    if(policy==6)return l+total+2*popcount(used);
    if(policy==7)return l+3*popcount(used);
    return (policy==1?3*l:policy==2?l:policy==3?0:4*l)+total;
}
int main(int argc,char** argv){
    if(argc!=5&&argc!=6)return 1;
    cap=stoi(argv[2]);slot=stoi(argv[3]);policy=stoi(argv[4]);
    check(slot>=7&&slot<=peak,"peak");
    vector<W> jobs;
    store_table(argv[1],jobs,argc==6?argv[5]:"");
    int id,cut,w,done=0,success=0;
    int bitsz=1;while(bitsz<cap+cap/2)bitsz*=2;
    vector<int> index(bitsz,-1);
    vector<Entry> items;items.reserve(cap);
    while(cin>>id>>cut>>w){
        check(w==5,"width");
        fill(index.begin(),index.end(),-1);items.clear();
        W a=jobs.at(id);
        if(any_of(a.begin(),a.end(),[](auto g){return local[gid[g.a][g.b][g.t]]==0;})){
            cerr<<"outside "<<id<<" "<<cut<<endl;continue;
        }
        rotate(a.begin(),a.begin()+cut,a.end());
        Z u=convert(encode(a,0,5)),v=convert(rev(encode(a,5,10)));
        fill(initial,initial+31,0);allow=0;
        for(auto [r,s,t]:a){initial[local[gid[r][s][t]]]=1;allow|=1<<t;}
        Buckets Q[2];int low[2]={127,127},available[2]={};
        int ends[2]={-1,-1};
        auto push=[&](Z word,Z via,int prev,int side)->bool{
            uint64_t z=word*0xd6e8feb86659fd93ULL;
#ifdef LONGPATH
            z^=uint64_t(word>>64)*0x9E3779B97F4A7C15ULL;
#endif
            z^=z>>35;
            int k=z&(bitsz-1);
            while(index[k]!=-1){
                int j=index[k];
                if(items[j].word==word){
                    if(items[j].side!=side){
                        ends[1-side]=j;ends[side]=items.size();
                        items.push_back({word,via,prev,side,-1});return true;
                    }
                    return false;
                }
                k=(k+1)&(bitsz-1);
            }
            int j=items.size();index[k]=j;items.push_back({word,via,prev,side,-1});
            ++available[side];
            int b=score(word);low[side]=min(low[side],b);
            auto& box=Q[side][b];
            if(box.first<0)box.first=j;
            else items[box.last].next=j;
            box.last=j;
            return false;
        };
        push(u,u,-1,0);push(v,v,-1,1);
        int pop=0;
        while(ends[0]<0&&int(items.size())<cap&&(available[0]||available[1])){
            int s=!available[0]?1:!available[1]?0:available[0]<=available[1]?0:1;
            ++pop;--available[s];
            while(Q[s][low[s]].first<0)++low[s];
            auto& box=Q[s][low[s]];
            int p=box.first;box.first=items[p].next;
            Z x=items[p].word;
            int l=length(x);
            for(int m=min(maxKey,l);m>=minKey&&ends[0]<0;--m)for(int k=0;k+m<=l&&ends[0]<0;++k){
                Z r=(x>>(5*k))&masks[m];auto it=ruleRanges.find(r);
                if(it==ruleRanges.end())continue;
                int top=slot-(l-m);
                Z start=x&masks[k],finish=x>>(5*(k+m));
                for(int j=it->second.start;j<it->second.stop&&int(items.size())<cap;++j){
                    auto c=change[j];
                    if(c.n>top)break;
                    Z y=start+(c.to<<(5*k))+(finish<<(5*(k+c.n)));
                    if(push(reduce_word(y),y,p,s))break;
                }
            }
        }
        ++done;cout<<id<<" "<<cut<<" "<<w;
        if(ends[0]>=0){
            ++success;
            vector<Z> lr[2];
            for(int t=0;t<2;++t)for(int j=ends[t];j>=0;j=items[j].prev){
                auto e=items[j];lr[t].push_back(e.word);
                if(e.word!=e.via)lr[t].push_back(e.via);
            }
            reverse(lr[0].begin(),lr[0].end());
            lr[0].insert(lr[0].end(),lr[1].begin()+1,lr[1].end());
            for(auto z:lr[0])cout<<" "<<back(z);
        }
        cout<<endl;
        cerr<<"id "<<id<<" cut "<<cut<<" done "<<done<<" proved "<<success<<" seen "<<items.size()<<" pop "<<pop<<endl;
    }
}
