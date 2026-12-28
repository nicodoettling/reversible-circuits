"""Evaluate the response of the finite low mode at parameter zero."""
import sys,json
from measure import D,interpolate
from collections import defaultdict
from chamber import emit

groups=defaultdict(list)
for row in map(lambda x:json.loads(x,parse_float=D),open(sys.argv[1])):
    groups[row['case'],row['k']].append(row)
for (i,k),data in groups.items():
    first=data[0]
    h,L=first['cap'],first['L']
    z,w=interpolate([(v['lambda'],v['F_minus_J']) for v in data])
    emit(case=i,k=k,Ns=[v['N'] for v in data],J=first['J'],direct=h,L=L,
         measured=float(z*L),rounded=round(z*L),coefficient_sum=float(w),
         error=float(abs(z*L-h)),max_residual=float(max(v['residual'] for v in data)),
         max_flux_error=float(max(v['flux_error'] for v in data)),
         max_rel_fluctuation=float(max(v['max_relative_fluctuation'] for v in data)),
         smallest_N2lambda=float(min(v['N2lambda'] for v in data)),
         largest_N2lambda=float(max(v['N2lambda'] for v in data)))
