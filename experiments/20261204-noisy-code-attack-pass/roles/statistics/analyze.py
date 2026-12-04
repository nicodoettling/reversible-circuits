#!/usr/bin/env python3
"""Conservative simultaneous intervals and conditional suffix diagnostics."""
import json
import math
from pathlib import Path

BASE=Path(__file__).resolve().parent
ALPHA=.05
# Fixed in the ongoing pass before the final high-sample runs complete.
# This covers every displayed family below, including controls and placebos.
FAMILY_BUDGET=1024
LOG=math.log(2*FAMILY_BUDGET/ALPHA)


def load(name):
    p=BASE/name
    return [json.loads(line) for line in p.read_text().splitlines()] if p.exists() else []


def interval(delta,nr,nu):
    radius=math.sqrt((1/nr+1/nu)*LOG/2)
    return {'advantage':delta,'simultaneous_95_radius':radius,
            'lower':max(-1,delta-radius),'upper':min(1,delta+radius),
            'interval_excludes_zero':abs(delta)>radius}


def main():
    out=[]
    for filename in ['target_results.jsonl','identity_controls.jsonl','shallow_controls.jsonl','noiseless_controls.jsonl','placebo_controls.jsonl']:
        for r in load(filename):
            for name,test in r['features'].items():
                result={'family':'selected_parity','source':filename,'n':r['n'],
                        'circuit_seed':r['circuit_seed'],'test':name,
                        'count_each':r['count_each']}
                result.update(interval(test['signed_holdout_delta']/2,r['count_each'],r['count_each']))
                out.append(result)
    for filename in ['raw_classifier_results.jsonl','inverse_classifier_results.jsonl','classifier_placebo_results.jsonl','highsample_classifier_results.jsonl','allfeature_classifier_results.jsonl']:
        for r in load(filename):
            for test in r['results']:
                result={'family':'fourier_score','source':filename,'n':r['n'],
                        'circuit_seed':r['circuit_seed'],'test':test['selected_count'],
                        'coordinates':r['coordinates'],'auc_descriptive':test['auc'],
                        'count_real':test['count_real'],'count_null':test['count_null']}
                result.update(interval(test['threshold_zero_advantage'],test['count_real'],test['count_null']))
                out.append(result)
    for filename in ['intermediate_basis_results.jsonl','intermediate_placebo_results.jsonl']:
        for r in load(filename):
            test=r['selected_by_training']
            result={'family':'selected_intermediate_parity','source':filename,'n':r['n'],
                    'circuit_seed':r['circuit_seed'],'selected':test['selected'],
                    'remaining_prefix_gates':test['remaining_prefix_gates']}
            result.update(interval(test['signed_holdout_delta']/2,r['count_each'],r['count_each']))
            out.append(result)
    for r in load('target_results.jsonl'):
        ell=r['n']-r['k'];p0=2.0**(-ell)
        for world in ['real','null']:
            h=r['inverse_holdout_'+world]['suffix_weight_histogram']
            total=sum(h[1:]);cum=theory=ks=0
            for w in range(1,ell+1):
                cum+=h[w]/total
                theory+=math.comb(ell,w)*2.0**(-ell)/(1-p0)
                ks=max(ks,abs(cum-theory))
            radius=math.sqrt(LOG/(2*total))
            out.append({'family':'conditional_suffix_weight','source':'target_results.jsonl',
                        'n':r['n'],'circuit_seed':r['circuit_seed'],'world':world,
                        'count':total,'ks_from_conditional_binomial':ks,
                        'simultaneous_95_dkw_radius':radius,
                        'reject_conditional_binomial':ks>radius})
    for r in load('neighborhood_results.jsonl'):
        out.append({'family':'conditional_neighborhood_weight','source':'neighborhood_results.jsonl',
                    'n':r['n'],'circuit_seed':r['circuit_seed'],
                    'ks':r['conditional_nonzero_two_sample_ks'],
                    'simultaneous_95_dkw_difference_radius':r['simultaneous_95_dkw_difference_radius'],
                    'reject_conditional_distributions':r['reject_equal_conditional_distributions']})
    assert len(out)<=FAMILY_BUDGET
    (BASE/'simultaneous_analysis.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in out))
    (BASE/'conditional_suffix_analysis.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in out if r['family']=='conditional_suffix_weight'))
    summary={'alpha':ALPHA,'family_budget':FAMILY_BUDGET,'number_of_intervals':len(out),
             'method':'Hoeffding for independent heldout binary decision-rate differences; DKW for conditional empirical CDFs; union bound over at most 1024 tests',
             'no_claim':'Intervals concern the tested finite circuits, not asymptotic security. AUC and normal z-scores are descriptive only.',
             'positive_target_tests_n_ge_96':[r for r in out if r.get('n',0)>=96 and r.get('interval_excludes_zero') and 'controls' not in r['source'] and 'placebo' not in r['source']],
             'conditional_binomial_rejections':[r for r in out if r.get('reject_conditional_binomial')]}
    summary['conditional_neighborhood_rejections']=[r for r in out if r.get('reject_conditional_distributions')]
    (BASE/'analysis_summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
    benchmark=[]
    for n in [24,32,48,64,96,128]:
        ambient=1<<n;size=1<<(n//4);beta=7/8
        coefficient_variance=(ambient-size)/(size*(ambient-1))
        benchmark.append({'n':n,'k':n//4,'noise_zero_mass':(15/16)**n,
                          'reference_only':'uniform random subset of size 2^k, not a proved model for NCT',
                          'expected_degree123_noisy_fourier_energy':coefficient_variance*sum(math.comb(n,d)*beta**(2*d) for d in [1,2,3])})
    (BASE/'random_code_reference.json').write_text(json.dumps(benchmark,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k not in ['no_claim','method']},sort_keys=True))


if __name__=='__main__':
    main()
