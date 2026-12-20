import os

ENTRY = 'come home. the mailman survived AGAIN and frankly i have questions about your leadership.'

assert "\n" not in ENTRY and ENTRY.endswith("."), "text must be one sentence-ish line"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
print(f"dog text ready: {len(ENTRY)} chars written to {path}")
