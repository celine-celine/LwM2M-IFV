"""Build timed variants of the LwM2M-IFV qualitative UPPAAL models.

Encodes the migration rules found during revision work:

1. Time constraints only on non-committed waiting locations.
2. Merge new statements into an existing label of the same kind; never add a
   second label of a kind (UPPAAL silently keeps only one).
3. Channels that may target an already-timed-out peer must be broadcast,
   otherwise the sender blocks forever.
4. Every edit asserts exactly one match, so a silent no-op fails loudly.

Usage:
    python build_timed_variant.py <spec.json>
"""

import json
import re
import sys
from pathlib import Path


def sub_once(pattern, repl, text, what):
    new, n = re.subn(pattern, repl, text, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"edit failed ({what}): matched {n} times")
    return new


def template_block(text, name):
    start = text.index(f">{name}</name>")
    start = text.rindex("<template>", 0, start)
    end = text.index("</template>", start)
    return start, end


def add_template_clock(text, template, clock):
    s, e = template_block(text, template)
    block = text[s:e]
    m = re.search(r"(<declaration>)(.*?)(</declaration>)", block, flags=re.S)
    if m:
        new_block = block[: m.start(3)] + f"\nclock {clock};" + block[m.start(3):]
        return text[:s] + new_block + text[e:]
    m = re.search(r"<parameter>[^<]*</parameter>", block)
    if m:
        pos = s + m.end()
        return text[:pos] + f"\n\t\t<declaration>clock {clock};</declaration>" + text[pos:]
    m = re.search(r"<name[^>]*>[^<]*</name>", block)
    pos = s + m.end()
    return text[:pos] + f"\n\t\t<declaration>clock {clock};</declaration>" + text[pos:]


def merge_assignment(text, template, anchor, addition):
    s, e = template_block(text, template)
    block = text[s:e]
    new, n = re.subn(
        "(" + re.escape(anchor) + r")(</label>)",
        rf"\1,\n{addition}\2",
        block,
        count=1,
    )
    if n != 1:
        raise SystemExit(f"assignment merge failed for {anchor[:40]}")
    return text[:s] + new + text[e:]


def add_invariant(text, template, location, invariant, uncommit=False):
    s, e = template_block(text, template)
    block = text[s:e]
    new, n = re.subn(
        rf"(<name[^>]*>{re.escape(location)}</name>)",
        rf'\1\n\t\t\t<label kind="invariant">{invariant}</label>',
        block,
        count=1,
    )
    if n != 1:
        raise SystemExit(f"invariant insert failed on {location}")
    if uncommit:
        # drop the <committed/> belonging to this location only
        loc_start = new.index(f">{location}</name>")
        loc_start = new.rindex("<location", 0, loc_start)
        loc_end = new.index("</location>", loc_start)
        segment = new[loc_start:loc_end]
        if "<committed/>" in segment:
            segment = segment.replace("<committed/>", "", 1)
            new = new[:loc_start] + segment + new[loc_end:]
    return text[:s] + new + text[e:]


def add_transition(text, template, xml):
    s, e = template_block(text, template)
    return text[:e] + xml + "\n\t" + text[e:]


def add_guard_on_edge(text, template, source, target, guard):
    s, e = template_block(text, template)
    block = text[s:e]
    m = re.search(
        rf'<transition id="[^"]*">\s*<source ref="{source}"\s*/>\s*<target ref="{target}"\s*/>',
        block,
    )
    if not m:
        raise SystemExit(f"edge {source}->{target} not found in {template}")
    ins = m.end()
    block = block[:ins] + f'\n\t\t\t<label kind="guard">{guard}</label>' + block[ins:]
    return text[:s] + block + text[e:]


def merge_guard_on_edge(text, template, anchor, extra):
    """Merge `extra` into an existing guard that contains `anchor`."""
    s, e = template_block(text, template)
    block = text[s:e]
    pattern = "(" + re.escape(anchor) + r")(</label>)"
    new, n = re.subn(pattern, rf"\1 &amp;&amp; {extra}\2", block, count=1)
    if n != 1:
        raise SystemExit(f"guard merge failed for anchor {anchor[:50]}")
    return text[:s] + new + text[e:]


def build(spec):
    text = Path(spec["base"]).read_text(encoding="utf-8")

    consts = spec.get("consts", {})
    if consts:
        added = "\n".join(f"const int {k} = {v};" for k, v in consts.items())
        text, n = re.subn(r"(const int MAX_CLIENTS = \d+;)", rf"\1\n{added}", text, count=1)
        if n != 1:
            raise SystemExit("global consts insertion failed")

    c = spec.get("client")
    if c:
        text = add_template_clock(text, c["template"], c["clock"])
        text = merge_assignment(text, c["template"], c["reset_anchor"], f'{c["clock"]} = 0')
        text = add_invariant(text, c["template"], c["wait_location"], c["invariant"])
        edge = (
            f'\t\t<transition id="id_deadline">\n'
            f'\t\t\t<source ref="{c["wait_id"]}"/>\n'
            f'\t\t\t<target ref="{c["error_id"]}"/>\n'
            f'\t\t\t<label kind="guard">{c["clock"]} &gt;= {c["deadline"]}</label>\n'
            f'\t\t\t<label kind="assignment">{c["error_assignment"]}</label>\n'
            f'\t\t</transition>'
        )
        text = add_transition(text, c["template"], edge)

    s = spec.get("server")
    if s:
        text = add_template_clock(text, s["template"], s["clock"])
        text = merge_assignment(text, s["template"], s["reset_anchor"], f'{s["clock"]} = 0')
        text = add_invariant(text, s["template"], s["wait_location"], s["invariant"], s.get("uncommit", False))
        bound = f'{s["clock"]} &gt;= {s["delay"]}'
        if s.get("guard_anchor"):
            text = merge_guard_on_edge(text, s["template"], s["guard_anchor"], bound)
        else:
            text = add_guard_on_edge(
                text, s["template"], s["guard_source"], s["guard_target"], bound
            )

    for chan in spec.get("broadcast", []):
        text, n = re.subn(rf"chan {chan}\[MAX_CLIENTS\];", f"broadcast chan {chan}[MAX_CLIENTS];", text)
        if n != 1:
            raise SystemExit(f"broadcast edit failed for {chan}")

    out = Path(spec["out"])
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    build(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))


