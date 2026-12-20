#define EXPOSED_LIBRARY
#include "exposure.cpp"

int main(int argc,char** argv){
    assert(argc==4);
    u64 seed=stoull(argv[1]);
    Trial model(26,atoi(argv[2]),seed);
    int count=atoi(argv[3]);
    if(count){
        int target=model.g(0,1,3);
        for(int b:{0,1}){
            int hit=0;
            for(int j=0;j<count;++j){
                Word s=model.fresh(model.L),t=model.fresh(model.L);
                auto w=model.link(s,b?model.g(1,2,3):target,t);
                hit+=find(w.begin(),w.end(),target)!=w.end();
            }
            cout<<"{\"seed\":"<<seed<<",\"L\":"<<model.L<<",\"n\":26,\"world\":"<<b
                <<",\"count\":"<<count<<",\"hits\":"<<hit<<"}\n";
        }
        return 0;
    }
    Word start(2,0);
    int x,y,z;
    while(cin>>x>>y>>z)start.push_back(model.g(x,y,z));
    start.insert(start.end(),2,0);
    Word s(model.L,0),joint;
    for(int i=0;i<int(start.size());++i){
        auto t=i+1==int(start.size())?Word(model.L,0):model.fresh(model.L);
        auto block=model.link(s,start[i],t);
        for(int id:block){
            auto [a,b,c]=model.letter[id];
            cout<<a<<" "<<b<<" "<<c<<"\n";
        }
        joint.insert(joint.end(),block.begin(),block.end());
        s=t;
    }
    model.verify(joint,start);
}
