# LwM2M-IFV Framework

This directory is the framework entry point. Canonical executable profile models
live under `framework/models/` (`core/`, `security/`, `smc/`), generated artifacts
under `framework/generated/`, and `../LwM2M Models/` retains historical source
models. The directory also contains profile entry points, query catalogs, and
protocol-audit notes for the LwM2M-IFV toolchain.

The framework follows a three-layer structure:

1. **Protocol Core Layer**: reusable lifecycle behavior for Bootstrap,
   Registration, Registration Update, Deregister/offline cleanup, and
   Observation.
2. **Configurable Profile Layer**: security, attacker, timing, loss,
   retransmission, and SMC reliability variants.
3. **Industrial Scenario Layer**: policy-monitor predicates for command
   authorization, cloned-device rejection, stale-session cleanup, and telemetry
   freshness.

This README is the framework entry point. The root `README.md` documents the
LLM-assisted profile assistant. Scripts and the composition-generation routine
are documented in `tools/README.md`.

## Profile Commands

Run profiles through the helper script:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\<profile>.json
```

### Observation

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\observation-core.json
```

Other Observation profiles: `observation-long-lived-reset`,
`observation-oscore-security`, `observation-long-lived-reset-smc`,
`observation-non-non`, `observation-oscore-non`,
`observation-oscore-retransmission`.

Evidence:

- `framework/query-catalog/observation.md`
- `framework/protocol-audit/observation.md`

### Bootstrap

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\bootstrap-core.json
```

Other Bootstrap profiles: `bootstrap-protected`,
`bootstrap-no-dtls-attack`, `bootstrap-smc`.

Evidence:

- `framework/query-catalog/bootstrap.md`
- `framework/protocol-audit/bootstrap.md`

### Registration

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\registration-core.json
```

Other Registration profiles: `registration-attack`, `registration-smc`,
`registration-lifecycle`, `registration-bootstrap-binding`,
`registration-identity-binding`, `registration-deregister-offline`.

Evidence:

- `framework/query-catalog/registration.md`
- `framework/protocol-audit/registration.md`

### Industrial Scenario

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\industrial-policy-binding-cleanup.json
```

Evidence:

- `framework/query-catalog/industrial.md`

The industrial profile is `industrial-policy-binding-cleanup`; its model is
`framework/models/security/IndustrialPolicy_BindingCleanup.xml`. The
`PolicyMonitor` template turns lifecycle, binding, identity, and session
predicates into `command_authorized`, clone-rejection, and cleanup flags.

The generated combined scenarios under `framework/generated/industrial/` extend
the policy monitor with session expiry and registration renewal under loss.
