# Timed profile instances

Two qualitative profiles extended with deadlines, used to show that the
qualitative layer can carry deadline requirements. Both are generated from the
qualitative models by `tools/build_timed_variant.py`.

| Model | Base | T_PROC | Deadline | Original queries |
| --- | --- | ---: | ---: | --- |
| `Bootstrap_Timed.xml` | `framework/models/security/Bootstrap_Protected.xml` | 5000 | 21000 | all satisfied |
| `Bootstrap_Timed_Late.xml` | same | 30000 | 21000 | completion unsatisfied |
| `Registration_Timed.xml` | `framework/models/core/Registration_Core.xml` | 5000 | 21000 | all satisfied |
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

Each `.json` file is an input specification passed as an argument to
`build_timed_variant.py`.

The JSON specification is a design input rather than an automatically inferred
artifact: waiting locations, clock bounds, and broadcast channels are chosen by
a human or with LLM assistance. The generator applies the edits deterministically
and asserts that each edit matches exactly one model element, so a silent no-op
aborts the build.
