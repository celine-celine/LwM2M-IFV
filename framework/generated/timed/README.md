# Timed profile instances

Two qualitative profiles extended with deadlines, used to show that the
qualitative layer can carry deadline requirements. Both are generated from the
qualitative models by `tools/build_timed_variant.py`; the models are not edited
by hand.

| Model | Base | T_PROC | Deadline | Original queries |
| --- | --- | ---: | ---: | --- |
| `Bootstrap_Timed.xml` | `bootstrap/Bootstrap_Core.xml` | 5000 | 21000 | all satisfied |
| `Bootstrap_Timed_Late.xml` | same | 30000 | 21000 | completion unsatisfied |
| `Registration_Timed.xml` | `registration/Registration_Core.xml` | 5000 | 21000 | all satisfied |
| `Registration_Timed_Late.xml` | same | 30000 | 21000 | completion unsatisfied |

The `_Late` variants are the negative controls: the peer answers after the
deadline, so the client must time out and the completion query becomes
unsatisfiable. All other original queries keep their outcome.

## Generation

From the repository root:

```powershell
python tools/build_timed_variant.py framework/generated/timed/specs/bootstrap_timed.json
python tools/build_timed_variant.py framework/generated/timed/specs/bootstrap_timed_late.json
python tools/build_timed_variant.py framework/generated/timed/specs/registration_timed.json
python tools/build_timed_variant.py framework/generated/timed/specs/registration_timed_late.json
```

The generator asserts that every edit matches exactly once, so a silent no-op
aborts the build.

## Modeling obligations

The generator encodes the three obligations described in the paper:

1. time constraints only on locations that are neither committed nor urgent;
2. one label per kind per transition, so updates and guards are merged rather
   than appended;
3. a broadcast channel wherever a sender may address a peer that has already
   timed out.

Every violation of these was observed to produce either a time lock or a
silently dropped update; see the revision notes for the traces.