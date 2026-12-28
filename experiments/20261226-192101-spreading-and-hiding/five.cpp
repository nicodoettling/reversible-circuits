// Cover all short even relators up to naming and dihedral symmetry.
// Distinguish the role of a target from the two control names in one letter.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using LL=long long;
constexpr int mx=10;
int stride;
using W=array<int,mx>;
int m,nt,np,least;
W t,p,f,c,tf,cf,ban;
struct Facts{LL count=0,square=0,probes=0,solid=0,entries=0;};
Facts stats[16];
bool trace=true,dihed=true;
void check(bool b,const char* s){if(!b)throw runtime_error(s);}
vector<W> partitions(){
    W a={},cnt={};vector<W> res;
    auto rec=[&](auto& rec,int k,int w)->void{
        if(k==m){res.push_back(a);return;}
        for(int j=0;j<=w;++j){
            a[k]=j;cnt[j]++;
            int u=max(w,j+1),ones=count(cnt.begin(),cnt.begin()+u,1);
            if(ones<=m-k-1)rec(rec,k+1,u);
            cnt[j]--;
        }
    };
    rec(rec,0,0);return res;
}
W reset(W a){W b={},y;y.fill(-1);int w=0;for(int j=0;j<m;++j){if(y[a[j]]<0)y[a[j]]=w++;b[j]=y[a[j]];}return b;}
bool minimal(){
    if(!dihed)return true;
    for(int h:{1,-1})for(int z=0;z<m;++z){
        W a={},b={};
        for(int j=0;j<m;++j){int k=(z+m+h*j)%m;a[j]=t[k];b[j]=p[k];}
        a=reset(a);if(a<t||(a==t&&reset(b)<p))return false;
    }
    return true;
}
bool commutes(int i,int j){return !(tf[i]&cf[j])&&!(tf[j]&cf[i]);}
bool acts(int x){
    int u=x;
    for(int j=m-1;j>=0;--j)if((x&cf[j])==cf[j])x^=tf[j];
    return x!=u;
}
void record(const char* type,int n){
    cout<<"{\"kind\":\""<<type<<"\",\"m\":"<<m<<",\"wires\":"<<n<<",\"gates\":[";
    for(int j=0;j<m;++j){
        if(j)cout<<",";
        int a=countr_zero(unsigned(cf[j])),b=countr_zero(unsigned(cf[j]^(1<<a)));
        cout<<"["<<a<<","<<b<<","<<t[j]<<"]";
    }
    cout<<"]}"<<endl;
}
void inspect(int n){
    Facts& a=stats[n];++a.count;
    for(int j=0;j<m;++j)cf[j]=c[p[j]];
    for(int j=0;j<m;++j){
        for(int k=1;k<m;++k){
            int h=(j+k)%m;
            if(t[j]==t[h]&&p[j]==p[h]){++a.square;return;}
            if(!commutes(j,h))break;
        }
    }
    for(int j=0;j<np;++j)if(acts(c[j]))return;
    if(acts((1<<n)-1))return;
    ++a.probes;
    for(int x=0;x<(1<<n);++x)if(acts(x))return;
    ++a.solid;a.entries+=1<<n;
    if(trace)record("remaining",n);
}
void pairs(int j,int w){
    if(j==np){if(w>=least)inspect(w);return;}
    if(w+2*(np-j)<least)return;
    for(int a=0;a<=w;++a)if(!(ban[j]&(1<<a)))
        for(int b=a+1;b<=max(w,a+1);++b)if(!(ban[j]&(1<<b))){
            c[j]=(1<<a)|(1<<b);
            if(find(c.begin(),c.begin()+j,c[j])==c.begin()+j)
                pairs(j+1,max(w,b+1));
        }
}
void run(){
    vector<W> ps=partitions();LL visited=0,viable=0;
    int row=0;
    for(auto x:ps){
        ++row;
        if(row%500==0){
            LL tests=0,remaining=0;for(auto a:stats){tests+=a.count;remaining+=a.solid;}
            cerr<<"m "<<m<<" row "<<row<<" visited "<<visited<<" trials "<<tests<<" remaining "<<remaining<<endl;
        }
        for(auto y:ps){
        t=x;p=y;
        if(!minimal())continue;
        ++visited;bool bad=false;
        nt=*max_element(t.begin(),t.end())+1;np=*max_element(p.begin(),p.end())+1;
        ban.fill(0);
        for(int j=0;j<m;++j){
            int k=(j+1)%m;
            if(t[j]==t[k]&&p[j]==p[k]){bad=true;break;}
            tf[j]=1<<t[j];ban[p[j]]|=tf[j];
        }
        if(bad||nt+2*np<least)continue;
        ++viable;if(viable%stride==0)pairs(0,nt);
        }
    }
    cout<<"{\"kind\":\"slots\",\"m\":"<<m<<",\"partitions\":"<<ps.size()<<",\"trials\":"<<visited
        <<",\"viable\":"<<viable<<",\"dihedral\":"<<int(dihed)<<"}"<<endl;
    for(int n=least;n<=3*m/2;++n){
        auto a=stats[n];
        cout<<"{\"kind\":\"summary\",\"m\":"<<m<<",\"wires\":"<<n<<",\"count\":"<<a.count
            <<",\"square\":"<<a.square<<",\"probes\":"<<a.probes
            <<",\"remaining\":"<<a.solid<<",\"truth_entries\":"<<a.entries<<"}"<<endl;
        stats[n]={};
    }
}
int main(int argc,char** argv){
    if(argc!=6)return 1;
    stride=stoi(argv[4]);
    least=stoi(argv[1]);dihed=stoi(argv[2]);trace=stoi(argv[3]);
    check(least>=3&&least<=12,"width");
    int start=stoi(argv[5]);
    for(m=start;m<=((start%2 && start<9)?7:mx);m+=2)run();
}
