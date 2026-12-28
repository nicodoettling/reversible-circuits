// Read unresolved cuts on standard input, try again with additional space.
#define NINE
#include "paths.cpp"
int main(int argc,char** argv){
    if(argc!=6){cerr<<"file limit width-floor slots allowed-extra-targets (-1 unrestricted)\n";return 1;}
    setup();string path=argv[1];ifstream in(path);check(in.is_open(),"input");
    int limit=stoi(argv[2]),floor_w=stoi(argv[3]),slots=stoi(argv[4]);
    check((slots==7||slots==9||slots==11)&&floor_w<=maxwidth,"parameters");
    string line;int work=0,good=0;
    vector<pair<int,W>> jobs(1);
    while(getline(in,line)){
        if(line.find("remaining\"")!=9)continue;
        auto v=get_ints(line);int m=v[0],w=v[1];check(int(v.size())==2+3*m,"parse");
        W a;for(int j=0;j<m;++j)a.push_back({v[2+3*j],v[3+3*j],v[4+3*j]});
        if(m<=8)register_rel(a,w);
        else jobs.emplace_back(w,a);
    }
    int id,cut,w;
    while(cin>>id>>cut>>w){
        auto [n,a]=jobs.at(id);check(n==w&&w<=maxwidth,"width");
        rotate(a.begin(),a.begin()+cut,a.end());
        P u=encode(a,0,5),v=rev(encode(a,5,10));
        auto old=visits;
        targetMask=0;
        if(stoi(argv[5])>=0){
            for(auto g:a)targetMask|=1<<g.t;
            int left=stoi(argv[5]);
            for(int k=0;k<max(w,floor_w)&&left;++k){
                int j=(w+k)%max(w,floor_w);
                if(!(targetMask>>j&1)){targetMask|=1<<j;--left;}
            }
        }
        auto p=solve(u,v,limit,max(w,floor_w),slots);
        ++work;
        if(!p.empty())++good;
        cout<<id<<" "<<cut<<" "<<w;
        for(P x:p)cout<<" "<<x;
        cout<<endl;
        if(work%50==0||work<10||p.empty())
            cerr<<id<<" "<<cut<<" "<<w<<" attempts "<<work<<" proved "<<good<<" nodes "<<p.size()
                <<" this "<<visits-old<<" visits "<<visits<<endl;
    }
    cerr<<"total "<<work<<" proved "<<good<<" visits "<<visits<<endl;
}
