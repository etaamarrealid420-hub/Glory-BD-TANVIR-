import glob, os

pb2_files = [os.path.splitext(os.path.basename(p))[0] for p in glob.glob("*_pb2.py")]
print("Found pb2 modules:", pb2_files)

target_mod = "thunderFF_pb2" if "thunderFF_pb2" in pb2_files else (pb2_files[0] if pb2_files else None)

with open("app.py", "r", encoding="utf-8", errors="ignore") as f:
    src = f.read()

if target_mod:
    src = src.replace("import TANVIRFF_pb2", f"import {target_mod} as TANVIRFF_pb2")
    src = src.replace("from TANVIRFF_pb2", f"from {target_mod}")
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(src)
    print(f"Mapped TANVIRFF_pb2 -> {target_mod}")
else:
    print("No *_pb2.py file found in folder")
