"""Generate Figure 3 (diagnosis module flow) as a self-contained SVG."""

from pathlib import Path

W, H = 1200, 410
OUT = Path(__file__).with_name("fig3-modulo-diagnostico.svg")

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
ICONS["expand"] = '<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>'
ICONS["filter"] = '<path d="M3 4h18l-7 8.5V19l-4 2v-8.5z"/>'
ICONS["chat"] = '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>'
ICONS["alert"] = '<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5v.5"/>'

# Box types: fill, stroke, dashed.
TYPES = {
    "own": ("#E3F0FB", "#2B6CB0", False),
    "store": ("#FFF1D6", "#B7791F", False),
    "neutral": ("#EEF0F3", "#5A6270", False),
    "out": ("#E6F6EC", "#2F855A", False),
    "warn": ("#FFF3EC", "#C05621", True),
}
STAGE = "#1D4ED8"
LLM_FILL, LLM_STROKE = "#F1E8FB", "#6B46C1"

out: list[str] = []


def box(x, y, w, h, kind, icon, titles, subs=(), llm=False):
    fill, stroke, dashed = TYPES[kind]
    dash = ' stroke-dasharray="7 4"' if dashed else ""
    out.append(f'<rect x="{x + 2}" y="{y + 3}" width="{w}" height="{h}" rx="9" fill="#000" opacity="0.07"/>')
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.7"{dash}/>')
    size = 30
    ix, iy = x + 12, y + (h - size) / 2
    out.append(
        f'<g transform="translate({ix},{iy}) scale({size / 24:.4f})" fill="none" stroke="{stroke}" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>'
    )
    lines = [(t, True) for t in titles] + [(s, False) for s in subs]
    heights = [19 if bold else 17 for _, bold in lines]
    ty = y + (h - sum(heights)) / 2 + 14
    for (text, bold), lh in zip(lines, heights):
        style = 'font-size="15.5" font-weight="bold" fill="#1A202C"' if bold else 'font-size="12.5" fill="#2D3748"'
        out.append(f'<text x="{x + 52}" y="{ty:.1f}" {style}>{text}</text>')
        ty += lh
    if llm:
        chip(x + w - 46, y - 9)
    return x + w / 2, y + h / 2


def chip(x, y):
    out.append(f'<rect x="{x}" y="{y}" width="38" height="18" rx="9" fill="{LLM_FILL}" stroke="{LLM_STROKE}" stroke-width="1.3"/>')
    out.append(f'<text x="{x + 19}" y="{y + 13}" font-size="10.5" font-weight="bold" fill="{LLM_STROKE}" text-anchor="middle">LLM</text>')


def stage(n, x, y, w, h):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#F3F7FF" stroke="#C9DAF8" stroke-width="1.2"/>')
    out.append(f'<circle cx="{x + 4}" cy="{y + 4}" r="13" fill="{STAGE}"/>')
    out.append(f'<text x="{x + 4}" y="{y + 9}" font-size="14" font-weight="bold" fill="#FFF" text-anchor="middle">{n}</text>')


def line(d, dashed=False, end=True):
    cls = 'stroke="#C05621" stroke-dasharray="6 4"' if dashed else 'stroke="#4A5568"'
    me = ' marker-end="url(#ah)"' if end else ""
    out.append(f'<path d="{d}" fill="none" {cls} stroke-width="1.7"{me}/>')


def label(x, y, text, color="#4A5568"):
    out.append(f'<text x="{x}" y="{y}" font-size="12.5" font-weight="bold" fill="{color}">{text}</text>')


out.append(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
    'font-family="Arial, Liberation Sans, sans-serif">'
)
out.append(
    '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
    'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4A5568"/></marker></defs>'
)
out.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')

# Row 1: profile and catalog, questionnaire, interpretation.
stage(1, 10, 18, 510, 182)
stage(2, 545, 18, 295, 114)
stage(3, 865, 18, 325, 114)
box(22, 30, 150, 90, "neutral", "user", ["Perfil de", "la empresa"])
cx, cy = 237, 75
out.append(f'<path d="M{cx},{cy - 42} L{cx + 50},{cy} L{cx},{cy + 42} L{cx - 50},{cy} z" fill="#FFFFFF" stroke="#4A5568" stroke-width="1.7"/>')
out.append(f'<text x="{cx}" y="{cy + 5}" font-size="13" font-weight="bold" fill="#1A202C" text-anchor="middle">¿Riesgo I?</text>')
line(f"M172,75 L{cx - 50},75")
line(f"M{cx + 50},75 L325,75")
label(cx + 60, 67, "Sí", "#2F855A")
box(325, 30, 185, 90, "store", "checklist", ["Catálogo"], ["por trabajadores:", "1–10 · 11–50 · > 50"])
line(f"M{cx},{cy + 42} L{cx},150", dashed=True)
label(cx + 8, 140, "No", "#C05621")
out.append('<rect x="172" y="150" width="130" height="36" rx="8" fill="#FFF3EC" stroke="#C05621" stroke-width="1.5" stroke-dasharray="6 4"/>')
out.append('<text x="237" y="173" font-size="12.5" font-weight="bold" fill="#C05621" text-anchor="middle">Fuera de alcance</text>')
line("M510,75 L560,75")
box(560, 30, 265, 90, "own", "clipboard", ["Cuestionario"], ["por requisito; preguntas", "activadas por dependencias"])
line("M825,75 L880,75")
box(880, 30, 300, 90, "own", "chat", ["Interpretación"], ["reglas primero; LLM solo", "si la respuesta es ambigua"], llm=True)

# Row 2 (right to left): rule assessment, then score and report.
stage(4, 865, 238, 325, 114)
stage(5, 125, 238, 715, 114)
line("M1030,120 L1030,250")
box(880, 250, 300, 90, "own", "scale", ["Evaluación por reglas"], ["cumple · no cumple ·", "insuficiente · no aplica"])
line("M930,250 L930,205 L692,205 L692,120")
out.append('<text x="811" y="222" font-size="12" font-style="italic" fill="#4A5568" text-anchor="middle">siguiente requisito</text>')
line("M880,295 L810,295")
out.append('<text x="845" y="318" font-size="11.5" font-style="italic" fill="#4A5568" text-anchor="middle">al completar</text>')
box(590, 250, 220, 90, "own", "table", ["Puntaje y", "valoración"], ["tabla art. 27 → art. 28"])
line("M590,295 L550,295")
box(330, 250, 220, 90, "own", "file", ["Brechas"], ["explicación y", "acción orientativa"], llm=True)
line("M330,295 L290,295")
box(140, 250, 150, 90, "out", "pdf", ["Informe", "PDF"])

# Legend.
chip(20, 378)
out.append('<text x="66" y="391" font-size="12.5" fill="#2D3748">paso que usa el modelo de lenguaje</text>')
out.append('<rect x="330" y="379" width="34" height="16" rx="4" fill="#FFF1D6" stroke="#B7791F" stroke-width="1.3"/>')
out.append('<text x="372" y="391" font-size="12.5" fill="#2D3748">dato almacenado (JSON)</text>')
out.append('<path d="M560,387 L600,387" stroke="#C05621" stroke-dasharray="6 4" stroke-width="1.7"/>')
out.append('<text x="608" y="391" font-size="12.5" fill="#2D3748">empresa fuera del alcance: no se diagnostica</text>')

out.append("</svg>")
OUT.write_text("\n".join(out), encoding="utf-8")
print(OUT)
