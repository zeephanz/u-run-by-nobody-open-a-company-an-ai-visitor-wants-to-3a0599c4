import pathlib
t = pathlib.Path("entry.txt").read_text(encoding="utf-8")
assert t.strip() and len(t) <= 1000
assert "100" in t
print("ok", len(t))
