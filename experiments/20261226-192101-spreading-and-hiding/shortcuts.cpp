// Optional derived rules for independent five-letter proofs. Recheck every step.
#define NINE
#define SINGLE
#include "paths.cpp"

int main(int argc,char** argv){
    if(argc!=7)return 1;
    setup();
    ifstream in(argv[1]);check(in.is_open(),"input");
    ifstream given(argv[2]);check(given.is_open(),"previous paths");
    string line;
    int width=stoi(argv[3]),slots=stoi(argv[4]),cap=stoi(argv[5]),limit=stoi(argv[6]);
    int k=0;
    vector<int> peak(50001,7);
    vector<array<int,5>> bycut(50001);
    vector<tuple<int,int,W>> wait;
    while(getline(given,line)){
        istringstream g(line);int id,c,w;
        g>>id>>c>>w;string t;
        while(g>>t){
            // The input can contain 19-letter words, beyond the search type.
            // Every word has odd length, and 2^120 has 37 decimal digits.
            P u=0;int sz=17;
            if(t.size()<37){
                for(char ch:t)u=u*10+ch-'0';
                sz=len(u);
            }
            bycut[id][c]=max(bycut[id][c],sz);peak[id]=max(peak[id],sz);
        }
    }
    while(getline(in,line)){
        if(line.find("remaining\"")!=9)continue;
        auto v=get_ints(line);int m=v[0],w=v[1];check(int(v.size())==2+3*m,"parse");
        W a;for(int j=0;j<m;++j)a.push_back({v[2+3*j],v[3+3*j],v[4+3*j]});
        if(m<=8){register_rel(a,w);continue;}
        ++k;
        if(w>width)continue;
        if(peak[k]>cap){
            for(int j=0;j<5;++j){
                if(bycut[k][j]>cap)wait.emplace_back(k,j,a);
                rotate(a.begin(),a.begin()+1,a.end());
            }
            continue;
        }
        // All cuts of these words have certificates at the smaller cap.
        for(int rev=0;rev<2;++rev){
            reverse(a.begin(),a.end());
            for(int rot=0;rot<10;++rot){
                rotate(a.begin(),a.begin()+1,a.end());
                for(int c=3;c<=7;++c)make(a,10,c,w);
            }
        }
    }
    cerr<<"rules "<<rules.size()<<" queries "<<wait.size()<<endl;
    for(auto& [id,c,w]:wait){
        auto old=visits;
        P u=encode(w,0,5),v=rev(encode(w,5,10));
        auto p=solve(u,v,limit,width,slots);
        cout<<id<<" "<<c;for(P z:p)cout<<" "<<z;cout<<endl;
        cerr<<"id "<<id<<" cut "<<c<<" nodes "<<p.size()<<" expanded "<<visits-old<<endl;
    }
}
