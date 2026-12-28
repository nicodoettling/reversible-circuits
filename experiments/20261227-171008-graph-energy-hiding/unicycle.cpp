// Gates joined on one or two old names. No reliance on the sparse word generator.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <tuple>
#include <string>
#include <vector>
#include <stdexcept>
using namespace std;
using K=uint64_t;
struct gate {
    int t,a,b;
    int mask() const { return (1<<a)|(1<<b); }
    int all() const { return (1<<t)|mask(); }
    int code() const { return (t<<8)|(a<<4)|b; }
    bool reads(int z) const {return mask()&(1<<z);}
    bool operator<(const gate& g)const{return code()<g.code();}
    bool operator==(const gate& g)const{return code()==g.code();}
};
using shape=vector<gate>;
void ensure(bool b){if(!b)throw runtime_error("invalid");}
gate decode(int x){return {x>>8,(x>>4)&15,x&15};}
int m=0,n=0;
using Part=array<unsigned short,8>;
// For each order, earlier roles determine order on wires unless tied.
// Therefore the prefix of this code depends only on the prefix of the order.
Part form(const shape& a){
    int l=int(a.size());
    Part best;best.fill(65535);
    Part cur{};
    auto dfs=[&](auto& self,int left,int j,const array<int,16>& roles)->void{
        if(!left){best=min(cur,best);return;}
        for(unsigned bits=left;bits;bits&=bits-1){
            int i=countr_zero(bits);
            auto u=a[i];
            array<int,16> x;
            int t=0,b=0,c=0;
            for(int k=0;k<2*l+1;++k)
                x[k]=4*roles[k]+(u.t==k?2:(u.reads(k)?1:0));
            for(int k=0;k<2*l+1;++k){
                t+=x[k]>x[u.t];b+=x[k]>x[u.a];c+=x[k]>x[u.b];
            }
            if(b==c)++c;
            cur[j]=(t<<8)|(min(b,c)<<4)|max(b,c);
            bool more=false;
            for(int k=0;k<=j;++k)if(cur[k]!=best[k]){
                more=cur[k]>best[k];break;
            }
            if(!more)self(self,left^(1<<i),j+1,x);
        }
    };
    dfs(dfs,(1<<l)-1,0,array<int,16>{});
    return best;
}
shape unpack(Part p,int l){
    shape v;
    for(int i=0;i<l;++i)v.push_back(decode(p[i]));
    return v;
}
void extend(const Part& p,int len,int rank,int overlaps,set<Part>& out){
    int old=2*len+1-rank,tot=old+3-overlaps;
    auto v=unpack(p,len);
    int must=((1<<tot)-1)^((1<<old)-1);
    for(int t=0;t<tot;++t)for(int a=0;a<tot;++a)for(int b=a+1;b<tot;++b){
        if(t==a||t==b)continue;
        gate g={t,a,b};
        if((g.all()&must)!=must)continue;
        v.push_back(g);
        out.insert(form(v));
        v.pop_back();
    }
}
int low(gate g){return g.t<16&&g.a<g.b&&g.t!=g.a&&g.t!=g.b;}
bool nonlinear(gate u,gate v){return u.reads(v.t)||v.reads(u.t);}
K orders=0,distinct=0,extra=0,fail=0,collisions=0,ordered_mass=0;
K conventional(const shape& v){
    // Stabilizer on gate rows, then ties between identical role columns.
    array<unsigned,16> x{},y{};
    for(int i=0;i<m;++i){
        auto a=v[i];
        x[a.t]|=2u<<(2*i);x[a.a]|=1u<<(2*i);x[a.b]|=1u<<(2*i);
    }
    sort(x.begin(),x.begin()+n);
    K twins=1;
    for(int i=1;i<n;++i)if(x[i]==x[i-1])twins*=2;
    auto u=v;
    K keeps=0,total=0;
    do{
        y.fill(0);
        for(int i=0;i<m;++i){
            auto a=u[i];
            y[a.t]+=2u<<(2*i);y[a.a]+=1u<<(2*i);y[a.b]+=1u<<(2*i);
        }
        sort(y.begin(),y.begin()+n);
        if(y==x)++keeps;
        ++total;
    }while(next_permutation(u.begin(),u.end()));
    ensure(keeps>0 && ((total<<m)%(keeps*twins))==0);
    return (total<<m)/(keeps*twins);
}
using linear=vector<int>;
using cols=vector<K>;
array<cols,16> unit;
int words;
void init(){
    words=((1<<n)+63)/64;
    for(int i=0;i<n;++i){
        unit[i].assign(words,0);
        for(int p=0;p<(1<<n);++p)
            if(p&(1<<i))unit[i][p/64]|=K(1)<<(p&63);
    }
}
bool original(const shape& v,const shape& quadratic){
    if(int(quadratic.size())==m)return quadratic==v;
    if(int(quadratic.size())!=m+1)return false;
    ++extra;
    shape valid;
    for(auto g:quadratic){
        shape u;
        for(auto x:quadratic)if(x!=g)u.push_back(x);
        bool test=true,why=false;
        for(auto x:u)if(!low(x))test=false;
        for(auto x:u)for(auto y:u)
          if(x.mask()==g.mask()&&x.t!=g.t&&y.t==g.t&&y.reads(x.t)&&(y.mask()&x.mask()))
             why=true;
        if(test&&why)valid.push_back(g);
    }
    if(valid.size()!=1)return false;
    shape u;
    for(auto g:quadratic)if(g!=valid[0])u.push_back(g);
    return u==v;
}
void show(const shape& v){
    cout<<"[";
    for(size_t i=0;i<v.size();++i){
        if(i)cout<<",";
        cout<<"["<<v[i].t<<","<<v[i].a<<","<<v[i].b<<"]";
    }
    cout<<"]";
}
void test(shape v){
    sort(v.begin(),v.end());
    int mask=0;
    for(auto g:v){ensure(low(g));mask|=g.all();}
    ensure(mask==(1<<n)-1);
    ordered_mass+=conventional(v);
    auto a=v;
    vector<int> p(m);
    for(int j=0;j<m;++j)p[j]=j;
    set<K> tested;
    map<cols,shape> by_product;
    array<cols,16> x;
    do{
        ++orders;
        K code=0;
        for(int j=0;j<m;++j){
            a[j]=v[p[j]];
            for(int i=0;i<j;++i)if(p[i]>p[j]&&nonlinear(a[i],a[j]))
                code|=K(1)<<(m*p[i]+p[j]);
        }
        if(!tested.insert(code).second)continue;
        ++distinct;
        for(int i=0;i<n;++i)x[i]=unit[i];
        // Written order from left to right, thus testing the inverse product.
        for(auto g:a)for(int j=0;j<words;++j)x[g.t][j]^=x[g.a][j]&x[g.b][j];
        shape quad;
        cols result;
        for(int t=0;t<n;++t)if(x[t]!=unit[t]){
            for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
                int z=(1<<i)+(1<<j);
                if(((x[t][z/64]^unit[t][z/64])>>(z&63))&1)quad.push_back({t,i,j});
            }
            result.push_back(t);
            result.insert(result.end(),x[t].begin(),x[t].end());
        }
        if(!original(v,quad)){
            if(fail++<3){
                cout<<"{\"error\":\"recognition\",\"word\":";show(a);
                cout<<",\"quadratic\":";show(quad);cout<<"}"<<endl;
            }
        }
        auto [it,ok]=by_product.emplace(result,a);
        if(!ok&&collisions++<3){
            cout<<"{\"error\":\"collision\",\"word\":";show(a);
            cout<<",\"other\":";show(it->second);cout<<"}"<<endl;
        }
    }while(next_permutation(p.begin(),p.end()));
}
int main(int argc,char** argv){
    ensure(argc==3);
    int maxm=stoi(argv[1]);
    ensure(1<=maxm&&maxm<=7);
    int trees=stoi(argv[2]);
    set<Part> cur[2];
    cur[0].insert(form(shape{{0,1,2}}));
    for(m=1;m<=maxm;++m){
        for(int r=0;r<=1;++r){
            orders=distinct=extra=fail=collisions=ordered_mass=0;
            n=2*m+1-r;
            init();
            int j=0;
            if(r||m<=trees)for(auto p:cur[r]){
                test(unpack(p,m));
                if(++j%10000==0)cerr<<"tested "<<j<<" of "<<cur[r].size()<<endl;
            }
            cout<<"{\"length\":"<<m<<",\"rank\":"<<r<<",\"names\":"<<n
                <<",\"motifs\":"<<cur[r].size()<<",\"tested\":"<<j
                <<",\"orders\":"<<orders<<",\"traces\":"<<distinct
                <<",\"extra\":"<<extra<<",\"recognition_errors\":"<<fail
                <<",\"ordered_mass\":"<<ordered_mass<<",\"same_product\":"<<collisions<<"}"<<endl;
        }
        if(m==maxm)break;
        set<Part> next[2];
        for(auto v:cur[0]){
            extend(v,m,0,1,next[0]);
            extend(v,m,0,2,next[1]);
        }
        for(auto v:cur[1])extend(v,m,1,1,next[1]);
        cur[0].swap(next[0]);cur[1].swap(next[1]);
    }
}
