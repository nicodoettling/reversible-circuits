# R1-V1 bounded receipt

Coordinator grant: 2026-11-14, immediately before execution; released immediately
after completion. Sole mathematical-job reservation R1-V1.

Exact command:

```
/usr/bin/python3 /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/computational-candidates-20261114/attempts/000001/run.json --timeout 60 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/check_v1.py --out experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/results-v1.json
```

Tool exit0; reported elapsed0.301683s. Bounded helper returned ordinary completion,
which its implementation admits only after confirmed descendant cleanup. Console:

```
{"status": "complete", "output": "experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/results-v1.json", "records": 9}
```

No timeout, admission failure, truncation, or incomplete output. Detailed exact
counts, fractions, seeds, Python version and commit are in the immutable JSON.
