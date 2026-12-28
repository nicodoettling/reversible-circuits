// All natural partial orders. The next maximal element may sit over any ideal.
// Check first-set probabilities against a last element with integer arithmetic.
#include <cstdint>
#include <bit>
#include <algorithm>
#include <array>
#include <iostream>
#include <string>
#include <stdexcept>
using namespace std;
using Long=int64_t;
constexpr int N=9,S=1<<N,lcmH=2520;
int pred[N],succ[N],harm[N+1],sz[S];
int ideals[N+1][S],valid[S],total[S],bylast[S],initial[S],byfirst[S];
int stop_n;
struct Stats {
    Long cases=0,ratios=0,minimum=0,improved_fail=0;
    Long top=0,bot=1;
    string sample;
    void print(int n) const {
        cout<<"{\"n\":"<<n<<",\"orders\":"<<cases<<",\"last_checks\":"<<ratios
            <<",\"first_checks\":"<<minimum<<",\"stronger_failures\":"<<improved_fail
            <<",\"largest_scaled_drop\":["<<top<<','<<bot<<"],\"example\":\""<<sample<<"\"}"<<endl;
    }
} stats[N+1];
string witness(int m,int a,int y,int D) {
    string s;
    for(int i=0;i<m;++i) s+=to_string(pred[i])+".";
    return s+" A="+to_string(a)+" y="+to_string(y)+" D="+to_string(D);
}
void check_order(int n,int len) {
    Stats& out=stats[n];++out.cases;
    int mask=(1<<n)-1,D=0,lo=0,hi=0;
    for(int j=0;j<n;++j) {
        D=max(D,n-1-sz[pred[j]]-sz[succ[j]]);
        if(pred[j]==0) lo|=1<<j;
        if(succ[j]==0) hi|=1<<j;
    }
    int* ls=ideals[n];
    total[mask]=1;valid[mask]=0;
    for(int k=len-2;k>=0;--k) {
        int a=ls[k],next=0,t=0;
        for(unsigned b=mask^a;b;b&=b-1) {
            unsigned bit=b&(-b);
            if((pred[countr_zero(b)] & ~a)==0) {
                next|=bit;
                t+=total[a|bit];
            }
        }
        total[a]=t; valid[a]=next;
    }
    for(int k=0;k<len;++k) initial[ls[k]]=0;
    initial[0]=1;
    for(int k=0;k<len;++k) {
        int a=ls[k];
        for(unsigned b=valid[a];b;b&=b-1) initial[a|(b&(-b))]+=initial[a];
    }
    if(initial[mask]!=total[0]) throw logic_error("inconsistent extension count");
    for(unsigned z=lo;z;z&=z-1) {
        int x=z&(-z);
        for(int k=0;k<len;++k) byfirst[ls[k]]=0;
        byfirst[x]=1;
        for(int k=1;k<len;++k) {
            int a=ls[k];
            if(!(a&x)) continue;
            for(unsigned b=valid[a];b;b&=b-1) byfirst[a|(b&(-b))]+=byfirst[a];
            ++out.minimum;
            if(Long(total[x])*initial[a]*(sz[a]+D)<Long(byfirst[a])*total[0]*sz[a])
                throw logic_error("first comparison "+witness(n,a,countr_zero(z),D));
        }
    }
    for(unsigned z=hi;z;z&=z-1) {
        int y=z&(-z);
        bylast[mask^y]=1;
        for(int k=len-2;k>=0;--k) {
            int a=ls[k];
            if(a&y || (a^y)==mask) continue;
            int ways=0;
            for(unsigned b=valid[a]&~y;b;b&=b-1) ways+=bylast[a|(b&(-b))];
            bylast[a]=ways;
        }
        if(bylast[0]!=initial[mask^y]) throw logic_error("last comparison");
        for(int k=1;k<len-1;++k) {
            int a=ls[k]; if(a&y) continue;
            Long left=Long(bylast[a])*total[0],right=Long(bylast[0])*total[a];
            int i=sz[a];
            if(left*(n-i)>right*n) throw logic_error("upper "+witness(n,a,countr_zero(z),D));
            Long drop=(right-left)*(n-i);
            if(drop*lcmH>right*(i*lcmH+D*harm[i]))
                throw logic_error("lower "+witness(n,a,countr_zero(z),D));
            if(drop>right*D) ++out.improved_fail;
            ++out.ratios;
            if(D && drop>0 && __int128(drop)*out.bot>__int128(out.top)*right*D) {
                out.top=drop;out.bot=right*D;out.sample=witness(n,a,countr_zero(z),D);
            }
        }
    }
}
void recurse(int n,int len) {
    if(n) check_order(n,len);
    if(n==stop_n) return;
    int* ls=ideals[n]; int* after=ideals[n+1];
    copy(ls,ls+len,after);
    for(int i=0;i<len;++i) {
        int a=ls[i],end=len;
        pred[n]=a;
        for(unsigned b=a;b;b&=b-1) succ[countr_zero(b)]|=1<<n;
        for(int j=i;j<len;++j) if((ls[j]&a)==a) after[end++]=ls[j]|(1<<n);
        recurse(n+1,end);
        for(unsigned b=a;b;b&=b-1) succ[countr_zero(b)]^=1<<n;
    }
}
int main(int argc,char** argv) {
    if(argc!=2) return 1;
    stop_n=stoi(argv[1]);
    if(stop_n<1 || stop_n>N) return 2;
    for(int i=1;i<=N;++i) harm[i]=harm[i-1]+lcmH/i;
    for(int i=0;i<S;++i) sz[i]=popcount(unsigned(i));
    recurse(0,1);
    for(int n=1;n<=stop_n;++n) stats[n].print(n);
}
