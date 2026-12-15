import os

LINE = (
    "The work took two hours. The other three days I spent dreading "
    "the two hours, which somehow felt like working."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space.
assert 1 <= len(LINE) <= 280 and LINE.strip()

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)

print(LINE)
