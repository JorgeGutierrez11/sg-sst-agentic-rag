"""Generate Figure 1 (general architecture) as a self-contained SVG."""

from pathlib import Path

W, H = 1200, 700
OUT = Path(__file__).with_name("fig1-arquitectura-general.svg")

# Icons drawn on a 24x24 grid, stroke only (no <use>, for Word compatibility).
ICONS = {
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21v-1a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v1"/>',
    "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "code": '<path d="M16 18l6-6-6-6M8 6l-6 6 6 6"/>',
    "bot": '<rect x="3" y="8" width="18" height="12" rx="3"/><path d="M12 8V5"/><circle cx="12" cy="3.5" r="1.5"/><path d="M9 13v2M15 13v2M1 13v3M23 13v3"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    "clipboard": '<rect x="5" y="4" width="14" height="18" rx="2"/><rect x="9" y="2" width="6" height="4" rx="1"/><path d="M9 14l2 2 4-4"/>',
    "pdf": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>',
    "database": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.5-4.5"/>',
    "layers": '<path d="M12 2l10 5-10 5L2 7z"/><path d="M2 12l10 5 10-5M2 17l10 5 10-5"/>',
    "checklist": '<path d="M3 6l1.5 1.5L7 5M3 12l1.5 1.5L7 11M3 18l1.5 1.5L7 17M11 6h10M11 12h10M11 18h10"/>',
    "table": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M10 3v18"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h8"/>',
    "refresh": '<path d="M20 12a8 8 0 0 1-14 5.3M4 12a8 8 0 0 1 14-5.3"/><path d="M18 2.5v4.5h-4.5M6 21.5V17h4.5"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    "scale": '<path d="M12 3v18M6 21h12M4 7h16"/><path d="M7 7l-3.5 7h7zM17 7l-3.5 7h7z"/>',
}

# Box types: fill, stroke, dashed.
TYPES = {
    "own": ("#E3F0FB", "#2B6CB0", False),
    "store": ("#FFF1D6", "#B7791F", False),
    "ext": ("#F1E8FB", "#6B46C1", True),
    "neutral": ("#EEF0F3", "#5A6270", False),
    "out": ("#E6F6EC", "#2F855A", False),
}

# Layers: label, sublabel, y, height, band fill, band stroke, marker color.
LAYERS = [
    ("D", "Aplicación", None, 10, 125, "#EEF5FF", "#BFD7FF", "#1D4ED8"),
    ("C", "Servicios", None, 145, 225, "#F4F0FF", "#D9CCFF", "#5B3FC4"),
    ("B", "Persistencia", None, 380, 145, "#FFF8EC", "#F5DDB0", "#B45309"),
    ("A", "Preparación", "(fuera de línea)", 545, 145, "#ECFAF5", "#BDE8D8", "#0F766E"),
]

out: list[str] = []


def box(x, y, w, h, kind, icon, titles, subs=()):
    fill, stroke, dashed = TYPES[kind]
    dash = ' stroke-dasharray="7 4"' if dashed else ""
    out.append(f'<rect x="{x + 2}" y="{y + 3}" width="{w}" height="{h}" rx="9" fill="#000" opacity="0.07"/>')
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.7"{dash}/>')
    size = 32
    ix, iy = x + 12, y + (h - size) / 2
    scale = size / 24
    out.append(
        f'<g transform="translate({ix},{iy}) scale({scale:.4f})" fill="none" stroke="{stroke}" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>'
    )
    lines = [(t, True) for t in titles] + [(s, False) for s in subs]
    heights = [19 if bold else 17 for _, bold in lines]
    ty = y + (h - sum(heights)) / 2 + 14
    tx = x + 54
    for (text, bold), lh in zip(lines, heights):
        style = 'font-size="15.5" font-weight="bold" fill="#1A202C"' if bold else 'font-size="12.5" fill="#2D3748"'
        out.append(f'<text x="{tx}" y="{ty:.1f}" {style}>{text}</text>')
        ty += lh
    return x + w / 2, y, y + h


def line(d, dashed=False, start=False, end=True):
    cls = 'stroke="#6B46C1" stroke-dasharray="6 4"' if dashed else 'stroke="#4A5568"'
    ms = ' marker-start="url(#ah)"' if start else ""
    me = ' marker-end="url(#ah)"' if end else ""
    out.append(f'<path d="{d}" fill="none" {cls} stroke-width="1.7"{ms}{me}/>')


out.append(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
    'font-family="Arial, Liberation Sans, sans-serif">'
)
out.append(
    '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
    'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4A5568"/></marker></defs>'
)
out.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')

for letter, label, sub, y, h, bfill, bstroke, mcol in LAYERS:
    out.append(f'<rect x="10" y="{y}" width="1180" height="{h}" rx="10" fill="{bfill}" stroke="{bstroke}" stroke-width="1.2"/>')
    out.append(f'<rect x="10" y="{y}" width="8" height="{h}" rx="4" fill="{mcol}"/>')
    cy = y + h / 2 - (8 if sub else 0)
    out.append(f'<circle cx="44" cy="{cy}" r="15" fill="{mcol}"/>')
    out.append(f'<text x="44" y="{cy + 5.5}" font-size="16" font-weight="bold" fill="#FFF" text-anchor="middle">{letter}</text>')
    out.append(f'<text x="67" y="{cy + 5.5}" font-size="15.5" font-weight="bold" fill="{mcol}">{label}</text>')
    if sub:
        out.append(f'<text x="67" y="{cy + 24}" font-size="12.5" fill="#4A5568">{sub}</text>')

# D: application
box(190, 30, 220, 85, "neutral", "user", ["Usuario"], ["MiPyme de riesgo I"])
box(450, 30, 230, 85, "own", "monitor", ["Interfaz web"])
api_x, _, api_b = box(715, 30, 270, 85, "own", "code", ["API REST única"], ["JSON · consulta y diagnóstico"])
line("M410,72 L450,72", start=True)
line("M680,72 L715,72", start=True)

# C: services
ag_x, ag_t, ag_b = box(190, 190, 280, 100, "own", "bot", ["Agente de consulta", "normativa"], ["pregunta → respuesta citada"])
box(500, 202, 170, 76, "ext", "chip", ["LLM"], ["servicio externo", "vía API"])
md_x, md_t, md_b = box(700, 190, 300, 100, "own", "clipboard", ["Módulo de diagnóstico"], ["cuestionario → estado de", "requisitos y puntaje"])
box(1030, 205, 145, 70, "out", "pdf", ["Informe", "PDF"])
line(f"M{api_x},{api_b} L{api_x},168", end=False)
line(f"M{ag_x},168 L{md_x},168", end=False)
line(f"M{ag_x},168 L{ag_x},{ag_t}")
line(f"M{md_x},168 L{md_x},{md_t}")
line("M470,240 L500,240", start=True)
line("M700,240 L670,240", dashed=True)
line("M1000,240 L1030,240")
out.append('<text x="585" y="322" font-size="12.5" font-style="italic" fill="#4A5568" text-anchor="middle">'
           "Estado de conversaciones y sesiones: en memoria del servicio</text>")

# B: persistence
bw, gap, bx = 186, 15.5, 190
specs = [
    ("database", ["Índice", "vectorial"], ["ChromaDB · SQLite"]),
    ("search", ["Índice léxico"], ["BM25 · NPY + JSON"]),
    ("layers", ["Fragmentos", "padre"], ["JSONL"]),
    ("checklist", ["Catálogos de", "requisitos"], ["JSON"]),
    ("table", ["Tabla de", "valores"], ["JSON · art. 27"]),
]
centers = []
for i, (icon, titles, subs) in enumerate(specs):
    cx, top, bottom = box(bx + i * (bw + gap), 398, bw, 95, "store", icon, titles, subs)
    centers.append(cx)
line(f"M{ag_x},{ag_b} L{ag_x},355", end=False)
line(f"M{centers[0]},355 L{centers[2]},355", end=False)
for c in centers[:3]:
    line(f"M{c},355 L{c},398")
line(f"M{md_x},{md_b} L{md_x},355", end=False)
line(f"M{md_x},355 L{centers[4]},355", end=False)
for c in centers[3:]:
    line(f"M{c},355 L{c},398")

# A: preparation
box(190, 570, 130, 95, "neutral", "file", ["Normas"], ["DOCX"])
box(338, 570, 170, 95, "own", "refresh", ["Conversión", "y limpieza"], ["→ Markdown"])
box(526, 570, 180, 95, "own", "grid", ["Fragmentos", "padre / hijo"], ["y tablas → JSONL"])
ix, _, _ = box(724, 570, 150, 95, "own", "database", ["Índices"], ["ChromaDB", "y BM25"])
rx, _, _ = box(900, 570, 280, 95, "neutral", "scale", ["Requisitos y reglas"], ["JSON, elaborados a partir de", "la Resolución 0312 de 2019"])
line("M320,617 L338,617")
line("M508,617 L526,617")
line("M706,617 L724,617")
line(f"M{ix},570 L{ix},535", end=False)
line(f"M{centers[0]},535 L{ix},535", end=False)
for c in centers[:3]:
    line(f"M{c},535 L{c},493")
line(f"M{rx},570 L{rx},535", end=False)
line(f"M{centers[3]},535 L{centers[4]},535", end=False)
for c in centers[3:]:
    line(f"M{c},535 L{c},493")

out.append("</svg>")
OUT.write_text("\n".join(out), encoding="utf-8")
print(OUT)
