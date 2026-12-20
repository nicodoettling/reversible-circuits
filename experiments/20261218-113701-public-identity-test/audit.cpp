#include "pattern.hpp"
// Exhaustive truth tables. No use of ANF evaluation in this check.
Quad concrete(const Pattern& m,const Pattern::Row& r,const vector<int>& names){
    Quad q;for(int j=0;j<4;++j)q[j]=m.g(names[r.w[3*j]],names[r.w[3*j+1]],names[r.w[3*j+2]]);
    return q;
}
void equal(const Gates& m,const int* a,const int* b){
    int names[40];fill_n(names,m.n,-1);int v=0;
    Gate w[8];
    for(int j=0;j<8;++j){
        auto t=m.letter[j<4?a[j]:b[j-4]];
        for(int i=0;i<3;++i){
            if(names[t[i]]==-1)names[t[i]]=v++;
            w[j][i]=names[t[i]];
        }
    }
    auto apply=[&](int x,int start){for(int i=start+3;i>=start;--i){
        auto [p,q,r]=w[i]; x^=((x>>p)&(x>>q)&1)<<r;
    }return x;};
    for(int x=0;x<(1<<v);++x)assert(apply(x,0)==apply(x,4));
}
int main(){
    Rng rng(81231);
    for(int n:{3,4,5}){
        Dense d(n);Pattern m(n);assert(m.total==d.total);
        u64 changed=0;
        for(int p=0;p<d.dd;++p){
            Quad q=d.decode(p);
            assert(m.size(q.data())==u64(d.size(q.data())));
            auto z=q;m.redraw(z.data(),rng);
            assert(d.group[d.encode(z.data())]==d.group[p]);changed+=z!=q;
        }
        cout<<"{\"case\":\"truth\",\"n\":"<<n<<",\"quadruples\":"<<d.dd<<",\"groups\":"<<d.cum.size()<<",\"changed\":"<<changed<<",\"identities\":"<<decimal(m.total)<<"}"<<endl;
    }
    Pattern m(26);long long checks=0,all=0;
    for(auto& z:m.blocks){
        Quad ref;
        for(int j:z.members){
            auto& r=m.reps[j];vector<int> names(r.wires,-1);
            for(int i=0;i<z.active;++i)names[r.canon[i]]=i;
            int k=z.active;for(int& x:names)if(x<0)x=k++;
            Quad a=concrete(m,r,names);
            if(j==z.members.front())ref=a;
            equal(m,ref.data(),a.data());++checks;
            // Each stated automorphism preserves the permutation.
            if(j==z.members.front())for(auto& u:z.autom){
                auto perm=names;for(int& x:perm)if(x<z.active)x=u[x];
                auto b=concrete(m,r,perm);equal(m,ref.data(),b.data());++checks;
            }
            // Determine active wire set directly by flipping each input on the truth table of the change.
            int used=0;vector<int> values(1<<r.wires);
            for(int x=0;x<(1<<r.wires);++x)used|=(values[x]=x^m.eval(a.data(),4,x));
            for(int x=0;x<(1<<r.wires);++x)for(int bit=0;bit<r.wires;++bit)
                if(values[x]!=values[x^(1<<bit)])used|=1<<bit;
            assert(used==(1<<z.active)-1);all+=values.size();
            int nu=m.size(a.data());assert(nu>0&&u64(nu)==z.mass*z.autom.size()/16);
            auto b=a;m.redraw(b.data(),rng);equal(m,b.data(),a.data());++checks;
        }
    }
    // Disjoint four-letter words must have exactly the 24 orders.
    Quad q={m.g(0,1,2),m.g(3,4,5),m.g(6,7,8),m.g(9,10,11)};
    assert(m.size(q.data())==24);
    Quad identity{0,0,0,0};
    Quad relay{m.g(3,4,5),m.g(6,5,7),m.g(3,4,5),m.g(6,5,7)};
    cout<<"{\"case\":\"templates\",\"n\":26,\"d\":"<<m.d<<",\"seed\":81231,\"identities\":"<<decimal(m.total)<<",\"comparisons\":"<<checks<<",\"states\":"<<all<<",\"relay_size\":"<<m.size(relay.data())<<",\"identity_size\":"<<m.size(identity.data())<<"}"<<endl;
}
