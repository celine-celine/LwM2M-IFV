# Bootstrap Model Audit

This audit records the Bootstrap models shipped in the artifact and their
relationship to the LwM2M Bootstrap interface at the abstraction level used by
the framework.

## Protocol facts preserved

At the framework level, Bootstrap should preserve these protocol facts:

1. A Client starts in an unconfigured or initial state.
2. The Client initiates Bootstrap with a Bootstrap Server.
3. The Bootstrap Server provisions security/server configuration objects.
4. The Client verifies and stores the received configuration.
5. A Client is considered bootstrapped only after accepting a valid configuration.
6. A fake Bootstrap Server or tampered configuration must not lead to successful bootstrap.
7. Security mechanisms such as DTLS should abstractly provide server authentication
   and protect the Bootstrap exchange from MITM/fake-server tampering.

## Shipped models and profiles

| Model | Profile | Role | Queries |
| --- | --- | --- | ---: |
| `framework/models/core/Bootstrap_Core.xml` | `bootstrap-core` | Pure protocol core: two clients, one Bootstrap Server, client-side configuration verification; no attacker or security extensions. | 3 |
| `framework/models/security/Bootstrap_Protected.xml` | `bootstrap-protected` | Protected profile: includes `FakeBootstrapServer` and `MitmTamper`; `DTLS_ENABLED = true` disables the fake/tampered paths. | 6 |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | `bootstrap-no-dtls-attack` | Attack profile: `DTLS_ENABLED = false` and `ATTACK_PROFILE = true`; fake/tampered configurations are reachable and rejected. | 9 |
| `framework/models/smc/Bootstrap_SMC.xml` | `bootstrap-smc` | SMC reliability profile with DTLS handshake delay, configuration loss, timeout, retransmission, and onboarding deadline. | 4 |

Related generated models:

- `framework/generated/timed/Bootstrap_Timed.xml` and `Bootstrap_Timed_Late.xml`:
  deadline extensions generated from `Bootstrap_Core.xml` by
  `tools/build_timed_variant.py`.
- `framework/generated/timed/specs/bootstrap_timed*.json`: their specifications.

Historical source models remain under `LwM2M Models/Level 2/Bootstrap/` and
`LwM2M Models/Level 3/Bootstrap/`; they are provenance inputs, not the
profile-referenced models above.

## Core, protected, and attack behavior

### `bootstrap-core`

`Bootstrap_Core.xml` contains only `BootstrapServer` and `Client` templates. The
system has three processes (`Client0`, `Client1`, `BootstrapServer1`). It has no
attacker templates, no DTLS constant, and no fake/tampered branches. Its three
queries are:

- deadlock freedom;
- both clients can complete Bootstrap;
- a bootstrapped client has a verified configuration.

### `bootstrap-protected`

`Bootstrap_Protected.xml` instantiates the attacker templates but guards them
off with `DTLS_ENABLED = true`:

```text
DTLS_ENABLED = true
MITM_ENABLED = true
FAKE_BS_ENABLED = true
```

The system has seven processes: two clients, one Bootstrap Server, two Fake
Bootstrap Servers, and two MITM processes. The Server always performs the normal
configuration exchange; the fake and tampered branches are disabled by
`!DTLS_ENABLED` guards. All six profile queries are satisfied.

### `bootstrap-no-dtls-attack`

`Bootstrap_NoDTLS_Attack.xml` sets:

```text
DTLS_ENABLED = false
MITM_ENABLED = true
FAKE_BS_ENABLED = true
ATTACK_PROFILE = true
```

It also contains the Server-side `ATTACK_PROFILE` branch: under the attack
profile the Server does not send the normal configuration, so fake/tampered
configurations are provided by the attacker processes. The attacker guards
additionally require the target client to be in `CLIENT_STATE_BOOTSTRAPPING`.
The expected outcome is:

- `both_clients_bootstrap` is not satisfied (there is no successful normal
  onboarding under the attack profile);
- fake/tampered configurations are reachable and lead to `client_error`;
- only valid configurations lead to a trusted Bootstrap state.

## Query mapping

The descriptive query names, `verifyta --query-index` values, and formulas are
listed in `framework/query-catalog/bootstrap.md`. The relevant profile
descriptors are:

- `framework/profiles/bootstrap-core.json`
- `framework/profiles/bootstrap-protected.json`
- `framework/profiles/bootstrap-no-dtls-attack.json`
- `framework/profiles/bootstrap-smc.json`

## Simplifications

The models abstract away:

- exact LwM2M Security Object and Server Object content;
- detailed CoAP message codes;
- cryptographic details of DTLS;
- credential storage formats;
- Bootstrap delete/write operation granularity.

DTLS is modeled through authentication/integrity effects rather than
cryptographic proof.

## Reproduction

Run individual profiles from the repository root:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\bootstrap-core.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\bootstrap-protected.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\bootstrap-no-dtls-attack.json
powershell -ExecutionPolicy Bypass -File .\tools\run_framework_profile.ps1 -Profile .\framework\profiles\bootstrap-smc.json
```

Regenerate the timed models with `tools/build_timed_variant.py` and the four
specifications under `framework/generated/timed/specs/`.
