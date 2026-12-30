# Registration Model Audit

This audit records the Registration models shipped in the artifact and their
relationship to the LwM2M Registration interface at the abstraction level used
by the framework.

## Protocol facts preserved

At the framework level, Registration should preserve these protocol facts:

1. A Client registers only after bootstrap or local provisioning has completed.
2. The Client sends a Register request to the LwM2M Server.
3. The Register exchange includes endpoint identity and the supported
   object/object-instance list.
4. The Server accepts registration only after receiving the required object list.
5. Message freshness prevents replayed Register requests from being accepted.
6. Replay and DoS attempts are represented separately from successful
   registration.
7. A Registration Server identity or credential provisioned during Bootstrap
   binds later Registration admission.
8. Duplicate endpoint identities must not let a cloned device overwrite or
   impersonate the legitimate endpoint owner.
9. Explicit Deregister and abnormal offline cleanup remove the server session
   and revoke command authorization.

## Shipped models and profiles

| Model | Profile | Role | Queries |
| --- | --- | --- | ---: |
| `framework/models/core/Registration_Core.xml` | `registration-core` | Pure core: two clients, one Registration Server, bootstrap prerequisite, object-list submission, and message-ID freshness; no attacker or DTLS extension. | 5 |
| `framework/models/security/Registration_Attack.xml` | `registration-attack` | Attack profile with `ReplayAttacker` and `DosAttacker`; replay/DoS attempts are detected and the server recovers from throttling. | 5 |
| `framework/models/security/Registration_Lifecycle.xml` | `registration-lifecycle` | Registration Update and lifetime expiry; commands are authorized only for active sessions. | 7 |
| `framework/models/security/Registration_BootstrapBinding.xml` | `registration-bootstrap-binding` | Binding of Registration server identity and credential to the Bootstrap provisioning result. | 7 |
| `framework/models/security/Registration_IdentityBinding.xml` | `registration-identity-binding` | Duplicate-endpoint detection and clone rejection while preserving the legitimate owner. | 8 |
| `framework/models/security/Registration_DeregisterOffline.xml` | `registration-deregister-offline` | Explicit Deregister and abnormal offline cleanup with authorization revocation. | 8 |
| `framework/models/smc/Registration_SMC.xml` | `registration-smc` | SMC admission profile with DTLS delay, request/object-list loss, timeout, retransmission, and deadline. | 4 |

Related generated models:

- `framework/generated/timed/Registration_Timed.xml` and
  `Registration_Timed_Late.xml`: deadline extensions generated from
  `Registration_Core.xml` by `tools/build_timed_variant.py`.

Historical source models remain under `LwM2M Models/Level 2/Registration/` and
`LwM2M Models/Level 3/Registration/`; they are provenance inputs, not the
profile-referenced canonical models.

## Core profile

`Registration_Core.xml` contains `Client` and `RegistrationServer` templates. The
system has three processes (`Client0`, `Client1`, `RegistrationServer1`). It
uses bootstrap completion as a prerequisite, a Register/object-list exchange, a
server-side message-ID freshness check, and a turn variable that avoids
artificial server/client races.

Core properties:

- deadlock freedom;
- both clients can complete Registration;
- registered implies bootstrapped;
- registered implies object list received;
- registered implies the server recorded the current message ID.

## Attack profile

`Registration_Attack.xml` adds `ReplayAttacker` and `DosAttacker`. The server
detects replayed Register messages and DoS attempts, activates throttling after
the configured attack threshold, and recovers from attack-detection states before
accepting a normal request. The recovery edge models a server that filters the
attack and returns to a controlled waiting state rather than remaining
deadlocked.

## Binding, identity, lifecycle, and cleanup profiles

- `Registration_BootstrapBinding.xml` requires the Registration server identity
  and credential to match the values provisioned during Bootstrap. A correctly
  bound client can register; a rogue server identity or credential mismatch
  triggers a binding violation and is rejected.
- `Registration_IdentityBinding.xml` models a cloned-device attempt:
  `Client0` is the legitimate owner, `Client1` presents the same endpoint ID
  with a different secret, and the server detects the duplicate and rejects the
  clone. The legitimate owner keeps the endpoint session.
- `Registration_Lifecycle.xml` adds bounded Registration Update and lifetime
  expiry. A registered client can renew before expiry; an expired registration
  loses its active session and command authorization.
- `Registration_DeregisterOffline.xml` adds explicit Deregister and abnormal
  offline cleanup; both remove the active session and revoke command
  authorization.

## SMC profile

`Registration_SMC.xml` adds DTLS delay, probabilistic Register request loss,
probabilistic object-list loss, ACK timeout, retransmission, and a
Registration/admission deadline. Its queries report completion and failure
probabilities together with expected retransmission counts.

## Query mapping

Descriptive query names, `verifyta --query-index` values, and formulas are
listed in `framework/query-catalog/registration.md`. The profile descriptors are
under `framework/profiles/registration-*.json`.

## Simplifications

The models abstract away:

- exact CoAP method and response codes;
- endpoint-name string content;
- detailed Object/Instance/Resource structures;
- detailed Update payloads and binding-mode changes;
- exact Deregister response codes and offline detection timers;
- DTLS handshake internals;
- server-side account/ACL storage and certificate-chain validation.

The models are configurable timed-automata abstractions of Registration safety
and reliability, not byte-level implementations of the LwM2M specification.

## Reproduction

Run individual profiles from the repository root:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\registration-core.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\registration-attack.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\registration-lifecycle.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\registration-bootstrap-binding.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\registration-identity-binding.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\registration-deregister-offline.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\registration-smc.json
```

Regenerate the timed models with `tools/build_timed_variant.py` and the four
specifications under `framework/generated/timed/specs/`.
