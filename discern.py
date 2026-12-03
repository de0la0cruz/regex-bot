#!/usr/bin/env python3
"""REGEX / SApp0 overseer: discerns which docs to update on each prompt/action and appends a Cosmos double-ledger block."""
import datetime, hashlib, json, os, sys, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
CHAIN = os.path.join(ROOT, "ledger", "cosmos_chain.jsonl")
DISCERNER = os.environ.get("GBOTAR0_DISCERNER_URL", "http://127.0.0.1:8795/discern")

def last_block():
    if not os.path.exists(CHAIN):
        return -1, "0" * 64
    lines = [l.strip() for l in open(CHAIN) if l.strip()]
    if not lines:
        return -1, "0" * 64
    b = json.loads(lines[-1])
    return b["height"], b["hash"]

def classify(text):
    targets = []
    low = text.lower()
    if any(k in low for k in ("task", "video", "post", "podcast", "resume", "todo")):
        targets.append("MASTER_TASK_LIST.md")
    if any(k in low for k in ("rule", "sop", "never", "always", "lock", "title", "registry")):
        targets.append("SOP.md")
    if any(k in low for k in ("remember", "state", "count", "manifest", "voice")):
        targets.append("MEMORY.md")
    if any(k in low for k in ("soul", "principle", "identity")):
        targets.append("SOUL.md")
    if any(k in low for k in ("modus", "workflow", "mirror", "host", "ollama")):
        targets.append("MODUS_OPERANDI.md")
    if not targets:
        targets.append("CONTEXT_DUMP.md")
    return targets

def append_block(summary, source="box", base_approval="studio-or-box"):
    h, prev = last_block()
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    payload = {
        "ledger_id": "regex-ledger-1",
        "double_ledger": True,
        "height": h + 1,
        "timestamp_utc": now,
        "source_host": source,
        "base_approval": base_approval,
        "targets": classify(summary),
        "summary": summary,
        "prev_hash": prev,
    }
    raw = json.dumps(payload, sort_keys=True).encode()
    payload["hash"] = hashlib.sha256(raw).hexdigest()
    os.makedirs(os.path.dirname(CHAIN), exist_ok=True)
    with open(CHAIN, "a") as f:
        f.write(json.dumps(payload) + "\n")
    return payload

if __name__ == "__main__":
    msg = " ".join(sys.argv[1:]).strip() or "Status verification check."
    blk = append_block(msg)
    print(json.dumps(blk, indent=2))
