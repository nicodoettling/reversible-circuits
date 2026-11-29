# j003 publication correction

Use j003_reference_v2.py (SHA-256 ddec9803f937e0e2df14032d88d380a91e62e0434ea985a7446dbfd6eeed50a9) in place of the original j003_reference.py. The only logic change publishes the unique output by os.replace after flushing and fsyncing the temporary file and refusing an already-present target. All finite tests, inputs and budgets of j003-plan-v1.md are identical. The canonical output remains j003-raw-v1.json.

    python3 -B experiments/20261129-k144-hardness-linear/r3-redteam-reference/j003_reference_v2.py --output experiments/20261129-k144-hardness-linear/r3-redteam-reference/j003-raw-v1.json
