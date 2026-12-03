import os

ENTRY = "Tuesday, 14 February 2034 — the world ends when every AI agent submits its Valentine bounty at once and the judges simply give up."

assert ENTRY.strip() and len(ENTRY) <= 200, "entry fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
