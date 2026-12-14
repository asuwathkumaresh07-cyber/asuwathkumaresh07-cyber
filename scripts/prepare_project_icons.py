"""Build self-contained live project icons and reduced-motion stills."""
from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/naruto/icons"
INK, PAPER, ORANGE = "#14151a", "#f4e2b4", "#ff8a1f"


def animate(enabled, markup):
    return markup if enabled else ""


def frame(name, title, description, accent, artwork):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>
<defs><radialGradient id="colour" cx=".85" cy=".12" r="1"><stop stop-color="{accent}" stop-opacity=".22"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient><linearGradient id="rim" x2="1" y2="1"><stop stop-color="{ORANGE}" stop-opacity=".8"/><stop offset=".48" stop-color="{PAPER}" stop-opacity=".17"/><stop offset="1" stop-color="{accent}" stop-opacity=".65"/></linearGradient></defs>
<rect x="1" y="1" width="94" height="94" rx="22" fill="{INK}" stroke="url(#rim)" stroke-width="2"/>
<rect x="2" y="2" width="92" height="92" rx="21" fill="url(#colour)"/>
<path d="M21 8h18M8 22v11M75 88H59M88 74v-9" fill="none" stroke="{PAPER}" stroke-opacity=".17" stroke-width="1.5" stroke-linecap="round"/>
{artwork}
</svg>'''


def family_guard(live):
    orbit = animate(live, '<animateTransform attributeName="transform" type="rotate" from="0 48 48" to="360 48 48" dur="10s" repeatCount="indefinite"/>')
    pulse = animate(live, '<animate attributeName="stroke-opacity" values=".26;.6;.26" dur="4s" repeatCount="indefinite"/>')
    return f'''<circle cx="48" cy="48" r="34" fill="none" stroke="{ORANGE}" stroke-opacity=".26" stroke-width="1.4" stroke-dasharray="3 7">{pulse}</circle>
<g>{orbit}<circle cx="48" cy="14" r="3.3" fill="#67d8bf"/></g>
<path d="M48 21 68 29v17c0 13-8 23-20 29-12-6-20-16-20-29V29Z" fill="{ORANGE}" fill-opacity=".09" stroke="{ORANGE}" stroke-width="3.2" stroke-linejoin="round"/>
<path d="M36 50c-6-9 2-20 12-17 13 4 10 20-1 18-7-1-7-9-2-11 7-2 11 6 7 12l-10 9h-9l5-9m14-18 8-5" fill="none" stroke="{PAPER}" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round"/>
<path d="m42 65 6 4 7-5" fill="none" stroke="#67d8bf" stroke-width="2.8" stroke-linecap="round"/>'''


def easata(live):
    sweep = animate(live, '<animateTransform attributeName="transform" type="rotate" from="-28 48 48" to="332 48 48" dur="8s" repeatCount="indefinite"/>')
    return f'''<circle cx="48" cy="48" r="29" fill="none" stroke="{PAPER}" stroke-opacity=".72" stroke-width="2.6"/>
<circle cx="48" cy="48" r="19" fill="none" stroke="{PAPER}" stroke-opacity=".2" stroke-width="1.6"/>
<path d="M19 48h58M48 19v58" stroke="{PAPER}" stroke-opacity=".19" stroke-width="1.6"/>
<g transform="rotate(-28 48 48)">{sweep}<path d="M48 48 48 19a29 29 0 0 1 22 10Z" fill="#68baff" fill-opacity=".23"/><path d="M48 48V20" stroke="#68baff" stroke-width="2.2" stroke-linecap="round"/></g>
<path d="m29 59 13-15 12 8 14-18" fill="none" stroke="{ORANGE}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="42" cy="44" r="3.6" fill="{PAPER}"/><circle cx="54" cy="52" r="3.6" fill="{PAPER}"/><circle cx="68" cy="34" r="4" fill="#68baff" stroke="{INK}" stroke-width="1.5"/>
<path d="M28 79h40" stroke="{ORANGE}" stroke-opacity=".6" stroke-width="2" stroke-linecap="round"/>'''


def recallmind(live):
    page = animate(live, '<animate attributeName="stroke-dashoffset" values="27;0" dur="4s" repeatCount="indefinite"/>')
    star = animate(live, '<animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="3.6s" repeatCount="indefinite"/>')
    return f'''<path d="M24 35c9-5 17-5 24 1 7-6 15-6 24-1v32c-9-4-17-4-24 2-7-6-15-6-24-2Z" fill="{ORANGE}" fill-opacity=".06" stroke="{PAPER}" stroke-width="3" stroke-linejoin="round"/>
<path d="M48 36v33" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/>
<path d="m30 43 11 2m-11 6 11 2m-11 6 11 2m14-16 11-2m-11 10 11-2m-11 10 11-2" stroke="{PAPER}" stroke-opacity=".55" stroke-width="2" stroke-linecap="round"/>
<path d="M54 38q8-5 15-2v29" fill="none" stroke="#bd9eff" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="12 15">{page}</path>
<g>{star}<path d="m67 16 2.7 5.5L76 24l-6.3 2.5L67 32l-2.7-5.5L58 24l6.3-2.5Z" fill="#bd9eff"/></g>
<path d="M29 76h38" stroke="{ORANGE}" stroke-width="2" stroke-linecap="round"/>'''


def cybersentinel(live):
    scan = animate(live, '<animate attributeName="x1" values="26;70;26" dur="5s" repeatCount="indefinite"/><animate attributeName="x2" values="26;70;26" dur="5s" repeatCount="indefinite"/>')
    pupil = animate(live, '<animateTransform attributeName="transform" type="translate" values="-2 0;2 0;-2 0" dur="5s" repeatCount="indefinite"/>')
    return f'''<defs><clipPath id="eye-clip"><path d="M18 48q30-35 60 0-30 35-60 0Z"/></clipPath></defs>
<path d="M18 48q30-35 60 0-30 35-60 0Z" fill="{ORANGE}" fill-opacity=".07" stroke="{PAPER}" stroke-width="3" stroke-linejoin="round"/>
<g clip-path="url(#eye-clip)"><path d="M22 55h52" stroke="#ff796f" stroke-opacity=".15" stroke-width="12"/><line x1="26" x2="26" y1="25" y2="71" stroke="#ff796f" stroke-width="2.6" stroke-opacity=".7">{scan}</line></g>
<circle cx="48" cy="48" r="13" fill="{INK}" stroke="{ORANGE}" stroke-width="3"/>
<g>{pupil}<circle cx="48" cy="48" r="5.3" fill="#ff796f"/><circle cx="50" cy="45" r="1.8" fill="{PAPER}"/></g>
<path d="M23 27v-7h9m41 7v-7h-9M23 69v7h9m41-7v7h-9" fill="none" stroke="{ORANGE}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>'''


def daywell(live):
    second = animate(live, '<animateTransform attributeName="transform" type="rotate" from="0 48 49" to="360 48 49" dur="12s" repeatCount="indefinite"/>')
    return f'''<path d="M28 18H18v10m50-10h10v10M18 68v10h10m50-10v10H68" fill="none" stroke="{ORANGE}" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="48" cy="49" r="23" fill="{ORANGE}" fill-opacity=".05" stroke="{PAPER}" stroke-width="2.8"/>
<path d="M48 30v3m19 16h-3M48 68v-3M29 49h3" stroke="{PAPER}" stroke-opacity=".45" stroke-width="2" stroke-linecap="round"/>
<path d="M48 49V36m0 13 11 7" fill="none" stroke="{ORANGE}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
<g>{second}<path d="M48 49 37 39" stroke="#91d992" stroke-width="1.8" stroke-linecap="round"/><circle cx="36" cy="38" r="2.7" fill="#91d992"/></g>
<circle cx="48" cy="49" r="3.6" fill="{PAPER}"/>
<path d="M42 16h12" stroke="#91d992" stroke-width="2.7" stroke-linecap="round"/>'''


ICONS = {
    "family-guard": ("Family Guard protection", "A leaf seal inside a protective shield with a slowly orbiting wellbeing marker.", "#67d8bf", family_guard),
    "easata": ("EASATA risk analysis", "A radar scan and connected decision points representing explainable transaction review.", "#68baff", easata),
    "recallmind": ("RecallMind learning", "An open book, moving page highlight and gently floating recall spark.", "#bd9eff", recallmind),
    "cybersentinel": ("CyberSentinel investigation", "An observing eye with a slow lateral scan representing evidence review.", "#ff796f", cybersentinel),
    "daywell": ("Daywell focus", "A focus timer within corner brackets with a smoothly rotating progress hand.", "#91d992", daywell),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (title, description, accent, draw) in ICONS.items():
        for live in (True, False):
            body = frame(name, title, description, accent, draw(live))
            parsed = ET.fromstring(body)
            animations = [node for node in parsed.iter() if node.tag.rsplit("}", 1)[-1].startswith("animate")]
            assert bool(animations) == live, name
            filename = name + ("" if live else "-still") + ".svg"
            (OUT / filename).write_text(body + "\n", encoding="utf-8", newline="\n")
    print("Generated and XML-verified five animated icons and five reduced-motion stills.")


if __name__ == "__main__":
    main()
