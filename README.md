# LwM2M-IFV UPPAAL Framework

This repository contains an UPPAAL-based framework for modeling and verifying LwM2M behavior in industrial IoT scenarios.

The current prototype includes a small assistant tool that maps natural-language shop-floor requirements to bounded profile templates, validates the generated configuration against a local catalog, and runs UPPAAL `verifyta` queries to produce formal evidence.

## Repository Layout

```text
framework/
  catalog/          Profile routing and template catalogs
  schemas/          JSON draft schema
  examples/         Requirement and configuration examples
  profiles/         Executable profile descriptors
  models/
    core/           Core lifecycle executable profile models
    security/       Qualitative security/admission profile models
    smc/            SMC reliability profile models
  generated/
    timed/          Generated timed models and their specifications
    industrial/     Generated industrial combined-scenario models
    parameterized/  Generated per-configuration model copies (ignored by git)
    configs/        Generated configuration drafts (ignored by git)
    reports/        Generated verification reports (ignored by git)

tools/              Profile assistant, runners, generators, and audit helpers (see tools/README.md)

LwM2M Models/       Original and layered source models (historical provenance)
```

The canonical executable profile models referenced by `framework/profiles/` are
under `framework/models/{core,security,smc}`. `framework/generated/` holds
artifacts produced from those models, including timed and combined industrial
scenarios and per-run parameterized copies.

> **Note — historical models.** `LwM2M Models/` retains the original layered
> source models as historical provenance. They are not profile-referenced
> executable models and are not part of the layout check for
> `framework/models/`.

Generated runtime artifacts are ignored by git:

```text
framework/generated/configs/
framework/generated/parameterized/
framework/generated/reports/
```

## Requirements

- Windows PowerShell
- Python 3 (for the model generators under `tools/`)
- UPPAAL 5.0.0 with the command-line verifier `verifyta.exe`
- Optional: an OpenAI-compatible LLM endpoint, such as Alibaba Cloud Bailian/DashScope

The scripts use `C:\Program Files\UPPAAL-5.0.0\app\bin\verifyta.exe` as a
Windows default when `UPPAAL_VERIFYTA` is not set. If UPPAAL is installed in a
different location, set the environment variable to your `verifyta.exe`:

```powershell
$env:UPPAAL_VERIFYTA = "<path-to-your-verifyta.exe>"
```

## Deterministic Draft Example

Generate and validate a template-driven draft without calling an LLM:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\lwm2m_profile_assistant.ps1 `
  -Requirement .\framework\examples\requirements\clone_rejection.txt `
  -OutConfig .\framework\generated\configs\clone_rejection_draft.json `
  -ValidateOnly
```

Run UPPAAL verification from an existing example configuration:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\lwm2m_profile_assistant.ps1 `
  -Config .\framework\examples\configs\clone_rejection.json `
  -Run
```

## LLM-Assisted Draft Example

Set your API key in the current PowerShell session. Do not commit keys to the repository.

```powershell
$env:DASHSCOPE_API_KEY = "<your-api-key>"
```

Generate an LLM draft through an OpenAI-compatible endpoint and validate it locally:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\lwm2m_profile_assistant.ps1 `
  -Requirement .\framework\examples\requirements\llm_shopfloor_admission_test.txt `
  -UseLLM `
  -OutConfig .\framework\generated\configs\llm_shopfloor_admission_test.json `
  -ValidateOnly
```

Then run verification:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\lwm2m_profile_assistant.ps1 `
  -Config .\framework\generated\configs\llm_shopfloor_admission_test.json `
  -Run
```

## Verification boundary

UPPAAL `verifyta` is the only source of SAT/NOT_SAT/SMC evidence. LLM output is
only a configuration draft; it is validated against the local catalog before it
can be run. The full interpretation boundary is discussed in the paper.

## Example configurations

`framework/examples/configs/` contains nine example configurations for the
qualitative security/admission and SMC reliability profiles. Five form the
basic regression set (`clone_rejection`, `bootstrap_registration_admission`,
`offline_cleanup_policy`, `telemetry_freshness_lan`, `onboarding_reliability`);
four additional scenarios exercise the same SMC profiles with different network
and deadline parameters. See `framework/examples/configs/` for the configuration files;
validate one with `-ValidateOnly` and run it with `-Run`.
