# Paper SMC comparison (moderate loss)

This directory records the fixed-seed statistical model-checking evidence reported in the manuscript.

Run from the repository root:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_paper_smc_comparison.ps1
```

The runner uses `verifyta -r 20260724`, 200 runs per query, and a controlled 3% loss configuration. It generates the parameterized XML instances in `models/`, the exact queries in `queries/`, raw verifier output in `raw/`, and the machine-readable aggregate in `summary.tsv`.

For Observation configuration C, `observation-retransmissions.q` is executed separately with the same fixed seed. Its result, `115.025 +/- 2.28354`, is the expected cumulative value of `retransmission_count[0]` per 210-second run; the second value is the half-width of the 95% confidence interval.