"""Builds the profile banner and project cards as animated SVGs.

Run: python scripts/build_svgs.py
Writes Assets/banner-{dark,light}.svg and Assets/cards/<slug>-{dark,light}.svg.
Edit the TERMINAL, PROJECTS or THEMES data below and rerun.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Assets"

SANS = "'Segoe UI Variable Display','Segoe UI',-apple-system,BlinkMacSystemFont,system-ui,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,'Cascadia Code','SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(
        bg="#0a0d0b", panel="#121713", line="#232b25", ink="#f2f5ee",
        muted="#8d978f", faint="#4b544d", accent="#d4ff3f", accent_ink="#0a0d0b",
        glow_opacity="0.20", dot="#1c231e",
    ),
    "light": dict(
        bg="#f6f7f1", panel="#ffffff", line="#dfe3d6", ink="#101410",
        muted="#5d665e", faint="#aab2a6", accent="#4d7a00", accent_ink="#ffffff",
        glow_opacity="0.16", dot="#e3e7da",
    ),
}
# In light mode the lime itself is too pale for text, so it's only used for glows/highlights.
LIME = "#d4ff3f"

# (command, output) pairs typed in the banner terminal.
TERMINAL = [
    ("whoami", "shamit · software & web developer"),
    ("ls projects/", "fmhy-search\u00a0\u00a0spendwise\u00a0\u00a0gig-platform"),
    ("echo $STATUS", "open to full-time roles"),
]

# wide=True makes a full-width featured card; "stat" is the big number on its right.
PROJECTS = [
    dict(slug="fmhy-search", num="01", kind="FLOW LAUNCHER PLUGIN", title="FMHY Search", wide=True,
         desc=["Search the whole FMHY database straight from your launcher,",
               "fully offline. One command installs it from the plugin manager."],
         badge="★ 18 stars", tags=["Python", "Flow Launcher"],
         stat=("15,000+", "entries, searchable offline")),
    dict(slug="spendwise", num="02", kind="FINANCE TRACKER", title="SpendWise",
         desc=["Track income and spending, set budget goals", "and see where your money goes in charts."],
         badge="● live", tags=["React", "Express", "MongoDB"]),
    dict(slug="gig-platform", num="03", kind="FREELANCE MARKETPLACE", title="Gig Platform",
         desc=["Employers post jobs, freelancers apply, and", "both sides chat in real time."],
         badge="● live", tags=["React", "Socket.IO", "MongoDB"]),
]


def dot_grid(t, w, h):
    return f'''<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.5" fill="{t['dot']}"/></pattern>'''


def banner(theme):
    t = THEMES[theme]
    W, H = 1200, 420
    tx, ty, tw, th = 650, 56, 500, 308  # terminal window
    css_lines, body = [], []

    # Terminal text: commands typed one char at a time, outputs appear whole.
    clock = 1.3
    y = ty + 86
    for cmd, out in TERMINAL:
        chars = []
        for ch in cmd:
            clock += 0.075
            chars.append(f'<tspan class="k" style="animation-delay:{clock:.2f}s">{escape(ch)}</tspan>')
        clock += 0.35
        body.append(f'<text x="{tx + 26}" y="{y}" class="mono" font-size="17">'
                    f'<tspan fill="{t["accent"] if theme == "light" else LIME}">$</tspan>'
                    f'<tspan fill="{t["ink"]}"> {"".join(chars)}</tspan></text>')
        y += 28
        body.append(f'<text x="{tx + 26}" y="{y}" class="mono k" font-size="17" fill="{t["muted"]}" '
                    f'style="animation-delay:{clock:.2f}s">{escape(out)}</text>')
        y += 36
        clock += 0.45
    body.append(f'<text x="{tx + 26}" y="{y}" class="mono k" font-size="17" style="animation-delay:{clock:.2f}s">'
                f'<tspan fill="{t["accent"] if theme == "light" else LIME}">$</tspan>'
                f'<tspan class="cur" fill="{t["ink"]}"> ▋</tspan></text>')

    prompt_col = t["accent"] if theme == "light" else LIME
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Shamit Mishra, software and web developer">
  <title>Shamit Mishra · software &amp; web developer</title>
  <defs>
    {dot_grid(t, W, H)}
    <radialGradient id="glow" cx="0" cy="1" r="1">
      <stop offset="0" stop-color="{LIME}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="0.6" stop-color="{LIME}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['bg']}" stop-opacity="1"/>
      <stop offset="0.45" stop-color="{t['bg']}" stop-opacity="0.85"/>
      <stop offset="1" stop-color="{t['bg']}" stop-opacity="0.2"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  </defs>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .k {{ opacity: 0; animation: on .01s forwards; }}
    @keyframes on {{ to {{ opacity: 1; }} }}
    .rise {{ opacity: 0; animation: rise .9s cubic-bezier(.2,.7,.2,1) forwards; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
    .cur {{ animation: blink 1.05s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .pulse {{ animation: pulse 2.4s ease-out infinite; transform-origin: center; transform-box: fill-box; }}
    @keyframes pulse {{ 0% {{ opacity: .7; transform: scale(1); }} 100% {{ opacity: 0; transform: scale(3.2); }} }}
    .scan {{ animation: scan 6s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateY(-40px); }} to {{ transform: translateY({th + 40}px); }} }}
    .term {{ opacity: 0; animation: rise .8s .5s cubic-bezier(.2,.7,.2,1) forwards; }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{t['bg']}"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect width="{W}" height="{H}" fill="url(#fade)"/>
    <rect width="{W}" height="{H}" fill="url(#glow)"/>

    <g class="rise" style="animation-delay:.1s">
      <circle cx="72" cy="98" r="5" fill="{prompt_col}"/>
      <circle cx="72" cy="98" r="5" fill="{prompt_col}" class="pulse"/>
      <text x="92" y="104" class="mono" font-size="16" letter-spacing="2.5" fill="{t['muted']}">SOFTWARE &amp; WEB DEVELOPER · INDIA</text>
    </g>
    <text x="62" y="196" class="sans rise" style="animation-delay:.25s" font-size="80" font-weight="800" letter-spacing="-3" fill="{t['ink']}">Shamit</text>
    <text x="62" y="276" class="sans rise" style="animation-delay:.4s" font-size="80" font-weight="800" letter-spacing="-3" fill="{t['ink']}">Mishra<tspan fill="{prompt_col}">.</tspan></text>
    <text x="66" y="330" class="sans rise" style="animation-delay:.6s" font-size="21" fill="{t['muted']}">I build full-stack web apps and developer tools.</text>
    <text x="66" y="366" class="mono rise" style="animation-delay:.75s" font-size="14" letter-spacing="1" fill="{t['muted']}" opacity=".75">JavaScript · React · Node.js · MongoDB · Python</text>

    <g class="term">
      <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="{t['panel']}" stroke="{t['line']}"/>
      <path d="M{tx} {ty + 44} H{tx + tw}" stroke="{t['line']}"/>
      <circle cx="{tx + 24}" cy="{ty + 22}" r="6" fill="#ff5f57"/>
      <circle cx="{tx + 44}" cy="{ty + 22}" r="6" fill="#febc2e"/>
      <circle cx="{tx + 64}" cy="{ty + 22}" r="6" fill="#28c840"/>
      <text x="{tx + tw / 2}" y="{ty + 27}" text-anchor="middle" class="mono" font-size="13" fill="{t['faint']}">shamit@github: ~</text>
      <clipPath id="tclip"><rect x="{tx}" y="{ty + 45}" width="{tw}" height="{th - 45}" rx="14"/></clipPath>
      <g clip-path="url(#tclip)">
        <rect class="scan" x="{tx}" y="{ty}" width="{tw}" height="40" fill="{LIME}" opacity="{0.035 if theme == 'dark' else 0.08}"/>
      </g>
      {chr(10).join('      ' + b for b in body).strip()}
    </g>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['line']}"/>
</svg>
'''
    return svg


def stat_block(p, t, hl, W):
    if "stat" not in p:
        return ""
    big, caption = p["stat"]
    return (f'<text x="{W - 40}" y="168" text-anchor="end" class="sans" font-size="78" font-weight="800" '
            f'letter-spacing="-3" fill="{hl}">{escape(big)}</text>'
            f'<text x="{W - 42}" y="200" text-anchor="end" class="mono" font-size="14" letter-spacing="1" '
            f'fill="{t["muted"]}">{escape(caption)}</text>')


def card(p, theme):
    t = THEMES[theme]
    W, H = (1200 if p.get("wide") else 600), 300
    hl = t["accent"] if theme == "light" else LIME
    # Tag chips, laid out left to right with a width estimate per character.
    chips, x = [], 40
    for tag in p["tags"]:
        w = 22 + len(tag) * 8.4
        chips.append(f'<rect x="{x}" y="228" width="{w:.0f}" height="32" rx="16" fill="none" stroke="{t["line"]}"/>'
                     f'<text x="{x + w / 2:.0f}" y="249" text-anchor="middle" class="mono" font-size="13.5" fill="{t["muted"]}">{escape(tag)}</text>')
        x += w + 8
    badge_w = 26 + len(p["badge"]) * 8.6
    desc = "".join(f'<tspan x="40" dy="{0 if i == 0 else 27}">{escape(line)}</tspan>' for i, line in enumerate(p["desc"]))
    title_size = 34 if len(p["title"]) < 18 else 30
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(p['title'])}">
  <title>{escape(p['title'])}</title>
  <defs>
    <radialGradient id="g" cx="1" cy="0" r="0.9">
      <stop offset="0" stop-color="{LIME}" stop-opacity="{0.16 if theme == 'dark' else 0.22}"/>
      <stop offset="1" stop-color="{LIME}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  </defs>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .bar {{ transform-box: fill-box; transform-origin: left; animation: grow 1.2s .2s cubic-bezier(.2,.7,.2,1) both; }}
    @keyframes grow {{ from {{ transform: scaleX(0); }} }}
    .breathe {{ animation: breathe 5s ease-in-out infinite; }}
    @keyframes breathe {{ 50% {{ opacity: .45; }} }}
  </style>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="{t['panel']}"/>
    <rect width="{W}" height="{H}" fill="url(#g)" class="breathe"/>
    <rect class="bar" x="0" y="0" width="{W}" height="4" fill="{hl}"/>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{t['line']}"/>
  <text x="40" y="58" class="mono" font-size="14" letter-spacing="2"><tspan fill="{hl}" font-weight="700">{p['num']}</tspan><tspan fill="{t['faint']}">  /  </tspan><tspan fill="{t['muted']}">{escape(p['kind'])}</tspan></text>
  <rect x="{W - 40 - badge_w:.0f}" y="36" width="{badge_w:.0f}" height="30" rx="15" fill="{hl}"/>
  <text x="{W - 40 - badge_w / 2:.0f}" y="56" text-anchor="middle" class="mono" font-size="13.5" font-weight="700" fill="{t['accent_ink'] if theme == 'light' else '#0a0d0b'}">{escape(p['badge'])}</text>
  <text x="38" y="116" class="sans" font-size="{title_size}" font-weight="800" letter-spacing="-1" fill="{t['ink']}">{escape(p['title'])}</text>
  <text x="40" y="158" class="sans" font-size="18.5" fill="{t['muted']}">{desc}</text>
  {''.join(chips)}
  <text x="{W - 40}" y="252" text-anchor="end" class="sans" font-size="24" fill="{t['faint']}">→</text>
  {stat_block(p, t, hl, W)}
</svg>
'''


def main():
    (OUT / "cards").mkdir(parents=True, exist_ok=True)
    for old in (OUT / "cards").glob("*.svg"):
        old.unlink()
    for theme in THEMES:
        (OUT / f"banner-{theme}.svg").write_text(banner(theme), encoding="utf-8", newline="\n")
        for p in PROJECTS:
            (OUT / "cards" / f"{p['slug']}-{theme}.svg").write_text(card(p, theme), encoding="utf-8", newline="\n")
    print("wrote banner + cards to", OUT)


if __name__ == "__main__":
    main()
