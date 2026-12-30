# Tools

This directory contains scripts for configuration validation, profile execution,
model generation, and model audits.

## Scripts

| Script | Purpose |
| --- | --- |
| `lwm2m_profile_assistant.ps1` | Validate drafts, materialize profiles, run queries, write reports |
| `run_framework_profile.ps1` | Run one executable profile query |
| `run_verifyta.ps1` | Wrapper for `verifyta.exe` |
| `run_verification_baseline.ps1` | Historical baseline runner |
| `run_paper_smc_comparison.ps1` | Reproduce the fixed-seed SMC batch |
| `build_timed_variant.py` | Generate timed models from JSON specs |
| `make_industrial_expiry.py` | Generate the expiry × authorization composition |
| `make_registration_renew.py` | Generate the renewal × loss compositions |
| `uppaal_edit.py` | Exact-once replacement/insertion helpers |
| `audit_uppaal_models.ps1` | Parse and summarize UPPAAL XML |
| `export_clean_uppaal_model.ps1` | Strip embedded results/comments |

> Note: `make_industrial_expiry.py` and `make_registration_renew.py` are
> scenario-specific composition generators, not a fully automatic composition
> engine. Each one still encodes its own glue and must be written following the
> routine below.

## Composition generator routine

The two current composition scenarios are documented in
`framework/generated/industrial/README.md`. They follow the same routine:

1. Select an unchanged base model.
2. State the glue explicitly: constants, clocks/invariants, transitions, label
   merges, and queries.
3. Apply the glue to a copy of the base with anchored, exact-once edits. Use the
   helpers in `uppaal_edit.py`; resolve target IDs by template/location name
   rather than hardcoding them.
4. Write the generated model under `framework/generated/`.
5. Run `--check` to compare a fresh generation with the tracked output; audit
   the XML and run the relevant queries.
6. Record the base, glue, output, and queries in the scenario README.

The reusable part is this procedure and edit discipline, not a generic
composition algorithm. Adding another scenario still requires a new script or
spec that declares its own glue.
