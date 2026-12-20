#include "../20261218-113701-public-identity-test/pattern.hpp"

using Word=vector<int>;
struct Instance : Pattern {
    int length;
    Word five;
    Instance(int n,int L):Pattern(n),length(L) {
        int a=g(0,1,2),b=g(0,2,3),t=g(0,1,3);
        five={a,b,a,b,t};
        verify(five,{});
    }
    Word random_word(int l, Rng& rng) {
        Word w(l);
        for(int& h:w)h=rng.pick(d);
        return w;
    }
    Word link(const Word& a,Word h,const Word& c,Rng& rng) {
        Word block=h;
        if(block.size()==4)redraw(block.data(),rng);
        if(block.size()%2)block.insert(block.end(),five.begin(),five.end());
        assert(block.size()<=8 && block.size()%2==0);
        block.resize(8,0);
        verify(h,block);
        Word output(a.rbegin(),a.rend());
        output.insert(output.end(),block.begin(),block.end());
        output.insert(output.end(),c.begin(),c.end());
        return output;
    }
    void run(Word& w,Rng& rng) {
        auto original=w;
        const u64 m=w.size();
        for(u64 j=0;j<m*m*m;++j){
            u64 i=rng.pick(2*(m-3));
            if(i<m-3)redraw(w.data()+i,rng);
        }
        verify(w,original);
    }
    void experiment(u64 seed,int count) {
        Rng rng(seed);
        for(int b:{0,1}) {
            int before[4]={}, after[4]={},first=0;
            for(int j=0;j<count;++j) {
                Word a=random_word(length,rng);
                Word s=random_word(length,rng);
                Word c=random_word(length,rng);
                int x=rng.pick(d);
                Word h=random_word(rng.pick(4),rng);
                Word u=b?Word{}:Word{x};
                Word v=h;
                if(b)v.insert(v.begin(),x);
                Word left=link(a,u,s,rng),right=link(s,v,c,rng);
                auto event=[&]{
                    return int(find(left.begin(),left.end(),x)!=left.end())+
                           2*int(find(right.begin(),right.end(),x)!=right.end());
                };
                first+=left[length]==x;
                ++before[event()];
                run(left,rng);run(right,rng);
                ++after[event()];
                Word forward{x};
                forward.insert(forward.end(),a.begin(),a.end());
                forward.insert(forward.end(),left.begin(),left.end());
                Word backward=right;
                backward.insert(backward.end(),c.rbegin(),c.rend());
                backward.insert(backward.end(),h.rbegin(),h.rend());
                Word expect=s;
                if(b)expect.insert(expect.begin(),x);
                verify(forward,expect);
                reverse(expect.begin(),expect.end());
                verify(backward,expect);
            }
            auto dump=[](int* bins){
                cout<<"["<<bins[0]<<","<<bins[1]<<","<<bins[2]<<","<<bins[3]<<"]";
            };
            cout<<"{\"seed\":"<<seed<<",\"n\":"<<n<<",\"L\":"<<length<<",\"b\":"<<b
                <<",\"count\":"<<count<<",\"first\":"<<first<<",\"before\":";
            dump(before);cout<<",\"after\":";dump(after);cout<<"}\n";
        }
    }
};
int main(int argc,char** argv){
    assert(argc==4);
    Instance sample(26,atoi(argv[2]));
    sample.experiment(stoull(argv[1]),atoi(argv[3]));
}
