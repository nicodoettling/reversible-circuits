"""Cross-check raw data and summarize the finite evidence in results.jsonl."""
from pathlib import Path
import json
import sys
import platform
from collections import Counter

def rows(name):
    with open(name+".jsonl") as stream:
        return [json.loads(x) for x in stream]

def emit(study,**data):
    print(json.dumps({"study":study,**data},sort_keys=True,separators=(",",":"),allow_nan=False))

def check_local():
    grid=rows("check")[2]
    m=rows("matched")
    assert all(r["match"] for r in m)
    assert rows("checked10")[0]["summary"]==rows("even10")[-1]["summary"]
    assert rows("checked8")[0]["summary"]==rows("even8")[-1]["summary"]
    B=[rows("height"+str(i))[-1]["barrier"] for i in [0,1]]
    assert B==[5,0]
    c=rows("control-9-7-1")[-1]
    d=rows("coverage")[-1]
    assert c["survivors"]==d["representatives"]
    emit("graph_and_local",status="exact_finite",barriers=B,control_trials=c["trials"],
          representatives=c["survivors"],hexagons=grid["hexagons"],triangle_pairs=grid["triangle_pairs"],
          rank_two_11_names=m[-1],rank_three_10_names=rows("checked10")[0]["summary"],
          floor_one=rows("allheights")[0])
    f=rows("front_check")[-1]
    emit("projection",status="exact_finite",coefficients=f["coefficients"],
         fine_edges=sum(r["counts"]["edges"] for r in rows("tracedges")),
         shell_subsets=sum(r["subsets"] for r in rows("shells")),
         shell_joins=sum(r["checks"] for r in rows("renaming")),
         mobile_orders=sum(r["projection"].get("products",0) for r in rows("shells")),
         simultaneous=sum(r["projection"].get("simultaneous_order_changes",0) for r in rows("shells")))
    g=rows("chamber")+rows("chamber_large")
    assert [r["case"] for r in g]==list(range(10))
    assert all(r["block_nontrivial"]==r["direct_nontrivial"] for r in g)
    emit("graph_layout",status="exact_finite",cases=len(g),tests=sum(r["tested_windows"] for r in g),
         extension_pairs=[[r["L"],r["cap"]] for r in g])
    modes=rows("modes")
    assert len(modes)==160
    for k in [1,2]:
        interpolated=[r for r in rows("extrapolated") if r["k"]==k]
        assert len(interpolated)==10
        emit("modes",status="numerical",mode=k,cases=len(interpolated),
             rounded_correct=sum(r["rounded"]==r["direct"] for r in interpolated),
             maximum_count_error=max(r["error"] for r in interpolated),
             maximum_states=max(r["states"] for r in modes if r["k"]==k),
             worst_residual=max(r["residual"] for r in modes if r["k"]==k))
    return g

def check_heat(g):
    assert all(r["equal"] for r in rows("accelerated"))
    assert all(r["equal"] and r["cross"]>0 for r in rows("tiles"))
    emit("integer_implementations",status="exact_finite",python_serial=len(rows("accelerated")),serial_tiled=len(rows("tiles")))
    for key in ["direct","direct16"]:
        [record]=rows(key)
        assert record["passed"] and record["actual_error_units"]<=record["bound_units"]
        emit("direct_steps",status="exact_finite",**record)
    from measure import readrow,interpolate
    for c in [0,1,3]:
        h=rows("heat"+str(c))
        assert len(h)==8
        assert all(r["T"]==r["M"]**3 and r["cap"]==g[c]["cap"] for r in h)
        m=rows("measured"+str(c))
        trials=[r for r in m if r["test"]=="interpolation"]
        err=max(r["guaranteed_posterior_abs_error"] for r in m if r["test"]=="measurement")
        assert trials[-1]["rounded"]==g[c]["cap"]
        emit("posterior",status="numerical",case=c,expected=g[c]["cap"],max_column_derived_posterior_error=err,
            first_four=float(interpolate([readrow(r,272) for r in h[:4]])[0]*h[0]["L"]),
            values={r["bits"]:r.get("readout") for r in trials})
    signs=[r for r in rows("coin") if r.get("centile")==36 and r["J"]==8]
    for c in [0,1,3]:
        local=[r for r in signs if r["case"]==c]
        assert local[-1]["rounded"]==g[c]["cap"]
        emit("coin",status="numerical",case=c,expected=g[c]["cap"],
             decisions_per_ratio={r["decisions_per_ratio"]:r.get("rounded") for r in local})
    assert min(r["min_gap_over_bound_128"] for r in rows("coin") if "case" in r)>1
    o=rows("offers")
    emit("decision_audit",status="finite_arithmetic",sign_reversals=o[0]["naive_negative"],
         trials=sum(r["checks"] for r in o[1:]),small_margin_errors=sum(r["wrong_answers"] for r in o[1:]))

def check_work(g):
    s=rows("three")
    for c in range(6):
        data=rows("level"+str(c))
        assert all(r["T"]==r["M"]**3 and r["cap"]==g[c]["cap"] and min(r["one_level_work"])>0 for r in data)
        for method,samples in [("interior",rows("readout"+str(c))),("three",[r for r in s if r["case"]==c])]:
            main=[r for r in samples if r["centile"]==36 and r["J"]==8]
            grid=[r for r in samples if r["bits"]==272]
            assert len(grid)==18 and len(main)==8
            emit("optimal_work",status="numerical",method=method,case=c,lengths=[r["N"] for r in data],
                 expected=g[c]["cap"],primary={r["bits"]:r.get("estimate") for r in main},
                 grid_size=len(grid),rounded_correct_in_grid=sum(r.get("rounded")==r["expected"] for r in grid))

def check_proxy():
    p=rows("proxy")
    assert p[0]["equal"] and len(p)==641
    for k in [8,24,40,80,120]:
        for div in [2,4,8,32]:
            values=[r for r in p[1:] if r["displacement_bits"]==k and r["short_divisor"]==div]
            assert len(values)==32
            emit("shorter_clock",status="numerical",bits=k,divisor=div,observations=len(values),
                 signs=sum(r["predicted_proxy_sign"] for r in values),
                 good_directions=sum(r["direction_below_005"] for r in values),
                 largest_direction_error=max(r["direction_error"] for r in values),
                 max_radius=max(r["l1_enclosure_radius_before_decimal"] for r in values),
                 min_gain_bound=min(.75*r["contrast_mean_square"] for r in values),
                 min_advantage=min(r["controlled_advantage"] for r in values))
def check_stress():
    s=rows("stress")
    assert len(s)==336
    for b in sorted(set(r["displacement_bits"] for r in s)):
        for t in (4,32,128,256):
            v=[r for r in s if r["displacement_bits"]==b and r["short_divisor"]==t]
            assert len(v)==12
            emit("shorter_clock_stress",status="numerical",bits=b,divisor=t,observations=len(v),
                  good_directions=sum(r["direction_below_005"] for r in v),
                  signs=sum(r["predicted_proxy_sign"] for r in v),
                  largest_direction_error=max(r["direction_error"] for r in v),
                  largest_radius=max(r["l1_enclosure_radius_before_decimal"] for r in v))

if __name__=="__main__":
    emit("environment",status="deterministic",base="33810ef56aab5bf147e8f9d96dc4f1376206af8e",
         seed=None,python=platform.python_version(),recorded_compiler="g++ 15.2.0",nonstandard_python=[])
    graph=check_local()
    check_heat(graph)
    if "--partial" not in sys.argv:
        check_work(graph)
        check_proxy()
        check_stress()
