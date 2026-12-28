#define REUSE_TABLE
#include "cosets.cpp"
#include <bit>
string alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZabcd";
vector<int> supports;
vector<P> all;
void generate(){
    for(int t=0;t<5;++t)for(int a=0;a<5;++a)for(int b=a+1;b<5;++b)if(t!=a&&t!=b){
        P q=id();int m=(1<<a)|(1<<b);
        for(int i=0;i<32;++i)if((i&m)==m)q[i]^=1<<t;
        all.push_back(q);supports.push_back(m|(1<<t));
    }
}
int main(int argc,char** argv){
    if(argc!=6){cerr<<"order k local lookahead cap\n";return 1;}
    generate();string order=argv[1];int d=order.size(),k=stoi(argv[2]),loc=stoi(argv[3]),mode=stoi(argv[4]),cap=stoi(argv[5]);
    check(int(set<char>(order.begin(),order.end()).size())==d&&d<=12,"order");
    for(char c:order)gen.push_back(all.at(alphabet.find(c)));
    auto r=make_rel(d);
    if(loc){
        set<Word> more;
        // The four-wire result supplies all parity-even identities avoiding one wire.
        for(int i=0;i<5;++i){
            Word gs;
            for(int j=0;j<d;++j)if(!(supports[alphabet.find(order[j])]&(1<<i)))gs.push_back(j);
            map<pair<P,int>,Word> names;
            deque<pair<P,int>> q;
            names[{id(),0}]={};q.push_back({id(),0});
            while(!q.empty()){
                auto x=q.front();q.pop_front();
                for(int g:gs){
                    Word w=names[x];w.push_back(g);
                    auto y=make_pair(mul(x.first,gen[g]),1-x.second);
                    if(names.emplace(y,w).second){q.push_back(y);continue;}
                    auto& z=names[y];
                    w.insert(w.end(),z.rbegin(),z.rend());
                    while(w.size()>=2&&w[0]==w.back()){w.erase(w.begin());w.pop_back();}
                    bool red=true;
                    for(size_t t=1;t<w.size();++t)if(w[t]==w[t-1])red=false;
                    if(red&&w.size()>8)more.insert(dihedral(w));
                }
                check(names.size()<=50000,"subgroup cap");
            }
            cerr<<"exclude "<<i<<" size "<<names.size()<<" new rel "<<more.size()<<endl;
        }
        for(const auto& w:more){check(product(w)==id()&&w.size()%2==0,"identity");r.push_back(w);}
    }
    cerr<<"relations "<<r.size()<<endl;
    Table t(d,cap);
    try{t.compute(r,k,mode);}
    catch(exception& e){cerr<<e.what()<<" names "<<t.defs+1<<" merged "<<t.drops<<endl;return 3;}
    cout<<"{\"order\":\""<<order<<"\",\"mode\":"<<mode<<",\"d\":"<<d<<",\"k\":"<<k
        <<",\"extra\":"<<loc<<",\"relators\":"<<r.size()<<",\"names\":"<<t.defs+1
        <<",\"merged\":"<<t.drops<<",\"bound\":"<<t.defs+1-t.drops<<",\"scans\":"<<t.scans;
    if(k==0){
        string w="aVYXYXaXYXYV";
        int pos=1;
        for(char g:w){int j=order.find(g);check(j>=0&&j<d,"word");pos=t.go(pos,j);}
        cout<<",\"control_commutes\":"<<(pos==1);
    }
    cout<<"}"<<endl;
}
