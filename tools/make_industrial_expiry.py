"""Generate the combined industrial model (session lifetime x authorization).

Run from the repository root:

    python tools/make_industrial_expiry.py

The session clock lives in the PolicyMonitor, which does not take part in the
committed handshakes of the registration and deregistration paths. Placing it
in the registration server instead lets the forced expiry steal the partner of
a client committed at S_SEND_DEREGISTER, which deadlocks the model.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "framework/generated/industrial/IndustrialPolicy_BindingCleanup.xml"
DST = ROOT / "framework/generated/industrial/Industrial_Expiry.xml"


def sub_once(text, pattern, repl, what):
    new, n = re.subn(pattern, repl, text, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"{what}: matched {n} times")
    return new


text = SRC.read_text(encoding="utf-8")

text = sub_once(
    text,
    r"bool command_authorized\[MAX_CLIENTS\];",
    "bool command_authorized[MAX_CLIENTS];\n"
    "bool session_expired = false;\n"
    "const int LIFETIME = 21000;",
    "globals",
)

text = sub_once(
    text,
    r"(<name[^>]*>PolicyMonitor</name>)",
    r"\1\n\t\t<declaration>clock mt;</declaration>",
    "monitor clock",
)

text = sub_once(
    text,
    r"(<name[^>]*>S_MONITOR</name>)",
    r'\1\n\t\t\t<label kind="invariant">mt &lt;= LIFETIME</label>',
    "monitor invariant",
)

text = sub_once(
    text,
    re.escape("command_authorized[c] = true"),
    "command_authorized[c] = true, session_expired = false",
    "admission clears expiry",
)

monitor_pos = text.index(">PolicyMonitor</name>")
monitor_end = text.index("</template>", monitor_pos)
expiry = """\t\t<transition id="id_session_expiry">
\t\t\t<source ref="id53" />
\t\t\t<target ref="id53" />
\t\t\t<label kind="guard">mt &gt;= LIFETIME</label>
\t\t\t<label kind="assignment">mt = 0,
session_expired = true,
command_authorized[0] = false,
command_authorized[1] = false</label>
\t\t</transition>
\t"""
text = text[:monitor_end] + expiry + text[monitor_end:]

query = """\t\t<query>
\t\t\t<formula>A[] not (command_authorized[0] and session_expired)</formula>
\t\t\t<comment>A session that has expired is never command-authorized.</comment>
\t\t</query>
"""
queries_end = text.index("</queries>")
text = text[:queries_end] + query + text[queries_end:]

DST.write_text(text, encoding="utf-8")
print(f"wrote {DST.relative_to(ROOT)}")
