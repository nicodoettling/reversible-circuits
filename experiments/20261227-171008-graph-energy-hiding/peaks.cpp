// Orbit cover for reduced short words with many inessential wires.
#include <cstdint>
#include <array>
#include <algorithm>
#include <bit>
#include <iostream>
#include <vector>
#include <string>
#include <cassert>
using namespace std;
using K=uint32_t;
using I=int64_t;
constexpr int mx=10;
using W=array<int,mx>;
int m,goal;
struct Pattern {
    W block{};
    int count=0,repeated=0;
};
vector<Pattern> generate(){
    vector<Pattern> ret;
    W slots{},hist{};
    auto put=[&](auto& self,int j,int w)->void{
        if(j==m){
            W map{};int k=0;
            for(int i=0;i<w;++i)if(hist[i]>=2)map[i]=k++;
            Pattern z;z.count=w;z.repeated=k;
            for(int i=0;i<w;++i)if(hist[i]==1)map[i]=k++;
            for(int i=0;i<m;++i)z.block[i]=map[slots[i]];
            ret.push_back(z);
            return;
        }
        for(int i=0;i<=w;++i){
            slots[j]=i;++hist[i];
            self(self,j+1,max(w,i+1));--hist[i];
        }
    };
    put(put,0,0);
    return ret;
}
bool use_reverse=true;
W reverse_key(const W& w,int c){
    W cnt{},map{},a{};
    for(int i=0;i<m;++i)++cnt[w[i]];
    int u=0,v=c;
    map.fill(-1);
    for(int i=0;i<m;++i){
        int j=w[m-1-i];
        if(map[j]<0)map[j]=(cnt[j]==1?v++:u++);
        a[i]=map[j];
    }
    return a;
}
int nt,np,rp,emit,printlimit;
W t,p;
array<K,mx> ban,ctrl,tg,con;
I seen=0,steps=0,leaves=0,after=0,checked=0,found=0;
I hist[32][32]={};
K low(int n){return (1u<<n)-1;}
inline K change(K x){
    K orig=x;
    for(int j=m-1;j>=0;--j)if((x&con[j])==con[j])x^=tg[j];
    return x^orig;
}
void inspect(int w,K forced){
    ++leaves;
    for(int j=0;j<m;++j)con[j]=ctrl[p[j]];
    for(int i=0;i<m;++i){
        for(int j=i+1;j<m;++j){
            if(t[i]==t[j]&&p[i]==p[j])return;
            if((tg[j]&con[i])||(tg[i]&con[j]))break;
        }
    }
    ++after;
    if(w-popcount(forced)<goal)return;
    for(int j=0;j<rp;++j){
        K a=change(ctrl[j]);
        if(a){forced|=a|ctrl[j];if(w-popcount(forced)<goal)return;}
    }
    forced|=change(low(w));
    if(w-popcount(forced)<goal)return;
    // Test input-dependence of the vector of output corrections.
    K check=low(w)&~forced;
    for(K x=check;x;x&=x-1){
        K v=x&-x;
        K z=change(low(w)^v);
        forced|=z;
        if(z!=change(low(w)))forced|=v;
        if(w-popcount(forced)<goal)return;
    }
    ++checked;
    // Truth columns on all assignments. Gates read right-to-left.
    K all=low(w);
    for(K x=0;x<=all;++x){
        K a=change(x);
        forced|=a;
        for(K l=all&~(forced|x);l;l&=l-1){
            K s=l&-l;
            if(change(x|s)!=a)forced|=s;
        }
        if(w-popcount(forced)<goal)return;
    }
    int free=w-popcount(forced);
    ++found;++hist[w][free];
    if(emit&&found<=printlimit){
        cout<<"{\"g\":[";
        for(int j=0;j<m;++j){
            if(j)cout<<",";
            K e=con[j];
            cout<<"["<<t[j]<<","<<countr_zero(e)<<","<<countr_zero(e&(e-1))<<"]";
        }
        cout<<"],\"essential_mask\":"<<forced<<",\"free\":"<<free<<"}\n";
    }
}
void extend(int j,int w,K forced){
    ++steps;
    if(j==np){inspect(w,forced);return;}
    int slack=w-popcount(forced)+max(0,2*(rp-j))-goal;
    assert(slack>=0);
    // New labels are consecutive. Before all singleton pairs, only
    // introducing new labels keeps the full number of potential extras.
    for(int a=(j<rp&&slack==0?w:0);a<=w;++a)if(!(ban[j]&(1u<<a))){
        int bottom=a+1;
        if(j<rp&&slack==1&&a<w)bottom=w;
        for(int b=bottom;b<=max(w,a+1);++b)if(!(ban[j]&(1u<<b))){
            K e=(1u<<a)|(1u<<b);
            K heavier=j>=rp?forced|e:forced;
            int k=max(w,b+1);
            if(k-popcount(heavier)+max(0,2*(rp-j-1))<goal)continue;
            if(find(ctrl.begin(),ctrl.begin()+j,e)!=ctrl.begin()+j)continue;
            ctrl[j]=e;
            extend(j+1,k,heavier);
        }
    }
}
int main(int argc,char** argv){
    if(argc!=7){cerr<<"length minimum_extra stride offset emit_limit reversal\n";return 1;}
    m=stoi(argv[1]);goal=stoi(argv[2]);int stride=stoi(argv[3]),offset=stoi(argv[4]);
    printlimit=stoi(argv[5]);emit=printlimit>0;use_reverse=stoi(argv[6]);
    assert(m>=4&&m<=mx&&goal>=1&&stride>0&&offset>=0&&offset<stride);
    auto pats=generate();
    int row=0;
    for(auto T:pats){
        ++row;
        if(row%100==0)cerr<<"row "<<row<<"/"<<pats.size()<<" seen "<<seen<<" nodes "<<steps
                           <<" leaves "<<leaves<<" surviving "<<found<<endl;
        t=T.block;nt=T.count;
        auto rt=reverse_key(t,T.repeated);
        if(use_reverse&&rt<t)continue;
        for(int j=0;j<m;++j)tg[j]=1u<<t[j];
        for(auto P:pats){
            p=P.block;np=P.count;rp=P.repeated;
            if(T.repeated+2*rp<goal)continue;
            if(use_reverse&&rt==t&&reverse_key(p,rp)<p)continue;
            ban.fill(0);bool bad=false;
            for(int j=0;j<m;++j){
                if(j&&p[j-1]==p[j]&&t[j-1]==t[j]){bad=true;break;}
                ban[p[j]]|=tg[j];
            }
            if(bad||seen++%stride!=offset)continue;
            extend(0,nt,low(nt)^low(T.repeated));
        }
    }
    cout<<"{\"length\":"<<m<<",\"goal\":"<<goal<<",\"stride\":"<<stride
        <<",\"offset\":"<<offset<<",\"reverse\":"<<int(use_reverse)<<",\"limit\":"<<printlimit
        <<",\"partition_pairs\":"<<seen<<",\"nodes\":"<<steps<<",\"leaves\":"<<leaves
        <<",\"reduced\":"<<after<<",\"truth_checks\":"<<checked<<",\"survivors\":"<<found<<",\"bins\":[";
    bool comma=false;
    for(int i=0;i<32;++i)for(int j=0;j<32;++j)if(hist[i][j]){
        if(comma)cout<<",";comma=true;
        cout<<"["<<i<<","<<j<<","<<hist[i][j]<<"]";
    }
    cout<<"]}"<<endl;
}
