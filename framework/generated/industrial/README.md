# Industrial and combined models

`IndustrialPolicy_BindingCleanup.xml` is the hand-written policy-monitor
scenario. The other four files are generated combined scenarios.

## Qualitative combination: expiry x authorization

`Industrial_Expiry.xml` (generator: `tools/make_industrial_expiry.py`) adds a
session clock to the `PolicyMonitor`. Every `LIFETIME` milliseconds the monitor
revokes command authorization and raises `session_expired`; a successful policy
admission clears the flag again.

The clock deliberately lives in the monitor and not in the registration server.
With the clock in the server, the forced expiry can fire while a client is
committed at `S_SEND_DEREGISTER` waiting for the matching synchronisation, and
the model deadlocks. The monitor takes part in no committed handshake, so the
expiry cannot steal a synchronisation partner.

Queries: the ten original queries plus

```
A[] not (command_authorized[0] and session_expired)
```

## Quantitative combination: renewal x loss

`Registration_Renew_{LowLoss,HighLoss,Severe}.xml` (generator:
`tools/make_registration_renew.py`) extend `registration/Registration_SMC.xml`
so that the client renews its registration every `RENEW_AT` milliseconds. A
renewal is an ordinary registration exchange, so packet loss consumes the retry
budget and can end the session.

`S_ERROR` carries an idle self-loop. Without it, the invariant on that location
produces a time lock as soon as a renewal fails, which is exactly the class of
fault the qualitative models avoid by construction.

Results (seed 20260724, 210 s, 200 runs):

| Model | Loss | Renewal failures | Retransmissions, E(max) |
| --- | --- | --- | --- |
| LowLoss | 5/1000 | 0/200 | 0.175 +/- 0.060 |
| HighLoss | 30/1000 | 0/200 | 0.845 +/- 0.124 |
| Severe | 200/1000 | 14/200 | 6.635 +/- 0.390 |

## Regeneration

From the repository root:

```powershell
python tools/make_industrial_expiry.py
python tools/make_registration_renew.py
```

Both scripts assert that every edit matches exactly once; a silent no-op aborts
the build.