// Independent coverage by ordered graphs of control pairs.
// Build partitions as unordered sets of subsets. Name targets last.
// The gate action is evaluated in increasing order (inverse of the product).
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using Row=array<int,10>;
using LL=long long;
int size_m;
bool twins=true;
vector<Row> part;
int bit(int i){return 1<<i;}
int low(int x){return countr_zero(unsigned(x));}
int high(int x){return bit_width(unsigned(x))-1;}
void ensure(bool t){if(!t)throw runtime_error("invalid");}
// At each step, the block containing the first unused slot is chosen in full.
void divide(int todo,Row a={},int k=0){
    if(!todo){part.push_back(a);return;}
    int x=todo&-todo,others=todo^x;
    for(int u=others;u;u=(u-1)&others){
        for(int word=u+x;word;word&=word-1)a[low(word)]=k;
        divide(others^u,a,k+1);
    }
}
int classes(const Row& a){return *max_element(a.begin(),a.end())+1;}
bool representative(const Row& a){
    for(int shift=0;shift<size_m;++shift)for(int delta:{1,-1}){
        int next=1;
        Row index={};
        for(int k=0;k<size_m;++k){
            int &v=index[a[(shift+delta*k+size_m)%size_m]];
            if(!v)v=next++;
            if(v-1<a[k])return false;
            if(v-1>a[k])break;
        }
    }
    return true;
}
// If the two ends of an isolated edge first occurred together, use
// the lower named end first. A later edge cannot use both ends.
struct Graph{int n=0,delayed=0;Row edge={};};
vector<Graph> shapes[6];
// All possibilities for an ordered sequence of distinct two-element subsets.
void graphs(Graph g={},int k=0){
    shapes[k].push_back(g);
    if(k==size_m/2)return;
    for(int i=0;i<g.n+2;++i){
        for(int j=0;j<i;++j){
            if(i==g.n+1&&j!=g.n)continue;
            int edge=bit(i)+bit(j);
            if(twins&&(g.delayed&edge))continue;
            if(find(g.edge.begin(),g.edge.begin()+k,edge)!=g.edge.begin()+k)continue;
            Graph h=g;
            h.n=max(h.n,i+1);
            h.edge[k]=edge;
            h.delayed&=~(edge<<1);
            if(j==g.n)h.delayed|=bit(i);

            graphs(h,k+1);
        }
    }
}
struct Totals{LL assigned=0,passed=0,table=0,hit=0;};
Totals total[16];
struct Frame{
    int ne,nv,nt;
    Row p,t,controls,targets,forbidden,node,edges;
    bool acts(int x) const {
        int initial=x;
        for(int i=0;i<size_m;++i)
            x^=( (x&controls[i])==controls[i] ) ? targets[i] : 0;
        return initial!=x;
    }
    void test(int w){
        auto &z=total[w];
        ++z.assigned;
        // Test the all-ones input before scanning open arcs.
        int v=bit(w)-1;
        for(int i=0;i<size_m;++i){
            int r=node[t[i]];
            v^=((v&controls[i])==controls[i])?r:0;
        }
        if(v!=bit(w)-1)return;

        // An identical letter pair is cancellable when either open arc
        // between its endpoints consists entirely of commuting gates.
        for(int i=0;i<size_m;++i)targets[i]=node[t[i]];
        for(int i=0;i<size_m;++i)for(int j=0;j<i;++j){
            if(controls[i]!=controls[j]||targets[i]!=targets[j])continue;
            bool outside=false,inside=false;
            for(int k=0;k<size_m;++k){
                if((controls[i]&targets[k])||(targets[i]&controls[k])){
                    if(j<k&&k<i)inside=true;
                    else outside=true;
                }
            }
            if(!outside||!inside)return;
        }
        ++z.passed;

        for(int i=0;i<ne;++i)if(acts(edges[i]))return;
        ++z.table;
        for(int x=0;x<bit(w);++x)if(acts(x))return;
        ++z.hit;
        cout<<"{\"kind\":\"remaining\",\"m\":"<<size_m<<",\"wires\":"<<w<<",\"gates\":[";
        for(int i=0;i<size_m;++i){
            if(i)cout<<",";
            cout<<"["<<low(controls[i])<<","<<high(controls[i])<<","<<low(targets[i])<<"]";
        }
        cout<<"]}"<<endl;
    }
    void assign(int k,int available,int w){
        if(k==nt){test(w);return;}
        for(int s=available&~forbidden[k];s;s&=s-1){
            node[k]=s&-s;
            assign(k+1,available^node[k],w);
        }
        node[k]=bit(w);
        assign(k+1,available,w+1);
    }
    void run(const Graph& g){
        nv=g.n;edges=g.edge;
        for(int i=0;i<size_m;++i)controls[i]=edges[p[i]];
        for(int j=0;j<nt;++j)forbidden[j]=0;
        for(int i=0;i<size_m;++i)forbidden[t[i]]|=controls[i];
        assign(0,bit(nv)-1,nv);
    }
};
void run(int stride,bool quotient){
    part.clear();for(auto& x:shapes)x.clear();
    divide(bit(size_m)-1);graphs();
    Frame f={};
    LL classes_used=0,passed=0,graphs_used=0;
    for(auto &e:part){
        if(quotient&&!representative(e))continue;
        f.ne=classes(e);f.p=e;
        ++classes_used;
        for(auto &q:part){
            bool square=false;
            for(int i=0;i<size_m;++i){
                int j=(i+1)%size_m;
                if(e[i]==e[j]&&q[i]==q[j]){square=true;break;}
            }
            if(square)continue;
            ++passed;
            if(passed%stride)continue;
            f.t=q;f.nt=classes(q);
            for(auto &g:shapes[f.ne]){f.run(g);++graphs_used;}
        }
        if(classes_used%25==0){
            LL assigned=0,hit=0;
            for(auto z:total){assigned+=z.assigned;hit+=z.hit;}
            cerr<<"m "<<size_m<<" kept "<<classes_used<<" pairs "<<passed<<" frames "<<graphs_used<<" trials "<<assigned<<" remaining "<<hit<<endl;
        }
    }
    cout<<"{\"kind\":\"pairs\",\"m\":"<<size_m<<",\"parts\":"<<part.size()<<",\"controls\":"<<classes_used<<",\"graphs\":"<<shapes[size_m/2].size()<<",\"pairs\":"<<passed<<",\"stride\":"<<stride<<",\"frames\":"<<graphs_used<<"}"<<endl;
    for(int w=3;w<=3*size_m/2;++w){
        auto &z=total[w];
        cout<<"{\"kind\":\"stats\",\"m\":"<<size_m<<",\"wires\":"<<w<<",\"assigned\":"<<z.assigned<<",\"passed\":"<<z.passed<<",\"tables\":"<<z.table<<",\"remaining\":"<<z.hit<<"}"<<endl;
        z={};
    }
}
int main(int argc,char** argv){
    ensure(argc==5);
    int end=stoi(argv[2]),stride=stoi(argv[3]),quotient=stoi(argv[4]);
    for(size_m=stoi(argv[1]);size_m<=end;size_m+=2){
        twins=quotient>1;
        ensure(size_m>=4&&size_m<=10&&size_m%2==0&&stride>=1);
        run(stride,quotient);
    }
}
