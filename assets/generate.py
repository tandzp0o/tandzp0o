#!/usr/bin/env python3
"""Generate clean, minimalist SVG hero banners for README.md and README.en.md.

Usage:
    python assets/generate.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
FONT_SANS = "system-ui,-apple-system,'Segoe UI',Roboto,'Noto Sans',sans-serif"
FONT_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def render_pills(tags: list[str], start_x: int, y: int) -> str:
    """Render minimal dark slate tags in a horizontal row."""
    parts = []
    x = start_x
    for tag in tags:
        width = round(len(tag) * 7.6 + 28)
        parts.append(
            f'<g transform="translate({x},{y})">'
            f'<rect width="{width}" height="28" rx="6" fill="#161b26" stroke="#2a3342" stroke-width="1"/>'
            f'<text x="{width / 2:.1f}" y="18.5" text-anchor="middle" fill="#cbd5e1" '
            f'font-family="{FONT_SANS}" font-size="12.5" font-weight="500">{escape(tag)}</text>'
            f"</g>"
        )
        x += width + 10
    return "\n  ".join(parts)


def render_grid(x0: int, y0: int, cols: int, rows: int, step: int = 24) -> str:
    """Render a subtle architectural dot-matrix pattern."""
    dots = []
    for r in range(rows):
        for c in range(cols):
            dots.append(f'<circle cx="{x0 + c * step}" cy="{y0 + r * step}" r="1.1" fill="#94a3b8"/>')
    return f'<g opacity="0.16">{"".join(dots)}</g>'


def hero(lang: str) -> str:
    """Build a crisp dark minimalist hero SVG aligned with ton.id.vn."""
    w, h = 1200, 224
    copy = {
        "vi": {
            "kicker": "~/tandzp0o  ·  TP. HỒ CHÍ MINH, VIỆT NAM",
            "role": "Lập trình viên Fullstack  ·  Next.js · ASP.NET Core · Node.js",
            "tags": ["Hệ thống Đại học", "ERP / CRM Doanh nghiệp", "Web Apps & SaaS"],
            "meta_lines": [
                ("role", "fullstack-developer"),
                ("stack", "next.js / .net / sql"),
                ("focus", "end-to-end systems"),
                ("web", "ton.id.vn"),
            ],
        },
        "en": {
            "kicker": "~/tandzp0o  ·  HO CHI MINH CITY, VIETNAM",
            "role": "Fullstack Software Developer  ·  Next.js · ASP.NET Core · Node.js",
            "tags": ["Institutional Systems", "Enterprise ERP / CRM", "Web Apps & SaaS"],
            "meta_lines": [
                ("role", "fullstack-developer"),
                ("stack", "next.js / .net / sql"),
                ("focus", "end-to-end systems"),
                ("web", "ton.id.vn"),
            ],
        },
    }[lang]

    meta_svg = []
    for idx, (k, v) in enumerate(copy["meta_lines"]):
        y_pos = 88 + idx * 22
        meta_svg.append(
            f'<text x="886" y="{y_pos}" fill="#64748b" font-family="{FONT_MONO}" font-size="12.5">{escape(k)}:</text>'
            f'<text x="950" y="{y_pos}" fill="#e2e8f0" font-family="{FONT_MONO}" font-size="12.5">{escape(v)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Lê Trương Trọng Tấn">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b0e14"/>
      <stop offset="1" stop-color="#111726"/>
    </linearGradient>
    <radialGradient id="accentGlow" cx="0.82" cy="0.25" r="0.55">
      <stop offset="0" stop-color="#2563eb" stop-opacity="0.18"/>
      <stop offset="1" stop-color="#2563eb" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3b82f6"/>
      <stop offset="1" stop-color="#1d4ed8"/>
    </linearGradient>
    <clipPath id="clip">
      <rect width="{w}" height="{h}" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#clip)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <rect width="{w}" height="{h}" fill="url(#accentGlow)"/>
    {render_grid(740, 24, 19, 8)}

    <rect x="40" y="36" width="4" height="152" rx="2" fill="url(#bar)"/>

    <text x="64" y="50" fill="#60a5fa" font-family="{FONT_MONO}" font-size="13" letter-spacing="1.4">{escape(copy["kicker"])}</text>
    <text x="64" y="100" fill="#f8fafc" font-family="{FONT_SANS}" font-size="42" font-weight="700" letter-spacing="-0.6">Lê Trương Trọng Tấn</text>
    <text x="64" y="134" fill="#94a3b8" font-family="{FONT_SANS}" font-size="18.5" font-weight="400">{escape(copy["role"])}</text>

    {render_pills(copy["tags"], 64, 158)}

    <rect x="862" y="32" width="298" height="160" rx="10" fill="#0d121c" fill-opacity="0.92" stroke="#232c3d" stroke-width="1"/>
    <circle cx="886" cy="49" r="4" fill="#334155"/>
    <circle cx="900" cy="49" r="4" fill="#334155"/>
    <circle cx="914" cy="49" r="4" fill="#3b82f6"/>
    <line x1="862" y1="64" x2="1160" y2="64" stroke="#1e293b" stroke-width="1"/>
    {"".join(meta_svg)}
    <text x="886" y="178" fill="#3b82f6" font-family="{FONT_MONO}" font-size="12">&lt;TẤN /&gt;</text>
  </g>

  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13.5" fill="none" stroke="#252e3f" stroke-width="1"/>
</svg>
'''


if __name__ == "__main__":
    for lang in ("vi", "en"):
        target = OUT / f"hero-{lang}.svg"
        svg = hero(lang)
        target.write_text(svg, encoding="utf-8")
        print(f"{target.name}: {len(svg) / 1024:.1f} KB")
