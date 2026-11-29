# R1-V2 bounded receipt

Coordinator granted sole mathematical reservation R1-V2 for this exact command:

```
/usr/bin/python3 /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/computational-candidates-20261114/attempts/000001/run.json --timeout 120 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/check_v2.py --out experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/results-v2.json
```

Tool exited0; script elapsed2.3274964611046016s. Bounded completion confirms
its descendant-cleanup gate succeeded. Console exactly one completion record:

```
{"status": "complete", "output": "experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/results-v2.json", "records": 16, "elapsed_seconds": 2.3274964611046016}
```

The reservation was released immediately after exit. No timeout/admission
failure/truncation or incomplete result. Largest complete word kernel1953
states,79065 nonzero directed entries. Requested cap1GiB/120s, estimated
memory150MiB. Actual peak memory was not measured and is not claimed. Exact
commit, hashes, seeds, Python3.12.3 and full raw diagnostics are in the JSON.
