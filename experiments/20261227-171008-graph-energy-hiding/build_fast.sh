#!/bin/bash
set -euo pipefail
out=${1:-/tmp/srday}
sed -e '/^void extend(/i #include "fast.cpp"' \
    -e '/if(j==np){inspect(w,forced);return;}/a \    if(j>=rp\&\&!filter(j,w,forced))return;' \
    -e '/extend(0,nt/i \            howmany.fill(0);for(int i=0;i<m;++i){if(!howmany[p[i]]++)firstpos[p[i]]=i;lastpos[p[i]]=i;}' \
    -e '/cout<<"{\\"length/i \    cerr<<"forced "<<killed_pair<<" swap "<<killed_swap<<" action "<<killed_action<<endl;' \
    peaks.cpp >"$out/filtered.cpp"
g++ -D_GLIBCXX_ASSERTIONS -std=c++20 -O3 -I. "$out/filtered.cpp" -o "$out/fast"
