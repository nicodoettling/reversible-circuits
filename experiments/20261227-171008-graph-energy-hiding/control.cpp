// Independent cover of high-support words. Order controls before targets,
// partition into whole blocks, and test the inverse action (left to right).
#include <cstdio>
#include <cassert>
#include <algorithm>
#include <bit>
#include <array>
#include <cstdint>
#include <vector>
#include <cstdlib>
using namespace std;
using K=unsigned;
using I=int64_t;
constexpr int U=10;
using A=array<K,U>;
int m,goal;
I stride,phase,limit;
K bit(int i){return K(1)<<i;}
int first(K mask){return countr_zero(mask);}
struct Pattern{
    A key{}, positions{};
    int repeated=0,count=0;
};
vector<Pattern> parts;
void partition(K remaining,A blocks={},int b=0){
    if(remaining==0){
        Pattern a;
        for(int take=1;take>=0;--take)for(int j=0;j<b;++j)if((popcount(blocks[j])>1)==take){
            a.positions[a.count]=blocks[j];
            for(K l=blocks[j];l;l&=l-1)a.key[first(l)]=a.count;
            ++a.count;
            a.repeated+=take;
        }
        parts.push_back(a);return;
    }
    K lead=remaining&-remaining;
    K rest=remaining-lead;
    for(K subset=rest;;subset=(subset-1)&rest){
        blocks[b]=subset|lead;
        partition(rest^subset,blocks,b+1);
        if(!subset)break;
    }
}
int compare_reflected(const Pattern& p){
    A order{};
    unsigned k=1;
    A reverse{};
    for(int i=m-1;i>=0;--i)if(!order[p.key[i]])order[p.key[i]]=k++;
    for(int i=0;i<m;++i)reverse[i]=order[p.key[m-1-i]];
    order.fill(0);k=1;
    for(int i=0;i<m;++i){
        if(!order[p.key[i]])order[p.key[i]]=k++;
        if(order[p.key[i]]!=reverse[i])return order[p.key[i]]<reverse[i]?-1:1;
    }
    return 0;
}
struct Graph{
    A edges{};
    int n=0;
    K required=0; // some singleton control is incident
    K later=0; // if two new vertices first appear together, take the lower one first
};
constexpr int S=2*U+1;
vector<Graph> shapes[U+1][S];
void draw(Graph g,int j,int count,int repeated){
    int extra=g.n-popcount(g.required);
    if(extra+2*max(repeated-j,0)+m/2<goal)return;
    if(j==count){shapes[count][extra].push_back(g);return;}
    for(int a=0;a<=g.n;++a)for(int b=a+1;b<=max(a,g.n-1)+1;++b){
        K edge=bit(a)|bit(b);
        if(edge&g.later)continue; // a still tied pair would be an already occupied edge
        if(find(g.edges.begin(),g.edges.begin()+j,edge)!=g.edges.begin()+j)continue;
        Graph h=g;
        h.n=max(h.n,b+1);
        h.edges[j]=edge;
        if(j>=repeated)h.required|=edge;
        h.later&=~(edge<<1);
        if(a==g.n)h.later|=bit(b);
        draw(h,j+1,count,repeated);
    }
}
I pp=0,grid=0,assignments=0,primitive=0,truth=0,survive=0;
I hist[32][32]{};
A control,fire,forbid;
const Pattern *pc,*pt;
inline K move(K x){
    for(int i=0;i<m;++i)if((x&control[i])==control[i])x^=fire[i];
    return x;
}
void check_word(int w,K required){
    ++assignments;
    for(int i=m-1;i>=0;--i)for(int j=i-1;j>=0;--j){
        if((control[i]&fire[j])||(control[j]&fire[i]))break;
        if(control[i]==control[j]&&fire[i]==fire[j])return;
    }
    ++primitive;
    // Incrementally close the set of essential wires. A changed
    // output, or dependence of a correction on a bit, forces it.
    for(int j=0;j<pc->repeated;++j){
        K x=control[first(pc->positions[j])];
        K plus=move(x)^x;
        if(plus)required|=plus|x;
        if(w-popcount(required)<goal)return;
    }
    ++truth;
    K maxval=bit(w)-1;
    for(K x=maxval;;--x){
        K a=move(x)^x;
        required|=a;
        for(K l=x&~required;l;l&=l-1){
            K z=x-(l&-l);
            if((move(z)^z)!=a)required|=(l&-l);
        }
        if(w-popcount(required)<goal)return;
        if(!x)break;
    }
    int free=w-popcount(required);
    ++survive;++hist[w][free];
    if(survive<=limit){
        printf("{\"g\":[");
        for(int j=0;j<m;++j)printf("%s[%d,%d,%d]",j?",":"",first(fire[j]),first(control[j]),int(bit_width(control[j]))-1);
        printf("],\"essential_mask\":%u,\"free\":%d}\n",required,free);
    }
}
void targets(int k,int w,K required,K picked,K later){
    if(k==pt->count){check_word(w,required);return;}
    bool rep=k<pt->repeated;
    int slack=w-popcount(required)+max(0,pt->repeated-k)-goal;
    K options=(bit(w+1)-1)&~(picked|later|forbid[k]);
    if(!slack)options&=bit(w)|(rep?0:required);
    for(K f=options;f;f&=f-1){
        K chosen=f&-f;
        for(K pos=pt->positions[k];pos;pos&=pos-1)fire[first(pos)]=chosen;
        targets(k+1,w+(chosen==bit(w)),required|(rep?0:chosen),picked|chosen,later&~(chosen<<1));
    }
}
int main(int argc,char** argv){
    if(argc!=6)return 1;
    m=atoi(argv[1]);goal=atoi(argv[2]);stride=atoll(argv[3]);phase=atoll(argv[4]);limit=atoll(argv[5]);
    assert(m<=U&&m>=4&&goal>0&&stride>=1&&phase>=0&&phase<stride);
    partition(bit(m)-1);
    vector<int> compare;
    for(auto& x:parts)compare.push_back(compare_reflected(x));
    for(int r=m/2;r>=0;--r){
        if(2*r+m/2<goal)continue;
        for(int d=max(1,r);d<=m-r;++d){
            draw({},0,d,r);
            I shapes_total=0;for(auto& x:shapes[d])shapes_total+=x.size();
            fprintf(stderr,"m %d control %d repeated %d shapes %lld\n",m,d,r,(long long)shapes_total);
            int rows=0;
            for(size_t u=0;u<parts.size();++u){
                pc=&parts[u];
                if(pc->count!=d||pc->repeated!=r||compare[u]>0)continue;
                if(++rows%100==0)fprintf(stderr,"row %d pp %lld combos %lld trials %lld found %lld\n",rows,
                        (long long)pp,(long long)grid,(long long)assignments,(long long)survive);
                for(size_t v=0;v<parts.size();++v){
                    pt=&parts[v];
                    if(compare[u]==0&&compare[v]>0)continue;
                    if(pt->repeated+2*r<goal)continue;
                    bool skip=false;
                    for(int i=1;i<m;++i)
                        if(pt->key[i]==pt->key[i-1]&&pc->key[i]==pc->key[i-1]){skip=true;break;}
                    if(skip)continue;
                    ++pp;
                    for(int h=max(0,goal-pt->repeated);h<=2*r;++h){
                        auto& opt=shapes[d][h];
                        I j=(phase-grid%stride+stride)%stride;
                        grid+=opt.size();
                        for(;j<I(opt.size());j+=stride){
                            auto& g=opt[j];
                            for(int i=0;i<m;++i)control[i]=g.edges[pc->key[i]];
                            for(int k=0;k<pt->count;++k){
                                K mask=0;
                                for(K z=pt->positions[k];z;z&=z-1)mask|=control[first(z)];
                                forbid[k]=mask;
                            }
                            targets(0,g.n,g.required,0,g.later);
                        }
                    }
                }
            }
            for(auto& x:shapes[d])x.clear();
        }
    }
    printf("{\"length\":%d,\"goal\":%d,\"stride\":%lld,\"offset\":%lld,\"limit\":%lld,",m,goal,
           (long long)stride,(long long)phase,(long long)limit);
    printf("\"partition_pairs\":%lld,\"grids\":%lld,\"trials\":%lld,\"reduced\":%lld,\"truth\":%lld,\"survivors\":%lld,\"bins\":[",
            (long long)pp,(long long)grid,(long long)assignments,(long long)primitive,(long long)truth,(long long)survive);
    int emitted=0;
    for(int i=0;i<32;++i)for(int k=0;k<32;++k)if(hist[i][k])
        printf("%s[%d,%d,%lld]",emitted++?",":"",i,k,(long long)hist[i][k]);
    puts("]}");
}
