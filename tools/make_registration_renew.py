"""Generate the SMC combined models (session renewal x packet loss).

Run from the repository root:

    python tools/make_registration_renew.py
    python tools/make_registration_renew.py --check

Base: Registration_SMC, which already satisfies the SMC requirements (a delay
bound on every location, probability weights, no handshake channels).

Change: the client renews its registration every RENEW_AT milliseconds. A
renewal is an ordinary registration exchange, so loss can exhaust the retry
budget and the session is lost. S_ERROR gets an idle self-loop: without it the
invariant on that location produces a time lock as soon as a renewal fails.
"""

import argparse
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from uppaal_edit import (
    insert_before_queries,
    insert_in_template,
    location_id,
    sub_once,
)

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "framework/models/smc/Registration_SMC.xml"
OUT = ROOT / "framework/generated/industrial"

MODELS = [
    (995, 5, "Registration_Renew_LowLoss.xml"),
    (970, 30, "Registration_Renew_HighLoss.xml"),
    (800, 200, "Registration_Renew_Severe.xml"),
]


def build(weight_success: int, weight_loss: int) -> str:
    text = SRC.read_text(encoding="utf-8")

    text = sub_once(
        text,
        r"const int MAX_RETRANSMIT = 4;",
        "const int MAX_RETRANSMIT = 4;\nconst int RENEW_AT = 15000;   // renewal interval",
        "renew constant",
    )

    text = sub_once(
        text,
        r'(<name[^>]*>S_REGISTERED</name>\s*<label kind="invariant"[^>]*>)t &lt;= REGISTRATION_DEADLINE',
        r"\1t &lt;= RENEW_AT",
        "registered invariant",
    )

    registered_id = location_id(text, "Client", "S_REGISTERED")
    register_id = location_id(text, "Client", "S_SEND_REGISTER")
    error_id = location_id(text, "Client", "S_ERROR")
    extra = f"""\t\t<transition id="id_renew">
\t\t\t<source ref="{registered_id}" />
\t\t\t<target ref="{register_id}" />
\t\t\t<label kind="guard">t &gt;= RENEW_AT</label>
\t\t\t<label kind="assignment">t = 0,
retry = 0</label>
\t\t</transition>
\t\t<transition id="id_error_idle">
\t\t\t<source ref="{error_id}" />
\t\t\t<target ref="{error_id}" />
\t\t\t<label kind="assignment">t = 0</label>
\t\t</transition>
\t"""
    text = insert_in_template(text, "Client", extra, "renewal transitions")

    text = sub_once(
        text,
        r"const int WEIGHT_REGISTER_SUCCESS = 995;",
        f"const int WEIGHT_REGISTER_SUCCESS = {weight_success};",
        "register success weight",
    )
    text = sub_once(
        text,
        r"const int WEIGHT_REGISTER_LOSS = 5;",
        f"const int WEIGHT_REGISTER_LOSS = {weight_loss};",
        "register loss weight",
    )
    text = sub_once(
        text,
        r"const int WEIGHT_OBJECT_SUCCESS = 995;",
        f"const int WEIGHT_OBJECT_SUCCESS = {weight_success};",
        "object success weight",
    )
    text = sub_once(
        text,
        r"const int WEIGHT_OBJECT_LOSS = 5;",
        f"const int WEIGHT_OBJECT_LOSS = {weight_loss};",
        "object loss weight",
    )

    query = """\t\t<query>
\t\t\t<formula>Pr[&lt;=210000;200] (&lt;&gt; registration_failed[0])</formula>
\t\t\t<comment>Probability that a session renewal fails within the run.</comment>
\t\t</query>
\t\t<query>
\t\t\t<formula>E[&lt;=210000;200] (max: retransmission_count[0])</formula>
\t\t\t<comment>Retransmissions spent on keeping the session alive.</comment>
\t\t</query>
"""
    text = insert_before_queries(text, query, "renewal queries")
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare the tracked outputs against fresh generations without writing",
    )
    args = parser.parse_args()

    for weight_success, weight_loss, out_name in MODELS:
        text = build(weight_success, weight_loss)
        try:
            ET.fromstring(text)
        except ET.ParseError as exc:
            raise SystemExit(f"{out_name}: generated XML is invalid: {exc}")

        dst = OUT / out_name
        rel = dst.relative_to(ROOT)
        if args.check:
            if not dst.exists():
                raise SystemExit(f"check failed: {rel} does not exist")
            if dst.read_text(encoding="utf-8") != text:
                raise SystemExit(
                    f"check failed: {rel} differs from the regenerated model"
                )
            print(f"check ok: {rel}")
            continue

        dst.write_text(text, encoding="utf-8")
        print(f"wrote {rel}")


if __name__ == "__main__":
    main()
