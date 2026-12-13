import os, re

BRAND_BANG = "—͞ᴛꫝɴᴠɪʀ —͞ʀx  !!"

BLOOD_CSS = """
<style id="tanvir-force-blood">
  body {
    background: radial-gradient(circle at top, #2a070c 0%, #0d090a 65%, #070607 100%) !important;
  }
  .tanvir-blood-text, h1, h2, h3, .brand, .logo, .tb-name, .tb-brand, .lg-title {
    color: #ff2442 !important;
    text-shadow: 0 0 10px rgba(255, 36, 66, 0.8), 0 0 22px rgba(153, 27, 27, 0.65) !important;
  }
  .login-card, .card, .panel, .box {
    border-color: rgba(220, 38, 38, 0.45) !important;
    box-shadow: 0 0 24px rgba(185, 28, 28, 0.25) !important;
  }
  button, .btn, .btn-gold, [type="submit"] {
    background: linear-gradient(135deg, #991b1b, #dc2626) !important;
    color: #ffffff !important;
    border: 1px solid rgba(255, 77, 109, 0.6) !important;
    box-shadow: 0 0 14px rgba(220, 38, 38, 0.45) !important;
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
            s = s.replace("JXE BR RANK GLORY SYSTEM", BRAND_BANG)
            s = s.replace("JXE BR Rank Glory", BRAND_BANG)
            s = s.replace("JXE GLORY", BRAND_BANG)
            s = re.sub(r"\bJXE\b", BRAND_BANG, s)
            s = re.sub(r"<title>.*?</title>", f"<title>{BRAND_BANG}</title>", s, flags=re.S)
            if "tanvir-force-blood" not in s:
                if "</head>" in s:
                    s = s.replace("</head>", BLOOD_CSS + "\n</head>", 1)
                else:
                    s = BLOOD_CSS + "\n" + s
            if s != orig:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(s)
                updated.append(path)

print("Applied:", BRAND_BANG)
print("Updated HTML files:", updated)
