import os, re, json, hashlib

NAME = "—͞ᴛꫝɴᴠɪʀ —͞ʀx"
ADMIN_PW = "tanvir rx"
PW_HASH = hashlib.sha256(ADMIN_PW.encode("utf-8")).hexdigest()

BLOOD_CSS = """
<style id="tanvir-blood-style">
  .tanvir-blood-brand {
    color: #ff2e4c !important;
    text-shadow: 0 0 10px rgba(220, 38, 38, 0.75), 0 0 22px rgba(153, 27, 27, 0.55) !important;
    font-weight: 800 !important;
    letter-spacing: 0.5px;
  }
  .btn, button[type="submit"], .btn-gold {
    border-color: rgba(220, 38, 38, 0.55) !important;
    box-shadow: 0 0 14px rgba(185, 28, 28, 0.25) !important;
  }
</style>
"""

updated = []

for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git")]
    for fn in files:
        path = os.path.join(root, fn)
        if fn.endswith(".html"):
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                s = f.read()
            orig = s
            s = re.sub(r"<title>.*?</title>", f"<title>{NAME}</title>", s, flags=re.S)
            if "tanvir-blood-style" not in s:
                if "</head>" in s:
                    s = s.replace("</head>", BLOOD_CSS + "\n</head>", 1)
                else:
                    s = BLOOD_CSS + "\n" + s
            if s != orig:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(s)
                updated.append(path)

        elif fn.endswith(".py") and fn != "setup_fresh_tanvir.py":
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                s = f.read()
            orig = s
            s = re.sub(
                r'(ADMIN_PASSWORD\s*=\s*os\.environ\.get\(["\']ADMIN_PASSWORD["\']\s*,\s*)["\'][^"\']*["\'](\s*\))',
                rf'\1"{ADMIN_PW}"\2',
                s
            )
            s = re.sub(
                r'(ADMIN_PASSWORD\s*=\s*)["\'][^"\']*["\']',
                rf'\1"{ADMIN_PW}"',
                s
            )
            if fn == "app.py" and ADMIN_PW not in s:
                s = f'ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "{ADMIN_PW}")\n' + s
            if s != orig:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(s)
                updated.append(path)

if os.path.exists("users.json"):
    try:
        u = json.load(open("users.json", "r", encoding="utf-8"))
        if not isinstance(u, dict):
            u = {}
        u["admin_password_plain"] = ADMIN_PW
        u["admin_password_sha256"] = PW_HASH
        if isinstance(u.get("admin"), dict):
            u["admin"]["password"] = PW_HASH
        with open("users.json", "w", encoding="utf-8") as f:
            json.dump(u, f, indent=2, ensure_ascii=False)
        updated.append("users.json")
    except Exception:
        pass

print("Name:", NAME)
print("Admin Password:", ADMIN_PW)
print("Updated files:", updated)
