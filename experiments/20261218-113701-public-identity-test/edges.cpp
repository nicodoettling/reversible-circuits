#include "pattern.hpp"
void run(Pattern& m,int k,int trials,u64 seed,string kind){
    int n=m.n,M=2*k;
    assert(n>=10&&k%2==0&&k>=16);
    Rng rng(seed);
    int a=m.g(3,4,5),b=m.g(3,5,4);
    int c=m.g(6,5,7),e=m.g(3,4,8),f=m.g(6,8,7);
    vector<int> u{a,c,a,c},v{e,f,e,f};
    bool braid=kind.find("braid")!=string::npos;
    bool direct=kind.find("direct")!=string::npos;
    bool cycle=kind.find("cycle")!=string::npos;
    if(braid){u={a,b,a};v={b,a,b};}
    if(direct){
        int l=m.g(3,4,9),r=m.g(6,9,7);
        for(int x:{r,l,r,l}){u.push_back(x);v.push_back(x);}
        m.verify(u,{});
    }
    u.resize(M,0);v.resize(M,0);
    if(cycle)for(int j=8;j<k-8;++j)u[j]=v[j]=m.g(0,1+j%(n-1),1+(j+1)%(n-1));
    m.verify(u,v);
    u64 T=u64(M)*M*M;
    vector<u64> times{0,u64(M),u64(M)*M,T/8,T};
    array<array<int,5>,2> counts{};
    for(int rep=0;rep<trials;++rep)for(int y=0;y<2;++y){
        vector<int> w=y?v:u;
        u64 t=0;
        for(int q=0;q<5;++q){
            for(;t<times[q];++t){
                unsigned i=rng.pick(2*(M-3));
                if(i<unsigned(M-3))m.redraw(w.data()+i,rng);
            }
            int ca=count(w.begin(),w.end(),a);
            counts[y][q]+=braid?(ca%2==0):(ca||count(w.begin(),w.end(),c));
        }
        m.verify(u,w);
    }
    cout<<"{\"case\":\"selected\",\"n\":"<<n<<",\"k\":"<<k<<",\"mode\":\""<<kind<<"\",\"trials_per_arm\":"<<trials<<",\"seed\":"<<seed<<",\"records\":[";
    for(int q=0;q<5;++q){
        if(q)cout<<",";
        cout<<"["<<times[q]<<","<<counts[0][q]<<","<<counts[1][q]<<"]";
    }cout<<"]}"<<endl;
}
int main(int argc,char** argv){
    assert(argc>=6);
    Pattern m(stoi(argv[1]));for(int j=5;j<argc;++j)run(m,stoi(argv[2]),stoi(argv[3]),stoull(argv[4])+j-5,argv[j]);
}
