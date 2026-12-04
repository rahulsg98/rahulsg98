#!/usr/bin/env python3
"""Generate the animated SVG assets for the GitHub profile README."""
import sys
from pathlib import Path
from xml.sax.saxutils import escape as esc

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', 'Ubuntu Mono', Consolas, monospace"
BG = "#0B0F1A"

C = dict(cyan="#22D3EE", violet="#A78BFA", pink="#F472B6", amber="#FBBF24",
         green="#34D399", blue="#60A5FA")


def write(name, body):
    (OUT / name).write_text(body.strip() + "\n", encoding="utf-8")
    print("wrote", OUT / name)


def fade_style(extra=""):
    return f"""<style>
  .up {{ opacity: 0; animation: up .8s cubic-bezier(.2,.8,.2,1) forwards; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  {extra}
</style>"""


# ───────────────────────── HERO ─────────────────────────
def hero():
    W, H = 1000, 340
    write("hero.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Rahul Singh Gurjar, Full Stack Engineer">
  <defs>
    <linearGradient id="name" x1="0" y1="0" x2="700" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">
      <stop offset="0" stop-color="{C['cyan']}"/><stop offset=".5" stop-color="{C['violet']}"/><stop offset="1" stop-color="{C['pink']}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="0 0;700 0;0 0" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{C['cyan']}"/><stop offset="1" stop-color="{C['pink']}"/>
    </linearGradient>
    <filter id="blur" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="55"/></filter>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="#ffffff" stroke-opacity=".05"/></pattern>
    <radialGradient id="vignette" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}" stop-opacity=".9"/></radialGradient>
    <clipPath id="card"><rect width="{W}" height="{H}" rx="24"/></clipPath>
  </defs>
  {fade_style(".pulse { animation: pulse 2s ease-in-out infinite; transform-origin: 78px 68px; } @keyframes pulse { 0%,100% { opacity: 1 } 50% { opacity: .35 } }")}
  <g clip-path="url(#card)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    <g filter="url(#blur)" opacity=".55">
      <circle cx="160" cy="70" r="150" fill="#7C3AED"><animateTransform attributeName="transform" type="translate" values="0 0;70 40;0 0" dur="14s" repeatCount="indefinite"/></circle>
      <circle cx="880" cy="290" r="160" fill="#0891B2"><animateTransform attributeName="transform" type="translate" values="0 0;-80 -30;0 0" dur="16s" repeatCount="indefinite"/></circle>
      <circle cx="600" cy="10" r="110" fill="#DB2777"><animateTransform attributeName="transform" type="translate" values="0 0;-50 50;0 0" dur="12s" repeatCount="indefinite"/></circle>
    </g>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <rect width="{W}" height="{H}" fill="url(#vignette)"/>

    <!-- orbit graphic -->
    <g transform="translate(830 172)">
      <circle r="128" fill="none" stroke="#fff" stroke-opacity=".08" stroke-dasharray="3 7"/>
      <circle r="92" fill="none" stroke="#fff" stroke-opacity=".12"/>
      <circle r="56" fill="none" stroke="url(#ring)" stroke-opacity=".5" stroke-dasharray="2 6"/>
      <g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="18s" repeatCount="indefinite"/>
        <circle cx="128" r="6" fill="{C['cyan']}" filter="url(#glow)"/><circle cx="-128" r="4" fill="{C['amber']}" filter="url(#glow)"/></g>
      <g><animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="11s" repeatCount="indefinite"/>
        <circle cx="92" r="5" fill="{C['pink']}" filter="url(#glow)"/><circle cy="-92" r="4" fill="{C['green']}" filter="url(#glow)"/></g>
      <g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="7s" repeatCount="indefinite"/>
        <circle cx="56" r="4" fill="{C['violet']}" filter="url(#glow)"/></g>
      <rect x="-36" y="-36" width="72" height="72" rx="18" fill="#111827" stroke="url(#ring)" stroke-width="1.5"/>
      <text y="9" text-anchor="middle" font-family="{MONO}" font-size="24" font-weight="700" fill="url(#name)">&lt;/&gt;</text>
    </g>

    <!-- copy -->
    <g class="up" style="animation-delay:.1s">
      <rect x="60" y="52" width="372" height="32" rx="16" fill="{C['cyan']}" fill-opacity=".08" stroke="{C['cyan']}" stroke-opacity=".35"/>
      <circle class="pulse" cx="78" cy="68" r="5" fill="{C['green']}"/>
      <text x="92" y="73" font-family="{SANS}" font-size="13.5" fill="#A5F3FC">Open to backend · frontend · full-stack roles</text>
    </g>
    <text class="up" style="animation-delay:.25s" x="60" y="136" font-family="{SANS}" font-size="22" fill="#CBD5E1">Hi there, I'm</text>
    <text class="up" style="animation-delay:.4s" x="56" y="196" font-family="{SANS}" font-size="58" font-weight="800" letter-spacing="-1" fill="url(#name)">Rahul Singh Gurjar</text>
    <text class="up" style="animation-delay:.55s" x="60" y="240" font-family="{SANS}" font-size="20" fill="#E2E8F0">Full Stack Engineer <tspan fill="#64748B">@</tspan> Accenture <tspan fill="#64748B">·</tspan> building for Varo Bank</text>
    <text class="up" style="animation-delay:.7s" x="60" y="276" font-family="{MONO}" font-size="14" fill="#94A3B8">React Native · TypeScript · Java · Spring Boot · GraphQL · Kafka</text>
    <text class="up" style="animation-delay:.85s" x="60" y="304" font-family="{SANS}" font-size="13" fill="#64748B">Bengaluru, India</text>
  </g>
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="#fff" stroke-opacity=".08"/>
</svg>""")


# ───────────────────────── TERMINAL ─────────────────────────
def terminal():
    W = 1000
    lines = [
        ("cmd", "whoami"),
        ("out", [("Rahul Singh Gurjar", "#F8FAFC"), (" — Software Engineer @ Accenture (client: Varo Bank)", "#94A3B8")]),
        ("cmd", "cat stack.txt"),
        ("out", [("React Native · TypeScript · Java · Spring Boot · GraphQL · Kafka · AWS SNS", C["cyan"])]),
        ("cmd", "cat impact.log"),
        ("out", [("50,000+ customers", C["green"]), ("  ·  ", "#475569"), ("1M+ notifications/mo", C["amber"]),
                 ("  ·  ", "#475569"), ("150+ MRs", C["violet"]), ("  ·  ", "#475569"), ("-30% over-fetching", C["pink"])]),
        ("cmd", "ls ~/side-quests"),
        ("out", [("interview-gym/", C["blue"]), ("   local-first AI interviewer    ", "#64748B"),
                 ("study-gate/", C["blue"]), ("   on the Chrome Web Store", "#64748B")]),
    ]
    y0, step = 82, 30
    H = y0 + step * (len(lines) + 1) + 6
    parts, clips, t = [], [], 0.4
    for i, (kind, content) in enumerate(lines):
        y = y0 + i * step
        if kind == "cmd":
            dur = 0.05 * len(content) + 0.2
            clips.append(f'<clipPath id="t{i}"><rect x="66" y="{y-18}" height="26" width="0">'
                         f'<animate attributeName="width" from="0" to="{12 + 9.2*len(content):.0f}" begin="{t:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
            parts.append(f'<text x="40" y="{y}" opacity="0" fill="{C["green"]}">❯<animate attributeName="opacity" from="0" to="1" begin="{t-0.2:.2f}s" dur=".01s" fill="freeze"/></text>'
                         f'<text x="66" y="{y}" fill="#F8FAFC" clip-path="url(#t{i})">{esc(content)}</text>')
            t += dur + 0.25
        else:
            spans = "".join(f'<tspan fill="{c}">{esc(s)}</tspan>' for s, c in content)
            parts.append(f'<text x="40" y="{y}" opacity="0" xml:space="preserve">{spans}'
                         f'<animate attributeName="opacity" from="0" to="1" begin="{t:.2f}s" dur=".35s" fill="freeze"/></text>')
            t += 0.45
    yl = y0 + len(lines) * step
    parts.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{t:.2f}s" dur=".01s" fill="freeze"/>'
                 f'<text x="40" y="{yl}" fill="{C["green"]}">❯</text>'
                 f'<rect x="66" y="{yl-15}" width="10" height="19" fill="#F8FAFC"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite"/></rect></g>')
    write("terminal.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal: whoami, stack, impact and side projects">
  <defs>{''.join(clips)}
    <linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="#111827"/><stop offset="1" stop-color="#1E1B4B"/></linearGradient>
    <linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{C['cyan']}" stop-opacity=".5"/><stop offset=".5" stop-color="{C['violet']}" stop-opacity=".2"/><stop offset="1" stop-color="{C['pink']}" stop-opacity=".5"/></linearGradient>
  </defs>
  <rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="16" fill="#0A0E17" stroke="url(#edge)" stroke-width="1.5"/>
  <path d="M.75 40V16.75a16 16 0 0 1 16-16h{W-33.5}a16 16 0 0 1 16 16V40z" fill="url(#bar)"/>
  <circle cx="26" cy="20" r="6" fill="#FF5F57"/><circle cx="46" cy="20" r="6" fill="#FEBC2E"/><circle cx="66" cy="20" r="6" fill="#28C840"/>
  <text x="{W/2}" y="25" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#94A3B8">rahul@bengaluru: ~</text>
  <g font-family="{MONO}" font-size="15">{''.join(parts)}</g>
</svg>""")


# ───────────────────────── IMPACT ─────────────────────────
def impact():
    W, H = 1000, 170
    tiles = [("50K+", "customers use features", "I shipped", C["cyan"], C["blue"]),
             ("1M+", "push notifications", "delivered every month", C["violet"], C["pink"]),
             ("150+", "merge requests", "through strict review", C["pink"], C["amber"]),
             ("30%", "less GraphQL", "over-fetching", C["amber"], C["green"])]
    defs, body = [], []
    tw, gap = 232, 24
    for i, (num, l1, l2, a, b) in enumerate(tiles):
        x = i * (tw + gap)
        cx = x + tw / 2
        defs.append(f'<linearGradient id="g{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
                    f'<radialGradient id="h{i}" cx=".5" cy="0" r="1"><stop offset="0" stop-color="{a}" stop-opacity=".22"/><stop offset=".7" stop-color="{a}" stop-opacity="0"/></radialGradient>')
        body.append(f'''<g class="up" style="animation-delay:{.15*i:.2f}s">
    <rect x="{x+.75}" y=".75" width="{tw-1.5}" height="{H-1.5}" rx="18" fill="#0B1120"/>
    <rect x="{x+.75}" y=".75" width="{tw-1.5}" height="{H-1.5}" rx="18" fill="url(#h{i})"/>
    <rect x="{x+.75}" y=".75" width="{tw-1.5}" height="{H-1.5}" rx="18" fill="none" stroke="url(#g{i})" stroke-opacity=".55" stroke-width="1.5"/>
    <text x="{cx}" y="82" text-anchor="middle" font-family="{SANS}" font-size="48" font-weight="800" fill="url(#g{i})">{num}</text>
    <text x="{cx}" y="116" text-anchor="middle" font-family="{SANS}" font-size="14" fill="#CBD5E1">{l1}</text>
    <text x="{cx}" y="136" text-anchor="middle" font-family="{SANS}" font-size="14" fill="#64748B">{l2}</text>
  </g>''')
    write("impact.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Impact: 50K+ customers, 1M+ notifications per month, 150+ merge requests, 30% less over-fetching">
  <defs>{''.join(defs)}</defs>
  {fade_style()}
  {''.join(body)}
</svg>""")


# ───────────────────────── PROJECT CARDS ─────────────────────────
def card(fname, mono, title, subtitle, badge, desc, tags, footer, a, b):
    W, H = 480, 280
    per = 2 * (W + H)
    pills, x = [], 28
    for t in tags:
        w = len(t) * 7.1 + 22
        pills.append(f'<rect x="{x}" y="196" width="{w:.0f}" height="26" rx="13" fill="{a}" fill-opacity=".1" stroke="{a}" stroke-opacity=".35"/>'
                     f'<text x="{x + w/2:.1f}" y="213" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{a}">{esc(t)}</text>')
        x += w + 8
    bw = len(badge) * 7.2 + 24
    desc_svg = "".join(f'<text x="28" y="{120 + 22*i}" font-family="{SANS}" font-size="14.5" fill="#CBD5E1">{esc(l)}</text>' for i, l in enumerate(desc))
    write(fname, f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}: {esc(subtitle)}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
    <radialGradient id="h" cx="1" cy="0" r="1"><stop offset="0" stop-color="{b}" stop-opacity=".22"/><stop offset=".6" stop-color="{b}" stop-opacity="0"/></radialGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
  </defs>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="#0B1120"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="url(#h)"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="none" stroke="url(#g)" stroke-opacity=".35" stroke-width="1.5"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="none" stroke="url(#g)" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="140 {per}" filter="url(#glow)">
    <animate attributeName="stroke-dashoffset" from="0" to="-{per + 140}" dur="6s" repeatCount="indefinite"/></rect>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="none" stroke="url(#g)" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="140 {per}">
    <animate attributeName="stroke-dashoffset" from="0" to="-{per + 140}" dur="6s" repeatCount="indefinite"/></rect>

  <rect x="28" y="28" width="50" height="50" rx="14" fill="url(#g)"/>
  <text x="53" y="60" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="800" fill="#0B1120">{esc(mono)}</text>
  <text x="94" y="50" font-family="{SANS}" font-size="22" font-weight="700" fill="#F8FAFC">{esc(title)}</text>
  <text x="94" y="72" font-family="{SANS}" font-size="13" fill="#94A3B8">{esc(subtitle)}</text>
  <rect x="{W-28-bw:.0f}" y="28" width="{bw:.0f}" height="22" rx="11" fill="{b}" fill-opacity=".12" stroke="{b}" stroke-opacity=".45"/>
  <text x="{W-28-bw/2:.1f}" y="43" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing=".6" fill="{b}">{esc(badge)}</text>
  {desc_svg}
  {''.join(pills)}
  <text x="28" y="254" font-family="{MONO}" font-size="12.5" fill="{a}">{esc(footer)}</text>
</svg>""")


def cards():
    card("card-interview-gym.svg", "IG", "Interview Gym", "AI voice mock-interviewer · Ubuntu", "OPEN SOURCE",
         ["Hands-free AI interviewer that plans a timed round:",
          "DSA, system design, machine coding and behavioral.",
          "Local speech + eye-contact analysis; data stays local."],
         ["Python", "PySide6", "ONNX", "OpenCV", "Claude"], "→ github.com/rahulsg98/Interview-Gym", C["cyan"], C["violet"])
    card("card-studygate.svg", "SG", "StudyGate", "Study Mode for YouTube · Chrome", "LIVE ON CWS",
         ["Pauses every YouTube video, classifies it on-device",
          "with Gemini Nano and lets only lectures play.",
          "Manifest V3 · 32 Vitest test files · CI releases."],
         ["TypeScript", "MV3", "Gemini Nano", "Vitest"], "→ Install from the Chrome Web Store", C["violet"], C["pink"])
    card("card-tourpulse.svg", "TP", "TourPulse", "Accommodation booking platform", "LIVE DEMO",
         ["Location-based stays with a dynamic property",
          "showcase and an end-to-end booking flow.",
          "Sign in with Google, GitHub or email."],
         ["Next.js", "TypeScript", "Prisma", "Tailwind"], "→ tour-pulse.vercel.app", C["amber"], C["pink"])
    card("card-trendfeed.svg", "TF", "TrendFeed", "News-feed mobile app", "FULL STACK",
         ["React Native news-feed app with its own backend.",
          "Mobile client and REST API, both written in",
          "TypeScript; the API is deployed on Render."],
         ["React Native", "TypeScript", "Node.js"], "→ github.com/rahulsg98/TrendFeed", C["green"], C["cyan"])


# ───────────────────────── TIMELINE ─────────────────────────
def timeline():
    W, H = 1000, 300
    stops = [("MAY–JUL 2023", "SDE Intern", "NextSolutions", ["Property24*7 on the MERN stack", "REST APIs + React front end"], C["blue"]),
             ("JAN–JUL 2024", "SWE Trainee", "Newgen Software", ["Scheduler for Bank of The Bahamas", "+20% process efficiency"], C["green"]),
             ("JUL 2024–JUL 2026", "Associate SWE", "Accenture · Varo Bank", ["Plaid & Pinwheel integrations", "Background account funding"], C["violet"]),
             ("AUG 2026–NOW", "Software Engineer", "Accenture · Varo Bank", ["GraphQL API layer, Kafka + SNS", "1M+ push notifications / month"], C["pink"])]
    xs = [125, 375, 625, 875]
    body = []
    for i, ((date, role, co, det, col), x) in enumerate(zip(stops, xs)):
        last = i == len(stops) - 1
        ring = (f'<circle cx="{x}" cy="110" r="10" fill="none" stroke="{col}" stroke-width="2">'
                f'<animate attributeName="r" values="10;24" dur="1.8s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values=".9;0" dur="1.8s" repeatCount="indefinite"/></circle>') if last else ""
        body.append(f'''<g class="up" style="animation-delay:{.2*i+.2:.2f}s">
    <text x="{x}" y="72" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing=".5" fill="{col}">{date}</text>
    {ring}<circle cx="{x}" cy="110" r="11" fill="#0B0F1A" stroke="{col}" stroke-width="2.5"/><circle cx="{x}" cy="110" r="5" fill="{col}"/>
    <text x="{x}" y="160" text-anchor="middle" font-family="{SANS}" font-size="18" font-weight="700" fill="#F8FAFC">{role}</text>
    <text x="{x}" y="184" text-anchor="middle" font-family="{SANS}" font-size="14" fill="{col}">{esc(co)}</text>
    <text x="{x}" y="212" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="#94A3B8">{esc(det[0])}</text>
    <text x="{x}" y="231" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="#94A3B8">{esc(det[1])}</text>
  </g>''')
    write("timeline.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Career timeline from SDE intern to Software Engineer at Accenture">
  <defs>
    <linearGradient id="line" x1="60" x2="940" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{C['blue']}"/><stop offset=".33" stop-color="{C['green']}"/><stop offset=".66" stop-color="{C['violet']}"/><stop offset="1" stop-color="{C['pink']}"/></linearGradient>
    <linearGradient id="spark" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <clipPath id="lc"><rect x="60" y="106" width="880" height="8" rx="4"/></clipPath>
  </defs>
  {fade_style()}
  <rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="20" fill="#0B1120" stroke="#fff" stroke-opacity=".07"/>
  <text x="40" y="38" font-family="{MONO}" font-size="12" letter-spacing="2" fill="#475569">CAREER.LOG</text>
  <rect x="60" y="108" width="880" height="4" rx="2" fill="url(#line)" opacity=".85"/>
  <g clip-path="url(#lc)"><rect x="-120" y="106" width="120" height="8" fill="url(#spark)" opacity=".8">
    <animate attributeName="x" from="-60" to="1000" dur="3.5s" repeatCount="indefinite"/></rect></g>
  {''.join(body)}
  <text x="{W/2}" y="274" text-anchor="middle" font-family="{SANS}" font-size="13" fill="#64748B">B.Tech, Information Technology <tspan fill="#334155">·</tspan> MITS Gwalior <tspan fill="#334155">·</tspan> CGPA 8.54 / 10</text>
</svg>""")


# ───────────────────────── ACHIEVEMENTS ─────────────────────────
def achievements():
    W, H = 1000, 150
    items = [("TOP 2%", "CodeChef SnackDown 2021", "out of 75,000 participants", C["amber"], C["pink"]),
             ("1000+", "DSA problems solved", "LeetCode peak rating 1600", C["cyan"], C["violet"]),
             ("2×", "Hacktoberfest contributor", "open source in 2021 and 2022", C["green"], C["cyan"])]
    tw, gap = 312, 32
    defs, body = [], []
    for i, (big, l1, l2, a, b) in enumerate(items):
        x = i * (tw + gap)
        defs.append(f'<linearGradient id="a{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')
        body.append(f'''<g class="up" style="animation-delay:{.15*i:.2f}s">
    <rect x="{x+.75}" y=".75" width="{tw-1.5}" height="{H-1.5}" rx="18" fill="#0B1120" stroke="url(#a{i})" stroke-opacity=".5" stroke-width="1.5"/>
    <rect x="{x+24}" y="30" width="4" height="90" rx="2" fill="url(#a{i})"/>
    <text x="{x+46}" y="72" font-family="{SANS}" font-size="38" font-weight="800" fill="url(#a{i})">{big}</text>
    <text x="{x+46}" y="100" font-family="{SANS}" font-size="15" font-weight="600" fill="#E2E8F0">{l1}</text>
    <text x="{x+46}" y="121" font-family="{SANS}" font-size="13" fill="#64748B">{l2}</text>
  </g>''')
    write("achievements.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Achievements: SnackDown top 2%, 1000+ DSA problems, Hacktoberfest twice">
  <defs>{''.join(defs)}</defs>
  {fade_style()}
  {''.join(body)}
</svg>""")


# ───────────────────────── SECTION TITLES & DIVIDER ─────────────────────────
def section(fname, idx, label):
    W, H = 1000, 64
    write(fname, f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">
  <defs>
    <linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{C['cyan']}"/><stop offset=".5" stop-color="{C['violet']}"/><stop offset="1" stop-color="{C['pink']}"/></linearGradient>
    <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{C['violet']}" stop-opacity=".6"/><stop offset="1" stop-color="{C['violet']}" stop-opacity="0"/></linearGradient>
  </defs>
  <text x="2" y="40" font-family="{MONO}" font-size="15" fill="#64748B">{idx}<tspan fill="#334155"> //</tspan></text>
  <text x="62" y="41" font-family="{SANS}" font-size="26" font-weight="800" fill="url(#t)">{esc(label)}</text>
  <rect x="{62 + len(label)*15 + 24:.0f}" y="31" width="{W - (62 + len(label)*15 + 24):.0f}" height="2" fill="url(#fade)">
    <animate attributeName="opacity" values=".4;1;.4" dur="3s" repeatCount="indefinite"/></rect>
</svg>""")


def sections():
    for f, i, l in [("h-impact.svg", "01", "Impact"),
                    ("h-projects.svg", "02", "Featured builds"), ("h-stack.svg", "03", "Tech stack"),
                    ("h-journey.svg", "04", "Journey"), ("h-wins.svg", "05", "Wins"),
                    ("h-stats.svg", "06", "GitHub pulse")]:
        section(f, i, l)


# ───────────────────────── FOOTER ─────────────────────────
def footer():
    W, H = 1000, 150
    write("footer.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thanks for stopping by">
  <defs>
    <linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="{C['cyan']}"/><stop offset=".5" stop-color="{C['violet']}"/><stop offset="1" stop-color="{C['pink']}"/></linearGradient>
  </defs>
  <path fill="url(#w)" opacity=".18"><animate attributeName="d" dur="9s" repeatCount="indefinite"
    values="M0 90 Q250 50 500 90 T1000 90 V150 H0Z;M0 90 Q250 130 500 90 T1000 90 V150 H0Z;M0 90 Q250 50 500 90 T1000 90 V150 H0Z"/></path>
  <path fill="url(#w)" opacity=".35"><animate attributeName="d" dur="7s" repeatCount="indefinite"
    values="M0 110 Q250 140 500 110 T1000 110 V150 H0Z;M0 110 Q250 80 500 110 T1000 110 V150 H0Z;M0 110 Q250 140 500 110 T1000 110 V150 H0Z"/></path>
  <text x="{W/2}" y="44" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="800" fill="url(#w)">Let's build something great together.</text>
  <text x="{W/2}" y="70" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#64748B">thanks for stopping by ✦</text>
</svg>""")


for fn in (hero, terminal, impact, cards, timeline, achievements, sections, footer):
    fn()
