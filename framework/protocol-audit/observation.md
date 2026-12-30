# Observation Model Audit

This audit records the Observation models shipped in the artifact and their
relationship to the LwM2M Information Reporting interface at the abstraction
level used by the framework.

## Protocol facts preserved

At the framework level, Observation should preserve these protocol facts:

1. A Client enters an observing relationship only after Registration.
2. A Client sends Notify messages while the observation relation is active.
3. Confirmable notifications are acknowledged.
4. The Server can cancel the observation relation.
5. A CoAP Reset can cancel the observation relation.
6. OSCORE-style protection should prevent tampered or replayed notifications
   from being accepted without changing the core Observe/Notify order.
7. Notification counts are bounded in the executable models so that verification
   remains finite.

## Shipped models and profiles

| Model | Profile | Role | Queries |
| --- | --- | --- | ---: |
| `framework/models/core/Observation_Core.xml` | `observation-core` | Pure core: bounded Observe/Notify/ACK/cancel flow; no Reset, OSCORE, or stochastic extension. | 5 |
| `framework/models/security/Observation_LongLived_Reset.xml` | `observation-long-lived-reset` | Qualitative long-lived relation with multiple notifications, ACK handling, and a Reset cancellation path. | 6 |
| `framework/models/security/Observation_OSCORE_Security.xml` | `observation-oscore-security` | Qualitative OSCORE profile with replay and tamper attackers and normal-observation reachability. | 4 |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | `observation-long-lived-reset-smc` | SMC long-lived/reset profile with stochastic notification delivery and Reset probability. | 11 |
| `framework/models/smc/Smc_Observation_Non_Non.xml` | `observation-non-non` | SMC baseline without security or retransmission. | 5 |
| `framework/models/smc/Smc_Observation_OSCORE_Non.xml` | `observation-oscore-non` | SMC profile with OSCORE processing delay and no retransmission. | 3 |
| `framework/models/smc/Smc_Observation_OSCORE_Retransmission.xml` | `observation-oscore-retransmission` | SMC profile with OSCORE processing delay and bounded retransmission. | 3 |

Historical source models remain under `LwM2M Models/Level 2/Observation/` and
`LwM2M Models/Level 3/Observation/`; they are provenance inputs, not the
profile-referenced canonical models.

## Core and qualitative profiles

### `observation-core`

`Observation_Core.xml` contains `ObservationHandler` and `Client` templates. It
models a bounded observation relation: the handler selects a client, starts the
relation, receives notifications, sends ACK/cancel responses, and stops the
relation after `MAX_NOTIFICATIONS_PER_OBSERVATION`. Its five queries cover
deadlock freedom, completion, bounded notifications received, client-observed
reachability, and the notification bound. All five are satisfied.

### `observation-long-lived-reset`

`Observation_LongLived_Reset.xml` extends the core with a Reset branch
(`RESET_ENABLED`) and `coap_reset` handling. A Reset clears the active
observation relation and returns the client to `S_REGISTERED`. Its six queries
cover deadlock freedom, completion, multiple notifications before cancellation,
Reset reachability, Reset cancellation, and the bounded notification count.

### `observation-oscore-security`

`Observation_OSCORE_Security.xml` preserves the Observation automata and adds
`Attacker_Tamper`, `Attacker_Replay`, and `oscore_enabled`. The attacker
intercepts notifications, modifies or replays them, and forwards them to the
server-side handler. The profile has four queries: deadlock freedom, normal
observation reachability, OSCORE tamper blocking, and OSCORE replay blocking.

## SMC profiles

The SMC models add stochastic delivery/loss branches, OSCORE processing delays,
bounded retransmission, and timing bounds. Their query sets report completion
and delivery probabilities, expected received notifications, expected maximum
gaps, and expected retransmission counts.

- `observation-non-non`: baseline without security or retransmission;
- `observation-oscore-non`: security-processing delay only;
- `observation-oscore-retransmission`: security-processing delay plus
  retransmission;
- `observation-long-lived-reset-smc`: stochastic long-lived relation with
  Reset behavior.

## Query mapping

Descriptive query names, `verifyta --query-index` values, and formulas are
listed in `framework/query-catalog/observation.md`. The profile descriptors are
under `framework/profiles/observation-*.json`.

## Simplifications

The models abstract away:

- full LwM2M resource and notification payload contents;
- pmin/pmax/gt/lt/step notification attributes;
- detailed CoAP token and message-ID behavior;
- cryptographic OSCORE details and replay-window sizes;
- exact Reset notification content.

OSCORE is represented through integrity/freshness predicates and processing
delay, not as a complete cryptographic protocol proof.

## Reproduction

Run individual profiles from the repository root:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\observation-core.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\observation-long-lived-reset.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\observation-oscore-security.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\observation-non-non.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\observation-oscore-non.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\observation-oscore-retransmission.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\observation-long-lived-reset-smc.json
```

The SMC comparison batch is regenerated by `tools/run_paper_smc_comparison.ps1`.
