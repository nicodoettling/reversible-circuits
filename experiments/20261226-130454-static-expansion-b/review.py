"""Verify batch coverage and local identifiers in the experiment. No external tools beyond Poppler."""
import json
import re
import subprocess
from pathlib import Path


def data(s):
    return [json.loads(t) for t in Path(s+".jsonl").read_text().splitlines()]


def emit(**obj):
    print(json.dumps(obj,sort_keys=True))


def graph_tests():
    for n in (3,4):
        for kind in ("augmented","spectrum"):
            name=kind+str(n)
            records=data(name) if n==3 else data(name+"s")+data(name+"l")
            slices=[r for r in records if "min_v" in r]
            assert sorted((r["min_v"],r["max_v"]) for r in slices)==(
                [(0,100000)] if n==3 else [(0,4095),(4096,100000)])
            bins=[r for r in records if "bin" in r]
            full=next(r for r in data(f"full{n}") if "full_components" in r)
            graph=data(f"graph{n}")[0]
            cnt=sum(r["components"] for r in bins)
            reps=sum(r["checked"] for r in bins)
            mass=sum(r["words"] for r in bins)
            if kind=="augmented":
                other=next(r for r in records if "merged_graphs" in r)
                assert cnt==full["full_components"]==other["merged_graphs"]
                assert reps==full["full_cases"]==other["representatives"]
            else:
                assert cnt==graph["components"]
                assert reps==sum(t["representative_classes"] for t in data(f"graph{n}")[1:])
            assert mass==graph["words"]==(n*(n-1)*(n-2)//2)**9
            assert all(0<=r["bin"]<=26 for r in bins)
            emit(test="batches",n=n,kind=kind,components=cnt,reps=reps,words=mass,
                 worst=max(r["bin"] for r in bins),ppm=max(r["worst_ppm"] for r in bins))
    for n in (3,4):
        group=data("ground3") if n==3 else (data("ground3334930014790")+data("ground3463796001040"))
        for r in data(f"overlap{n}"):
            if "length" not in r:
                continue
            linked=[z for z in group if z['target']==r['target']]
            x=linked[0]
            assert (r['classes'],r['largest_mass'],r['unmerged_incidents'])==(x['components'],x['max_mass'],x['edges'])
            assert all(r[k]==x[k] for k in ('words','full_left','full_right','length','width'))
            lo=linked[-2]
            assert lo['peak']<=lo['drift']<<lo['gap_exp']
            assert x['words']==sum(t['words'] for t in linked[1:-2])
            assert x['components']==sum(t['classes'] for t in linked[1:-2])
            assert linked[-1]['upper_exp']<=lo['gap_exp']
        total=sum(r["words"] for r in group if "length" in r)
        if n==3:assert total==3**13
        emit(test="prefix_suffix_vs_direct",width=n,words=total,
             products=sum(1 for r in group if "length" in r))


def sources():
    files=sorted(p for p in Path(".").glob("*.tex") if p.name!="preamble.tex")
    counts={}
    for path in files:
        pdf=path.with_suffix(".pdf")
        info=subprocess.check_output(["pdfinfo",str(pdf)],text=True)
        pages=int(re.search(r"Pages:\s+(\d+)",info)[1])
        s=path.read_text()
        assert pages==s.count(r"\newpage")+1,(path,pages)
        counts[str(pdf)]=pages
    urls=local=0
    for p in files:
        for i,k in re.findall(r"\\href(?:\[page=([^\]]+)\])?\{([^}]+)\}",p.read_text()):
            if k.startswith("https"):
                urls+=1
                continue
            assert Path(k).is_file(),(p,k)
            if i.isdecimal():
                assert 1<=int(i)<=counts[k],(p,k,i)
            local+=1
    emit(test="documents",pairs=len(files),pages=sum(counts.values()),local_links=local,external_links=urls)
    mdlinks=0
    for f in ("report.md","inventory.md","plan.md"):
        for loc in re.findall(r"\[[^\]]+\]\(([^)]+)\)",Path(f).read_text()):
            if loc.startswith("https://"):
                continue
            loc,_,page=loc.partition("#")
            assert Path(loc).is_file(),(f,loc)
            if page.startswith("page="):
                assert 1<=int(page[5:])<=counts[loc],(f,loc,page)
            mdlinks+=1
    inventory=Path("inventory.md").read_text()
    paths=sorted(p.name for p in Path(".").iterdir() if p.is_file())
    for f in paths:
        assert f"[{f}]({f})" in inventory,f
    emit(test="inventory",files=len(paths),local_markdown_links=mdlinks)


if __name__=="__main__":
    graph_tests()
    sources()
