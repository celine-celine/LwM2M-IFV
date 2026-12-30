"""Generate the combined industrial model (session lifetime x authorization).

Run from the repository root:

    python tools/make_industrial_expiry.py
    python tools/make_industrial_expiry.py --check

The session clock lives in the PolicyMonitor, which does not take part in the
committed handshakes of the registration and deregistration paths. Placing it
in the registration server instead lets the forced expiry steal the partner of
a client committed at S_SEND_DEREGISTER, which deadlocks the model.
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
SRC = ROOT / "framework/models/security/IndustrialPolicy_BindingCleanup.xml"
DST = ROOT / "framework/generated/industrial/Industrial_Expiry.xml"


def build() -> str:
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

    monitor_id = location_id(text, "PolicyMonitor", "S_MONITOR")
    expiry = f"""\t\t<transition id="id_session_expiry">
\t\t\t<source ref="{monitor_id}" />
\t\t\t<target ref="{monitor_id}" />
\t\t\t<label kind="guard">mt &gt;= LIFETIME</label>
\t\t\t<label kind="assignment">mt = 0,
session_expired = true,
command_authorized[0] = false,
command_authorized[1] = false</label>
\t\t</transition>
\t"""
    text = insert_in_template(
        text, "PolicyMonitor", expiry, "monitor expiry transition"
    )

    query = """\t\t<query>
\t\t\t<formula>A[] not (command_authorized[0] and session_expired)</formula>
\t\t\t<comment>A session that has expired is never command-authorized.</comment>
\t\t</query>
"""
    text = insert_before_queries(text, query, "expiry query")
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare the tracked output against a fresh generation without writing",
    )
    args = parser.parse_args()

    text = build()
    try:
        ET.fromstring(text)
    except ET.ParseError as exc:
        raise SystemExit(f"generated XML is invalid: {exc}")

    rel = DST.relative_to(ROOT)
    if args.check:
        if not DST.exists():
            raise SystemExit(f"check failed: {rel} does not exist")
        if DST.read_text(encoding="utf-8") != text:
            raise SystemExit(f"check failed: {rel} differs from the regenerated model")
        print(f"check ok: {rel}")
        return

    DST.write_text(text, encoding="utf-8")
    print(f"wrote {rel}")


if __name__ == "__main__":
    main()
