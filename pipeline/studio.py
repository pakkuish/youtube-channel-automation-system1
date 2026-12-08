#!/usr/bin/env python3
"""Per-video production state machine with mandatory owner approval gates.

Publishing is impossible unless the topic, script and final gates are all
approved. Every action is appended to an audit log.
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATE = ROOT / "state.json"
AUDIT = ROOT / "audit.log"

# (stage, gate required to ENTER this stage)
STAGES = [
    ("topic_research", None),
    ("ideas", None),
    ("script_draft", "topic"),
    ("script_final", "script"),
    ("voiceover", "script"),
    ("visuals", "script"),
    ("music", "script"),
    ("edit", "script"),
    ("thumbnails", "script"),
    ("seo", "script"),
    ("compliance", "script"),
    ("final_review", "script"),
    ("scheduled", "final"),
    ("monitoring", "final"),
]
GATES = ("topic", "script", "final")
GATE_AT = {"topic": "ideas", "script": "script_draft", "final": "final_review"}


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {"videos": {}}


def save(state):
    STATE.write_text(json.dumps(state, indent=2))


def audit(msg):
    with AUDIT.open("a") as f:
        f.write(f"{now()}  {msg}\n")


def get(state, vid):
    v = state["videos"].get(vid)
    if not v:
        sys.exit(f"No video {vid}")
    return v


def cmd_new(a, s):
    vid = f"V{len(s['videos']) + 1:03d}"
    s["videos"][vid] = {"title": a.title, "stage": STAGES[0][0],
                        "approvals": {}, "created": now()}
    audit(f"{vid} created: {a.title}")
    print(vid)


def cmd_status(a, s):
    if not s["videos"]:
        print("No videos yet.")
    for vid, v in s["videos"].items():
        gates = " ".join(f"{g}:{'Y' if g in v['approvals'] else '-'}" for g in GATES)
        print(f"{vid}  {v['stage']:<15} [{gates}]  {v['title']}")


def cmd_advance(a, s):
    v = get(s, a.id)
    names = [n for n, _ in STAGES]
    i = names.index(v["stage"])
    if i == len(STAGES) - 1:
        sys.exit(f"{a.id} is already at the final stage.")
    nxt, gate = STAGES[i + 1]
    if gate and gate not in v["approvals"]:
        sys.exit(f"BLOCKED: '{nxt}' needs owner approval of gate '{gate}'. "
                 f"Run: studio.py approve {a.id} --gate {gate}")
    v["stage"] = nxt
    audit(f"{a.id} -> {nxt}")
    print(f"{a.id} -> {nxt}")


def cmd_approve(a, s):
    v = get(s, a.id)
    names = [n for n, _ in STAGES]
    # A gate can be approved once the video has reached its review stage; this also
    # covers re-approval after a rejection (e.g. the script changed after approval).
    if names.index(v["stage"]) < names.index(GATE_AT[a.gate]):
        sys.exit(f"Gate '{a.gate}' is reviewed at stage '{GATE_AT[a.gate]}'; "
                 f"{a.id} is only at '{v['stage']}'.")
    v["approvals"][a.gate] = {"by": a.by, "at": now(), "note": a.note}
    audit(f"{a.id} APPROVED gate={a.gate} by={a.by} note={a.note!r}")
    print(f"{a.id}: gate '{a.gate}' approved")


def cmd_reject(a, s):
    v = get(s, a.id)
    v["approvals"].pop(a.gate, None)
    audit(f"{a.id} REJECTED gate={a.gate} note={a.note!r}")
    print(f"{a.id}: gate '{a.gate}' rejected - revise and resubmit")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new"); n.add_argument("title")
    sub.add_parser("status")
    ad = sub.add_parser("advance"); ad.add_argument("id")
    for name in ("approve", "reject"):
        q = sub.add_parser(name)
        q.add_argument("id")
        q.add_argument("--gate", choices=GATES, required=True)
        q.add_argument("--note", default="")
        if name == "approve":
            q.add_argument("--by", default="owner")
    a = p.parse_args()
    s = load()
    {"new": cmd_new, "status": cmd_status, "advance": cmd_advance,
     "approve": cmd_approve, "reject": cmd_reject}[a.cmd](a, s)
    save(s)


if __name__ == "__main__":
    main()
