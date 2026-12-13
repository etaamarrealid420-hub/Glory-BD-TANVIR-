import os, re

FULL_NAME = "—͞ᴛꫝɴᴠɪʀ —͞ʀx  !!"

BLOOD_STYLE = """
<style id="tanvir-blood-bang-style">
  .tanvir-blood-tag {
    display: inline-block;
    color: #ff1e42 !important;
    text-shadow: 0 0 8px rgba(255, 30, 66, 0.85), 0 0 18px rgba(153, 27, 27, 0.7) !important;
    font-weight: 900 !important;
    letter-spacing: 0.6px;
  }
  .tanvir-top-blood-bar {
    width: 100%;
    text-align: center;
    padding: 6px 10px;
    background: linear-gradient(90deg, rgba(60,5,12,0.92), rgba(127,12,24,0.92), rgba(60,5,12,0.92));
    border-bottom: 1px solid rgba(255, 30, 66, 0.45);
    box-shadow: 0 2px 14px rgba(185, 28, 28, 0.35);
    font-size: 13px;
    font-weight: 800;
    color: #ff4d6d;
    text-shadow: 0 0 8px rgba(255, 30, 66, 0.75);
    box-sizing: border-box;
  }
</style>
"""

TOP_BANNER = f'<div class="tanvir-top-blood-bar"><span class="tanvir-blood-tag">{FULL_NAME}</span></div>\n'

updated = []
for root, dirs, files in os.walk("templates"):
    for fn in files:
        if fn.endswith(".html"):
            p = os.path.join(root, fn)
            with open(p, "r", encoding="utf-8", errors="ignore") as f:
                s = f.read()
            orig = s
            s = re.sub(r"<title>.*?</title>", f"<title>{FULL_NAME}</title>", s, flags=re.S)
            if "tanvir-blood-bang-style" not in s:
                if "</head>" in s:
                    s = s.replace("</head>", BLOOD_STYLE + "\n</head>", 1)
                else:
                    s = BLOOD_STYLE + "\n" + s
            if "tanvir-top-blood-bar" not in s:
                if "<body" in s:
                    s = re.sub(r"(<body[^>]*>)", r"\1\n" + TOP_BANNER, s, count=1)
                else:
                    s = TOP_BANNER + s
            if s != orig:
                with open(p, "w", encoding="utf-8") as f:
                    f.write(s)
                updated.append(p)

print("Applied:", FULL_NAME)
print("Updated templates:", updated)
