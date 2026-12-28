// Conservative pruning after the repeated pairs have been named.
// This file is included just before extend() by build_fast.sh.
I killed_pair=0,killed_swap=0,killed_action=0;
array<int,mx> lastpos,firstpos,howmany;
bool filter(int j,int w,K& forced){
    // All unassigned pairs at this node occur once. Their two controls must be essential.
    // Repeated pairs already assigned have distinct indices and are forbidden as choices.
    int spare=w-popcount(forced)-goal;
    assert(j>=rp&&spare>=0);
    for(int i=0;i<m;++i)if(p[i]<j)con[i]=ctrl[p[i]];
    // On the two-one input of P, if the only two occurrences of P have
    // different targets, a return requires both a removal and an addition in between.
    for(int u=0;u<rp;++u){
        if(howmany[u]==2&&lastpos[u]-firstpos[u]<3&&t[lastpos[u]]!=t[firstpos[u]]){
            forced|=ctrl[u];
            spare=w-popcount(forced)-goal;
            if(spare<0){++killed_pair;return false;}
        }
    }
    for(int i=0;i<m;++i)if(p[i]<rp){
        for(int k=i+1;k<m;++k){
            if(t[k]==t[i]&&p[k]==p[i]){++killed_swap;return false;}
            if((tg[k]&con[i])||(p[k]<j?(tg[i]&con[k])!=0:(spare!=0||(tg[i]&forced))))break;
        }
    }
    for(int u=0;u<rp;++u){
        K a=ctrl[u];
        if(!(a&~forced))continue;
        bool certain=true;
        for(int i=m-1;i>=0;--i){
            if(p[i]<j){if((a&con[i])==con[i])a^=tg[i];continue;}
            K avail=a&~tg[i];
            if(popcount(avail)<2||popcount(avail&forced)+spare<2)continue;
            if(popcount(avail)==2&&find(ctrl.begin(),ctrl.begin()+j,avail)!=ctrl.begin()+j)continue;
            certain=false;break;
        }
        if(certain&&a!=ctrl[u]){
            forced|=a|ctrl[u];
            spare=w-popcount(forced)-goal;
            if(spare<0){++killed_action;return false;}
        }
    }
    return true;
}
