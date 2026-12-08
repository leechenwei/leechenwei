"""Build the README art: an animated KL skyline header and project cards, in dark and light.

Run: python3 assets/build.py   (no dependencies). Edit CARDS below to change a card.
Everything is plain SVG + CSS animation, so GitHub renders it with no outside service.
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": dict(sky1="#070b18", sky2="#1a2142", build="#141b36", build2="#1b2449", win="#ffd28a", win2="#9fb4ff",
                 text="#f3f4f8", sub="#9aa3bd", accent="#7c97ff", road="#0a0e1c", trail="#ff5a5a", head="#fff3d0",
                 star="#ffffff", card="#0f1424", line="#232a40"),
    "light": dict(sky1="#f6d9b8", sky2="#e9eefc", build="#c9cfdf", build2="#b7bfd4", win="#fff6e0", win2="#e6ecff",
                  text="#141821", sub="#4b5468", accent="#2456f0", road="#d6dbe8", trail="#d43c3c", head="#fffaf0",
                  star="#ffffff", card="#ffffff", line="#e2e4ea"),
}


def header(t, theme):
    rnd = random.Random(7)  # same skyline every build, so git diffs stay quiet
    W, H, ground = 1200, 300, 252
    parts = []
    # skyline: mid-rise blocks with windows that switch on in a slow wave
    x, wins = 470, []
    while x < W:
        w, h = rnd.randint(34, 70), rnd.randint(60, 170)
        if 760 < x < 850:  # leave room for the twin towers
            x = 850
            continue
        col = t["build"] if rnd.random() < 0.5 else t["build2"]
        parts.append(f'<rect x="{x}" y="{ground - h}" width="{w}" height="{h}" fill="{col}"/>')
        for wy in range(ground - h + 10, ground - 8, 14):
            for wx in range(x + 6, x + w - 8, 11):
                if rnd.random() < 0.42:
                    wins.append((wx, wy, rnd.random()))
        x += w + rnd.randint(2, 8)
    # twin towers silhouette: tiered shafts, skybridge, spires
    for cx in (782, 832):
        tiers = [(30, 120), (24, 150), (18, 172), (12, 188)]
        for tw, th in tiers:
            parts.append(f'<rect x="{cx - tw / 2}" y="{ground - th}" width="{tw}" height="{th}" fill="{t["build2"]}"/>')
        parts.append(f'<rect x="{cx - 1.2}" y="{ground - 222}" width="2.4" height="36" fill="{t["build2"]}"/>')
        for wy in range(ground - 165, ground - 10, 9):
            wins.append((cx - 4, wy, rnd.random()))
    parts.append(f'<rect x="797" y="{ground - 108}" width="20" height="4" fill="{t["build2"]}"/>')
    win_svg = "".join(
        f'<rect class="w" x="{wx}" y="{wy}" width="5" height="7" fill="{t["win"] if d > 0.25 else t["win2"]}" style="animation-delay:{d * 3 - 3:.2f}s"/>'
        for wx, wy, d in wins)
    stars = "".join(
        f'<circle class="s" cx="{rnd.randint(440, W)}" cy="{rnd.randint(8, 110)}" r="{rnd.choice([0.7, 1, 1.3])}" fill="{t["star"]}" style="animation-delay:{rnd.random() * 3:.2f}s"/>'
        for _ in range(38)) if theme == "dark" else ""
    trails = "".join(
        f'<rect class="c" x="-120" y="{ground + 9 + lane * 9}" width="90" height="2.2" rx="1" fill="url(#{"tr" if lane else "hd"})" style="animation-duration:{dur}s;animation-delay:{dl}s"/>'
        for lane, dur, dl in [(0, 5.5, 0), (1, 7, 1.8), (0, 6.2, 3.1), (1, 4.8, 4.2)])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Luis (Lee Chen Wei), Applied AI Engineer, Kuala Lumpur">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["sky1"]}"/><stop offset="1" stop-color="{t["sky2"]}"/></linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0.3" stop-color="{t["sky1"]}"/><stop offset="0.48" stop-color="{t["sky1"]}" stop-opacity="0"/></linearGradient>
  <linearGradient id="tr" x1="0" x2="1"><stop offset="0" stop-color="{t["trail"]}" stop-opacity="0"/><stop offset="1" stop-color="{t["trail"]}"/></linearGradient>
  <linearGradient id="hd" x1="0" x2="1"><stop offset="0" stop-color="{t["head"]}" stop-opacity="0"/><stop offset="1" stop-color="{t["head"]}"/></linearGradient>
  <clipPath id="r"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<style>
  .w {{ opacity: .25; animation: on 5s ease-in-out infinite alternate; }}
  .s {{ animation: tw 3s ease-in-out infinite alternate; }}
  .c {{ animation: drive linear infinite; }}
  .t1 {{ animation: up .9s ease-out both; }}
  .t2 {{ animation: up .9s .35s ease-out both; }}
  .t3 {{ animation: up .9s .7s ease-out both; }}
  @keyframes on {{ 0%, 25% {{ opacity: .25; }} 45%, 100% {{ opacity: .95; }} }}
  @keyframes tw {{ from {{ opacity: .2; }} to {{ opacity: 1; }} }}
  @keyframes drive {{ from {{ transform: translateX(0); }} to {{ transform: translateX({W + 240}px); }} }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
  @media (prefers-reduced-motion: reduce) {{ .w, .s, .c, .t1, .t2, .t3 {{ animation: none; opacity: 1; }} .c {{ display: none; }} }}
</style>
<g clip-path="url(#r)">
  <rect width="{W}" height="{H}" fill="url(#sky)"/>
  {stars}
  {"".join(parts)}
  {win_svg}
  <rect y="{ground}" width="{W}" height="{H - ground}" fill="{t["road"]}"/>
  {trails}
  <rect y="{ground}" width="{W}" height="1" fill="{t["accent"]}" opacity=".35"/>
  <rect width="{W}" height="{ground}" fill="url(#fade)"/>
  <text class="t1" x="56" y="112" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{t["sub"]}">KUALA LUMPUR · MALAYSIA</text>
  <text class="t2" x="54" y="164" font-family="{SANS}" font-size="46" font-weight="700" fill="{t["text"]}">Lee Chen Wei <tspan fill="{t["accent"]}">(Luis)</tspan></text>
  <text class="t3" x="56" y="202" font-family="{SANS}" font-size="20" fill="{t["sub"]}">Applied AI Engineer. LLM systems and the apps around them.</text>
</g>
</svg>'''


CARDS = [
    dict(slug="rag", title="Self-Evaluating Agentic RAG", kind="open source · live demo",
         line="A RAG chatbot that tests itself against an answer key.",
         stats=[("0.94", "MRR, hybrid"), ("0.89", "MRR, + reranker"), ("12/12", "judge agreement")],
         tech="Python · LangGraph · ChromaDB · Gemini"),
    dict(slug="assistant", title="Inside Assistant", kind="internal · retired",
         line="Company assistant on WhatsApp, web and Lark.",
         stats=[("8-10", "daily users"), ("3", "channels"), ("pgvector", "memory per person")],
         tech="Next.js · Supabase pgvector · Lark SDK"),
    dict(slug="saas", title="Client SaaS apps", kind="Inside Advisory",
         line="Built 3 apps end to end, and maintain 3 more.",
         stats=[("RM5k", "a month"), ("20", "daily ERP users"), ("10+", "ERP modules")],
         tech="Next.js · Supabase · TypeScript"),
    dict(slug="tod", title="Task-oriented Dialogue System", kind="final year project",
         line="Rasa for common requests, an LLM for the messy ones.",
         stats=[("86.8%", "intent F1"), ("94.3%", "slot filling"), ("86.7%", "task completion")],
         tech="Python · Flask · Rasa"),
]


def card(c, t):
    W, H = 580, 200
    stats = "".join(
        f'<text x="{28 + i * 180}" y="128" font-family="{SANS}" font-size="28" font-weight="700" fill="{t["accent"]}">{escape(v)}</text>'
        f'<text x="{28 + i * 180}" y="150" font-family="{SANS}" font-size="13" fill="{t["sub"]}">{escape(k)}</text>'
        for i, (v, k) in enumerate(c["stats"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(c["title"])}">
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>
<text x="28" y="42" font-family="{SANS}" font-size="20" font-weight="700" fill="{t["text"]}">{escape(c["title"])}</text>
<text x="{W - 28}" y="42" text-anchor="end" font-family="{MONO}" font-size="11" fill="{t["sub"]}">{escape(c["kind"])}</text>
<text x="28" y="72" font-family="{SANS}" font-size="15" fill="{t["sub"]}">{escape(c["line"])}</text>
{stats}
<line x1="28" y1="168" x2="{W - 28}" y2="168" stroke="{t["line"]}"/>
<text x="28" y="188" font-family="{MONO}" font-size="12" fill="{t["sub"]}">{escape(c["tech"])}</text>
</svg>'''


if __name__ == "__main__":
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(header(t, name))
        for c in CARDS:
            (OUT / f"card-{c['slug']}-{name}.svg").write_text(card(c, t))
    print("built", len(list(OUT.glob("*.svg"))), "files")
