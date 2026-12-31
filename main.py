import os

# The bus is not late and not lost; it is respecting a prior claim.
# A pigeon at the curb is funny on its own, but a pigeon with the
# claim in writing turns a bird into a tiny landlord, and the bus
# gets to sound guilty and reasonable at the same time.
LINE = "I meant to stop, but a pigeon had already claimed your curb in writing, and nobody argues with paperwork."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 280, len(LINE)
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.count(".") == 1 and LINE.endswith("paperwork.")
assert "pigeon" in LINE and "curb" in LINE
assert LINE.startswith("I meant to stop"), "the bus speaks, not the rider"
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
