// Optional constrained trial for short conjugation identities above five wires.
#define NINE
#include "paths.cpp"
P asword(string s){
    W w;check(s.size()%3==0,"word");
    for(size_t j=0;j<s.size();j+=3)w.push_back({s[j]-'0',s[j+1]-'0',s[j+2]-'0'});
    return encode(w,0,w.size());
}
int main(int argc,char** argv){
    if(argc!=4)return 1;
    setup();string path=argv[1];ifstream in(path);check(in.is_open(),"input");
    int limit=stoi(argv[2]),width=stoi(argv[3]);
    string line;
    while(getline(in,line)){
        if(line.find("remaining\"")!=9)continue;
        auto v=get_ints(line);int m=v[0],w=v[1];check(int(v.size())==2+3*m,"parse");
        if(m>8)break;
        W a;for(int j=0;j<m;++j)a.push_back({v[2+3*j],v[3+3*j],v[4+3*j]});
        register_rel(a,w);
    }
    int id,slots;string a,b;
    while(cin>>id>>slots>>targetMask>>a>>b){
        P u=asword(a),v=asword(b);
        auto old=visits;
        auto p=solve(u,v,limit,width,slots);
        cout<<id;
        for(P x:p)cout<<" "<<x;
        cout<<endl;
        cerr<<"id "<<id<<" nodes "<<p.size()<<" this "<<visits-old<<" visits "<<visits<<endl;
    }
}
