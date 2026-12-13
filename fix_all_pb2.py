import glob, os, re

pb2_files = [os.path.splitext(os.path.basename(p))[0] for p in glob.glob("*_pb2.py")]
print("Available pb2 files:", pb2_files)

mapping = {
    "TANVIRFF_pb2": "thunderFF_pb2",
    "TANVIRTeam_pb2": "JXETeam_pb2",
    "TANVIRStartMatch_pb2": "StartMatch_pb2",
    "TANVIRinfoClan_pb2": "infoClan_pb2",
    "TANVIRreqClan_pb2": "reqClan_pb2",
}

with open("app.py", "r", encoding="utf-8", errors="ignore") as f:
    src = f.read()

for fake_mod, real_mod in mapping.items():
    if real_mod in pb2_files:
        src = src.replace(f"import {fake_mod}", f"import {real_mod} as {fake_mod}")
        src = src.replace(f"from {fake_mod}", f"from {real_mod}")
        print(f"Mapped {fake_mod} -> {real_mod}")

with open("app.py", "w", encoding="utf-8") as f:
    f.write(src)
