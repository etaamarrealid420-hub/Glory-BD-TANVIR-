import os, re

BRAND_NAME = "—͞ᴛꫝɴᴠɪʀ —͞ʀx  !!"

CYBER_CSS = """
<style id="tanvir-cyber-theme-2">
  :root {
    --bg-main: #06040b;
    --bg-card: rgba(13, 8, 22, 0.88);
    --bg-elev: rgba(22, 13, 38, 0.95);
    --cyan-glow: #00f0ff;
    --violet-glow: #bd00ff;
    --text-main: #e2d9f3;
    --text-dim: #9b89b8;
    --accent-grad: linear-gradient(135deg, #00f0ff 0%, #7000ff 50%, #bd00ff 100%);
    --card-border: 1px solid rgba(0, 240, 255, 0.25);
    --glow-shadow: 0 0 15px rgba(0, 240, 255, 0.2), 0 0 25px rgba(189, 0, 255, 0.15);
  }

  html, body {
    background: 
      radial-gradient(circle at 5% 5%, rgba(0, 240, 255, 0.15), transparent 35%),
      radial-gradient(circle at 95% 15%, rgba(189, 0, 255, 0.18), transparent 40%),
      linear-gradient(180deg, #07040a 0%, #030206 100%) !important;
    color: var(--text-main) !important;
    font-family: 'Segoe UI', Roboto, -apple-system, sans-serif !important;
  }

  /* Branding & Headings */
  .brand, .logo-text, h1, h2, h3, .tb-name, .tb-brand, .tanvir-brand {
    color: #00f0ff !important;
    font-weight: 900 !important;
    letter-spacing: 0.8px;
    text-shadow: 0 0 10px rgba(0, 240, 255, 0.8), 0 0 20px rgba(189, 0, 255, 0.6) !important;
  }

  /* Cards & Containers */
  div[class*="card"], div[class*="panel"], div[class*="box"], div[class*="stat"],
  section, aside, nav, header, .guild-box, .bot-card {
    background: var(--bg-card) !important;
    border: var(--card-border) !important;
    border-radius: 14px !important;
    backdrop-filter: blur(12px) !important;
    box-shadow: var(--glow-shadow) !important;
    transition: all 0.3s ease;
  }
  
  div[class*="card"]:hover, div[class*="panel"]:hover {
    border-color: rgba(0, 240, 255, 0.45) !important;
    box-shadow: 0 0 20px rgba(0, 240, 255, 0.35), 0 0 30px rgba(189, 0, 255, 0.25) !important;
  }

  /* Inputs */
  input, select, textarea {
    background-color: var(--bg-elev) !important;
    color: #ffffff !important;
    border: 1px solid rgba(0, 240, 255, 0.35) !important;
    border-radius: 8px !important;
    box-shadow: inset 0 0 8px rgba(0, 240, 255, 0.1) !important;
  }
  input:focus, select:focus {
    border-color: #00f0ff !important;
    box-shadow: 0 0 10px rgba(0, 240, 255, 0.4) !important;
  }

  /* Buttons */
  button, .btn, .btn-gold, [role="button"], a[class*="btn"], button[type="submit"] {
    background: var(--accent-grad) !important;
    color: #ffffff !important;
    border: 1px solid rgba(0, 240, 255, 0.5) !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.5px;
    box-shadow: 0 0 14px rgba(0, 240, 255, 0.4) !important;
    transition: all 0.2s ease-in-out;
  }
  button:hover, .btn:hover {
    transform: translateY(-1px);
    box-shadow: 0 0 22px rgba(0, 240, 255, 0.6), 0 0 32px rgba(189, 0, 255, 0.4) !important;
  }

  /* Badge / Credits & Status */
  span[class*="badge"], .credit-count, .bot-count, .status-live {
    background: rgba(0, 240, 255, 0.15) !important;
    color: #00f0ff !important;
    border: 1px solid rgba(0, 240, 255, 0.4) !important;
    text-shadow: 0 0 6px rgba(0, 240, 255, 0.5);
  }
</style>
"""

updated = []
for root, dirs, files in os.walk("templates"):
    for fn in files:
        if fn.endswith(".html"):
            p = os.path.join(root, fn)
            with open(p, "r", encoding="utf-8", errors="ignore") as f:
                s = f.read()
            s = re.sub(r"<style id=\"tanvir-cyber-theme-2\">.*?</style>", "", s, flags=re.S)
            s = re.sub(r"<style id=\"tanvir-full-redesign\">.*?</style>", "", s, flags=re.S)
            s = re.sub(r"<style id=\"tanvir-force-blood\">.*?</style>", "", s, flags=re.S)
            
            s = s.replace("JXE BR RANK GLORY SYSTEM", BRAND_NAME)
            s = s.replace("JXE BR Rank Glory", BRAND_NAME)
            s = s.replace("JXE GLORY", BRAND_NAME)
            s = s.replace("TEAM•SYCLONE", f"TEAM • {BRAND_NAME}")
            s = re.sub(r"<title>.*?</title>", f"<title>{BRAND_NAME}</title>", s, flags=re.S)
            
            if "</head>" in s:
                s = s.replace("</head>", CYBER_CSS + "\n</head>", 1)
            else:
                s = CYBER_CSS + "\n" + s
            with open(p, "w", encoding="utf-8") as f:
                f.write(s)
            updated.append(p)

print("Cyber theme 2 applied successfully to:", updated)
