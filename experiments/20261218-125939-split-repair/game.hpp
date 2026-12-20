#pragma once
#include "../20261218-113701-public-identity-test/pattern.hpp"
using Word=vector<int>;
struct Task {
    Pattern full{26},data{25};
    int a=full.g(3,4,5),c=full.g(6,5,7),e=full.g(3,4,8),d=full.g(6,8,7);
    int r=full.g(7,2,1),s=full.g(7,1,0);
    Word center{r,s,r,s},u{a,c,a,c},v{e,d,e,d};
    int toData(int l){
        auto [p,q,t]=full.letter[l];
        assert(min({p,q,t})>0);
        return data.g(p-1,q-1,t-1);
    }
    int toFull(int l){
        auto [p,q,t]=data.letter[l];
        return full.g(p+1,q+1,t+1);
    }
    Task(){full.verify(u,v);full.verify(center,{full.g(7,2,0)});}
    Word path(int size){
        Word w;
        for(int j=0;j<size;++j)w.push_back(full.g(1,2+j%24,2+(j+1)%24));
        return w;
    }
    Word start(const Word& P,const Word& Q,const Word& x,const Word& y){
        Word w;
        w.insert(w.end(),Q.rbegin(),Q.rend());
        w.insert(w.end(),x.rbegin(),x.rend());
        w.insert(w.end(),P.rbegin(),P.rend());
        w.insert(w.end(),center.begin(),center.end());
        for(auto ptr:{&P,&y,&Q})w.insert(w.end(),ptr->begin(),ptr->end());
        return w;
    }
    Word refresh(Word z,Rng& rng){
        assert(z.size()==4);
        for(int& i:z)i=toData(i);
        data.redraw(z.data(),rng);
        for(int& i:z)i=toFull(i);
        return z;
    }
    void run(Word& w,Rng& rng,int until=0){
        int m=w.size()*2;
        w.resize(m,0);
        int T=until?until:m*m*m;
        auto initial=w;
        for(int t=0;t<T;++t){
            int i=rng.pick(2*(m-3));
            if(i<m-3)full.redraw(w.data()+i,rng);
        }
        full.verify(w,initial);
    }
    bool has(const Word& w,const Word& x){
        return count(w.begin(),w.end(),x[0])||count(w.begin(),w.end(),x[1]);
    }
};
