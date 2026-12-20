#include "../20261218-113701-public-identity-test/pattern.hpp"

using Word=vector<int>;
struct Trial:Pattern {
    int L,M,r;
    Rng rng;
    Trial(int n,int length,u64 seed):Pattern(n),L(length),M(2*L+5),r(L+1),rng(seed) {
        assert(n>=9&&length%2==0);
    }
    Word fresh(int m) {
        Word w(m);
        for(int& h:w)h=rng.pick(d);
        return w;
    }
    void walk(Word& w){
        u64 m=w.size();
        auto old=w;
        for(u64 j=0;j<m*m*m;++j){
            u64 i=rng.pick(2*(m-3));
            if(i<m-3)redraw(w.data()+i,rng);
        }
        verify(w,old);
    }
    Word link(const Word& a,int gate,const Word& b){
        Word w(a.rbegin(),a.rend());
        w.push_back(gate);w.insert(w.end(),4,0);
        w.insert(w.end(),b.begin(),b.end());
        assert(int(w.size())==M);
        walk(w);
        return w;
    }
    bool commute(int i,int j)const{
        auto [a,b,c]=letter[i];
        auto [p,q,t]=letter[j];
        return c!=p&&c!=q&&t!=a&&t!=b;
    }
    bool front(int x,const Word& w)const{
        for(auto h:w){
            if(h==x)return true;
            if(!commute(x,h))return false;
        }
        return false;
    }
    bool has(int x,int y,const Word& w)const {
        return find(w.begin(),w.end(),x)!=w.end()||find(w.begin(),w.end(),y)!=w.end();
    }
    void batch(int N,u64 seed){
        int a=g(3,4,5),c=g(6,5,7),e=g(3,4,8),f=g(6,8,7);
        Word input[2]={{a,c,a,c},{e,f,e,f}};
        verify(input[0],input[1]);
        int A_hits=0,A_front=0,rs[3]={},bs=0,all[2]={},one[2]={};
        int blockers=0;
        for(int j=0;j<d;++j)blockers+=!commute(j,0);
        for(int k=0;k<N;++k){
            auto u=fresh(r);
            int x=u[0];
            walk(u);
            A_hits+=has(x,x,u);A_front+=front(x,u);
            vector<int> p(n);iota(p.begin(),p.end(),0);
            for(int j=0;j<6;++j)swap(p[j],p[j+rng.pick(n-j)]);
            // A relay and a fresh independent element of its local fiber.
            int b1=g(p[0],p[1],p[2]),b2=g(p[3],p[2],p[4]);
            if(rng.pick(2))swap(b1,b2);
            Quad q={b1,b2,b1,b2},v=q;
            assert(size(q.data())==6*u64(n-4));
            redraw(v.data(),rng);
            assert(v[0]==v[2]&&v[1]==v[3]);
            int i=rng.pick(M-3);
            auto w=fresh(M);
            copy(q.begin(),q.end(),w.begin()+i);
            walk(w);
            rs[1+int(has(b1,b2,w))-int(has(v[0],v[1],w))]++;
            // Conditional on a braid followed by a disjoint fourth letter.
            if(p[1]>p[2])swap(p[1],p[2]);
            int j=g(p[0],p[1],p[2]),l=g(p[0],p[2],p[1]),d0=g(p[3],p[4],p[5]);
            verify({j,l,j,d0},{l,j,l,d0});
            q=rng.pick(2)?Quad{j,l,j,d0}:Quad{l,j,l,d0};
            i=rng.pick(M-3);
            w=fresh(M);
            copy(q.begin(),q.end(),w.begin()+i);
            int parity=count(w.begin(),w.end(),j)%2;
            walk(w);
            bs+=parity==(count(w.begin(),w.end(),j)%2);
            // Exact marginal of the compiler. Outside factors are not read.
            for(int b:{0,1}){
                Word s=fresh(L),first=s,joined;
                bool seen=false;
                for(int pos=0;pos<4;++pos){
                    auto t=fresh(L);
                    auto z=link(s,input[b][pos],t);
                    joined.insert(joined.end(),z.begin(),z.end());
                    seen|=has(a,c,z);
                    if(!pos)one[b]+=seen;
                    s=t;
                }
                Word target(first.rbegin(),first.rend());
                target.insert(target.end(),input[0].begin(),input[0].end());
                target.insert(target.end(),s.begin(),s.end());
                verify(joined,target);
                all[b]+=seen;
            }
        }
        cout<<"{\"seed\":"<<seed<<",\"N\":"<<N<<",\"L\":"<<L<<",\"n\":"<<n
          <<",\"d\":"<<d<<",\"blockers\":"<<blockers<<",\"any\":"<<A_hits<<",\"front\":"<<A_front
          <<",\"relay\":["<<rs[0]<<","<<rs[1]<<","<<rs[2]<<"],\"braid\":"<<bs
          <<",\"all\":["<<all[0]<<","<<all[1]<<"],\"one\":["<<one[0]<<","<<one[1]<<"]}\n";
    }
};
#ifndef EXPOSED_LIBRARY
int main(int argc,char** argv){
    assert(argc==4);
    u64 seed=stoull(argv[1]);
    Trial model(26,atoi(argv[2]),seed);
    model.batch(atoi(argv[3]),seed);
}
#endif
