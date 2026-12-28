// All widths by literal moves on a bounded number of names, modulo unused names.
// The proof in seven.tex gives a generating family of moves at each width.
#define NINE
#include "paths.cpp"
#include <memory>
#include <deque>
using Word=array<uint16_t,9>;
using Key=unsigned __int128;
int m,universe,capacity,source;
deque<int> parents;
int parent=-1;
long long trials=0;
long long bins[17][7]={};
int letter(int t,int a,int b){
    return (t<<8)|(min(a,b)<<4)|max(a,b);
}
int target(int l){return l>>8;}
int lo(int l){return (l>>4)&15;}
int hi(int l){return l&15;}
int reserveLetter=letter(0,2,3);
bool comm(int a,int b){
    return target(a)!=lo(b)&&target(a)!=hi(b)&&target(b)!=lo(a)&&target(b)!=hi(a);
}
int renamed(int x,const int* d){
    return letter(d[target(x)],d[lo(x)],d[hi(x)]);
}
Word unpack(Key u){
    Word w={};
    for(int j=0;j<m;++j){w[j]=int(u&4095);u>>=12;}
    return w;
}
Key encode_full(const Word& w){
    Key z=0;
    for(int j=m-1;j>=0;--j)z=(z<<12)+w[j];
    return z;
}
Key canonical(const Word& w,int& width,int& stabilizerPower){
    int tags[16]={};
    for(int j=0;j<m;++j){
        int l=w[j],k=2*(m-1-j);
        tags[target(l)]|=2<<k;
        tags[lo(l)]|=1<<k;
        tags[hi(l)]|=1<<k;
    }
    int order[16],inv[16]={0,1,2,3,4};
    width=5;
    for(int j=5;j<universe;++j)if(tags[j]){
        int p=width++;
        while(p>5&&tags[order[p-1]]<tags[j]){order[p]=order[p-1];--p;}
        order[p]=j;
    }
    stabilizerPower=0;
    for(int j=5;j<width;++j){
        inv[order[j]]=j;
        if(j>5&&tags[order[j]]==tags[order[j-1]])++stabilizerPower;
    }
    Key z=0;for(int j=m-1;j>=0;--j)z=(z<<12)+renamed(w[j],inv);
    return z;
}
// Compact storage. Hash collisions compare full keys. There is no eviction.
struct Queue{
    deque<Key> data;
    vector<int> table;
    void init(int limit){
        int b=1;
        while(b<limit+limit/2)b<<=1;
        table.assign(b,-1);
    }
    bool insert(Key q){
        uint64_t z=uint64_t(q)+0x9E3779B97F4A7C15ULL*uint64_t(q>>64);
        z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;
        z=(z^(z>>27))*0x94D049BB133111EBULL;
        z^=z>>31;
        for(size_t p=z&(table.size()-1);;p=(p+1)&(table.size()-1)){
            int a=table[p];
            if(a<0){
                check(int(data.size())<capacity,"queue overflow");
                table[p]=data.size();
                data.push_back(q);
                return true;
            }
            if(data[a]==q)return false;
        }
    }
};
Queue q;
Key finishWord;
void step(const Word& w){
    ++trials;
    int width,power;
    Key k=canonical(w,width,power);
    if(k==finishWord){
        vector<Word> back={w};
        for(int p=parent;p>=0;p=parents[p])back.push_back(unpack(q.data[p]));
        reverse(back.begin(),back.end());
        cout<<"{\"width\":"<<universe<<",\"length\":"<<m<<",\"direction\":"<<source
            <<",\"reached\":true,\"expanded\":"<<parent+1<<",\"words\":[";
        for(size_t j=0;j<back.size();++j){
            if(j)cout<<",";
            cout<<"[";
            for(int i=0;i<m;++i){
                if(i)cout<<",";
                int x=back[j][i];
                cout<<"["<<lo(x)<<","<<hi(x)<<","<<target(x)<<"]";
            }
            cout<<"]";
        }
        cout<<"]}"<<endl;
        exit(0);
    }
    if(q.insert(k)){
        parents.push_back(parent);
        check(width<=universe&&power<=6,"canonicalization");
        ++bins[width][power];
    }
}
void substitute(Word w,int pos,int c,int width){
    P key=0;int dec[16]={},inv[16]={},seen=0,total=0;
    auto read=[&](int t){
        if(!(seen>>t&1)){
            seen|=1<<t;dec[total]=t;inv[t]=total++;
        }
        return inv[t];
    };
    for(int j=0;j<c;++j){
        int x=w[pos+j];
        int t=read(target(x)),a=read(lo(x)),b=read(hi(x));
        if(total>7)return;  // no stored primitive identity uses eight names
        key|=P(gid[a][b][t])<<(8*j);
    }
    auto it=rules.find(key);if(it==rules.end())return;
    for(auto [r,need]:it->second){
        int h=len(r);
        if(h>4||h<2||need>universe)continue;
        if(h>c&&(pos+h>m||w[pos+2]!=reserveLetter||w[pos+3]!=reserveLetter))continue;
        auto fill=[&](auto& fill,int k,int used,int top)->void{
            if(k==need){
                Word y=w;
                for(int l=0;l<h;++l){
                    auto g=gate[at(r,l)];
                    y[pos+l]=letter(dec[g.t],dec[g.a],dec[g.b]);
                }
                if(h<c)y[pos+2]=y[pos+3]=reserveLetter;
                step(y);
                return;
            }
            for(int j=0;j<min(universe,top+1);++j)if(!(used>>j&1)){
                dec[k]=j;fill(fill,k+1,used|(1<<j),max(top,j+1));
            }
        };
        fill(fill,total,seen,width);
    }
}
void expand_word(Word w,int width){
    for(int j=0;j<m-1;++j){
        int u=w[j],v=w[j+1];
        if(u==v){
            if(j<m-2){
                Word y=w;
                rotate(y.begin()+j,y.begin()+j+2,y.begin()+j+3);
                step(y);
            }
            if(j){
                Word y=w;
                rotate(y.begin()+j-1,y.begin()+j,y.begin()+j+2);
                step(y);
            }
            if(j==m-2){
                Word y=w;
                if(u!=reserveLetter){
                    y[j]=y[j+1]=reserveLetter;
                    step(y);
                }else{
                    // The gate in a pair may use any three distinct names.
                    for(int t=0;t<min(universe,width+1);++t)
                        for(int a=0;a<min(universe,max(t+1,width)+1);++a)if(a!=t)
                            for(int b=a+1;b<min(universe,max({t+1,width,a+1})+1);++b)if(b!=t){
                                y[j]=y[j+1]=letter(t,a,b);step(y);
                            }
                }
            }
        }else if(comm(u,v)){
            Word y=w;
            swap(y[j],y[j+1]);step(y);
        }
        if(j+3<m&&w[j+2]==reserveLetter&&w[j+3]==reserveLetter)substitute(w,j,2,width);
        if(j+2<m)substitute(w,j,3,width);
        if(j+3<m)substitute(w,j,4,width);
    }
}
int main(int argc,char** argv){
    if(argc<6||argc>8){cerr<<"relators width length capacity direction [cut [dump]]\n";return 1;}
    setup();ifstream in(argv[1]);check(bool(in),"data");
    universe=stoi(argv[2]);m=stoi(argv[3]);capacity=stoi(argv[4]);source=stoi(argv[5]);
    check(universe>=5&&universe<=16&&(m==7||m==9),"regime");
    string line;int primitive=0;
    while(getline(in,line)){
        if(line.find("remaining\"")!=9)continue;
        auto v=get_ints(line);int h=v[0],w=v[1];if(h>8)break;
        check(int(v.size())==3*h+2&&w<=7,"row");
        W a;for(int j=0;j<h;++j)a.push_back({v[2+3*j],v[3+3*j],v[4+3*j]});
        register_rel(a,w);++primitive;
    }
    q.init(capacity);
    uint16_t a=reserveLetter,b=letter(0,1,4),c=letter(1,0,4),h=letter(1,2,3);
    Word u={a,b,c,a,b,a,a,a,a},v={h,b,c,b,h,a,a,a,a};
    if(argc>=7){
        int cut=stoi(argv[6]);check(0<=cut&&cut<5,"cut");
        array<uint16_t,10> r={a,b,c,a,b,h,b,c,b,h};
        for(int j=0;j<5;++j){u[j]=r[(cut+j)%10];v[j]=r[(cut+9-j)%10];}
    }
    if(source)swap(u,v);
    finishWord=encode_full(v);step(u);
    for(size_t j=0;j<q.data.size();++j){
        Word w=unpack(q.data[j]);int width=5,pow;
        check(canonical(w,width,pow)==q.data[j],"canonical form");
        parent=int(j);
        expand_word(w,width);
        if(j%200000==0)cerr<<"expanded "<<j<<" seen "<<q.data.size()<<" trials "<<trials<<endl;
    }
    if(argc==8){
        ofstream out(argv[7],ios::binary);
        for(Key k:q.data){
            Word w=unpack(k);
            for(int j=0;j<m;++j){
                int x=w[j];
                out.put(char(target(x)));out.put(char(lo(x)));out.put(char(hi(x)));
            }
        }
        out.flush();check(bool(out),"stream error");
    }
    cout<<"{\"width\":"<<universe<<",\"length\":"<<m<<",\"direction\":"<<source
        <<",\"primitive\":"<<primitive<<",\"reached\":false,\"orbits\":"<<q.data.size()
        <<",\"checks\":"<<trials<<",\"counts\":[";
    bool sep=false;
    for(int i=5;i<=universe;++i)for(int j=0;j<=6;++j)if(bins[i][j]){
        if(sep)cout<<",";
        sep=true;
        cout<<"["<<i-5<<","<<(1<<j)<<","<<bins[i][j]<<"]";
    }
    cout<<"]}"<<endl;
}
