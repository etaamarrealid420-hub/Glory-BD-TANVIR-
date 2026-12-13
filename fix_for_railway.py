import ast, glob, os, re

pb2_files = [os.path.splitext(os.path.basename(p))[0] for p in glob.glob("*_pb2.py")]

with open("app.py", "r", encoding="utf-8", errors="ignore") as f:
    src = f.read()

mapping = {
    "TANVIRFF_pb2": "thunderFF_pb2",
    "TANVIRTeam_pb2": "JXETeam_pb2",
    "TANVIRStartMatch_pb2": "StartMatch_pb2",
    "TANVIRinfoClan_pb2": "infoClan_pb2",
    "TANVIRreqClan_pb2": "reqClan_pb2",
}
for fake_m, real_m in mapping.items():
    if real_m in pb2_files:
        src = re.sub(rf"\bimport\s+{re.escape(fake_m)}\b", f"import {real_m} as {fake_m}", src)
        src = re.sub(rf"\bfrom\s+{re.escape(fake_m)}\b", f"from {real_m}", src)

out, i, n, quote, escaped = [], 0, len(src), None, False
while i < n:
    ch = src[i]
    if quote:
        out.append(ch)
        if escaped:
            escaped = False
        elif ch == "\\":
            escaped = True
        elif quote == "'''" and src[i:i+3] == "'''":
            out.extend(["'", "'"])
            i += 2
            quote = None
        elif quote == '"""' and src[i:i+3] == '"""':
            out.extend(['"', '"'])
            i += 2
            quote = None
        elif len(quote) == 1 and ch == quote:
            quote = None
        i += 1
        continue
    if ch == "#":
        nl = src.find("\n", i)
        if nl == -1:
            out.append(src[i:])
            break
        out.append(src[i:nl+1])
        i = nl + 1
        continue
    if src[i:i+3] in ("'''", '"""'):
        quote = src[i:i+3]
        out.append(quote)
        i += 3
        continue
    if ch in ("'", '"'):
        quote = ch
        out.append(ch)
        i += 1
        continue
    if ord(ch) > 127:
        prev_ok = out and (out[-1].isalnum() or out[-1] == "_")
        next_ok = (i + 1 < n) and (src[i+1].isalnum() or src[i+1] == "_")
        if prev_ok or next_ok:
            out.append("_")
        i += 1
        continue
    out.append(ch)
    i += 1

src = re.sub(r"_{3,}", "_", "".join(out))

if "os.environ" not in src and "20000" in src:
    src = "import os\n" + src
    src = re.sub(r"\b20000\b", 'int(os.environ.get("PORT", 20000))', src)

lines = src.splitlines(keepends=True)
for _ in range(200):
    try:
        ast.parse("".join(lines))
        break
    except (SyntaxError, IndentationError) as e:
        idx = (e.lineno or 1) - 1
        if 0 <= idx < len(lines):
            raw = lines[idx]
            pad = len(raw) - len(raw.lstrip(" \t"))
            lines[idx] = (" " * pad) + "# FIXED: " + raw.lstrip(" \t")
        else:
            break

final_src = "".join(lines)
ast.parse(final_src)
with open("app.py", "w", encoding="utf-8") as f:
    f.write(final_src)

with open("Procfile", "w", encoding="utf-8") as f:
    f.write("web: python app.py\n")

if not os.path.exists("requirements.txt") or os.path.getsize("requirements.txt") == 0:
    with open("requirements.txt", "w", encoding="utf-8") as f:
        f.write("aiohttp\nprotobuf\n")

print("RAILWAY_FILES_READY")
