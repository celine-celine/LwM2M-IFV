"""Generate the SMC combined models (session renewal x packet loss).

Run from the repository root:

    python tools/make_registration_renew.py

Base: Registration_SMC, which already satisfies the SMC requirements (a delay
bound on every location, probability weights, no handshake channels).

Change: the client renews its registration every RENEW_AT milliseconds. A
renewal is an ordinary registration exchange, so loss can exhaust the retry
budget and the session is lost. S_ERROR gets an idle self-loop: without it the
invariant on that location produces a time lock as soon as a renewal fails.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "framework/generated/registration/Registration_SMC.xml"
OUT = ROOT / "framework/generated/industrial"

MODELS = [
    (995, 5, "Registration_Renew_LowLoss.xml"),
    (970, 30, "Registration_Renew_HighLoss.xml"),
    (800, 200, "Registration_Renew_Severe.xml"),
]


def sub_once(text, pattern, repl, what):
    new, n = re.subn(pattern, repl, text, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"{what}: matched {n} times")
    return new


def build(weight_success: int, weight_loss: int, out_name: str) -> None:
    text = SRC.read_text(encoding="utf-8")

    text = sub_once(
        text,
        r"const int MAX_RETRANSMIT = 4;",
        "const int MAX_RETRANSMIT = 4;\nconst int RENEW_AT = 15000;   // renewal interval",
        "renew constant",
    )

    text = sub_once(
        text,
        r"(<name[^>]*>S_REGISTERED</name>\s*<label kind=\"invariant\"[^>]*>)t &lt;= REGISTRATION_DEADLINE",
        r"\1t &lt;= RENEW_AT",
        "registered invariant",
    )

    start = text.index(">Client</name>")
    end = text.index("</template>", start)
    extra = """\t\t<transition id="id_renew">
\t\t\t<source ref="id15" />
\t\t\t<target ref="id10" />
\t\t\t<label kind="guard">t &gt;= RENEW_AT</label>
\t\t\t<label kind="assignment">t = 0,
retry = 0</label>
\t\t</transition>
\t\t<transition id="id_error_idle">
\t\t\t<source ref="id16" />
\t\t\t<target ref="id16" />
\t\t\t<label kind="assignment">t = 0</label>
\t\t</transition>
\t"""
    text = text[:end] + extra + text[end:]

    text = text.replace("WEIGHT_REGISTER_SUCCESS = 995", f"WEIGHT_REGISTER_SUCCESS = {weight_success}")
    text = text.replace("WEIGHT_REGISTER_LOSS = 5", f"WEIGHT_REGISTER_LOSS = {weight_loss}")
    text = text.replace("WEIGHT_OBJECT_SUCCESS = 995", f"WEIGHT_OBJECT_SUCCESS = {weight_success}")
    text = text.replace("WEIGHT_OBJECT_LOSS = 5", f"WEIGHT_OBJECT_LOSS = {weight_loss}")

    query = """\t\t<query>
\t\t\t<formula>Pr[&lt;=210000;200] (&lt;&gt; registration_failed[0])</formula>
\t\t\t<comment>Probability that a session renewal fails within the run.</comment>
\t\t</query>
\t\t<query>
\t\t\t<formula>E[&lt;=210000;200] (max: retransmission_count[0])</formula>
\t\t\t<comment>Retransmissions spent on keeping the session alive.</comment>
\t\t</query>
"""
    queries_end = text.index("</queries>")
    text = text[:queries_end] + query + text[queries_end:]

    dst = OUT / out_name
    dst.write_text(text, encoding="utf-8")
    print(f"wrote {dst.relative_to(ROOT)}")


if __name__ == "__main__":
    for success, loss, name in MODELS:
        build(success, loss, name)
