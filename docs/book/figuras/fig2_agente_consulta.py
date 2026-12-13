"""Generate Figure 2 (consultation agent flow) as a self-contained SVG."""

from pathlib import Path

W, H = 1200, 410
OUT = Path(__file__).with_name("fig2-agente-consulta.svg")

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

# Row 1: question, context, comprehension, retrieval.
stage(1, 215, 18, 290, 114)
stage(2, 530, 18, 255, 114)
stage(3, 810, 18, 375, 114)
box(20, 30, 170, 90, "neutral", "user", ["Pregunta"], ["del usuario"])
box(225, 30, 270, 90, "own", "chat", ["Contexto"], ["perfil de la empresa +", "3 memorias similares"], llm=True)
box(540, 30, 235, 90, "own", "expand", ["Expansión de", "la consulta"], ["términos normativos"], llm=True)
box(820, 30, 355, 90, "own", "search", ["Recuperación híbrida"], ["vectorial + BM25 → RRF → reordenamiento", "60 + 60 → 16 → 8 fragmentos"])
line("M190,75 L225,75")
line("M495,75 L540,75")
line("M775,75 L820,75")

# Row 2: parent expansion, validation with decision, answer and memory.
stage(4, 15, 203, 225, 114)
stage(5, 265, 203, 420, 114)
stage(6, 705, 172, 480, 188)
line("M997,120 L997,150", end=False)
line("M997,150 L127,150 L127,215")
box(25, 215, 205, 90, "store", "layers", ["Fragmentos", "padre"], ["artículo o sección"])
box(275, 215, 245, 90, "own", "filter", ["Juicio de relevancia"], ["descarta no relevantes;", "añade tablas vinculadas"], llm=True)
cx, cy = 610, 260
out.append(f'<path d="M{cx},{cy - 48} L{cx + 62},{cy} L{cx},{cy + 48} L{cx - 62},{cy} z" fill="#FFFFFF" stroke="#4A5568" stroke-width="1.7"/>')
out.append(f'<text x="{cx}" y="{cy - 3}" font-size="13" font-weight="bold" fill="#1A202C" text-anchor="middle">¿Queda</text>')
out.append(f'<text x="{cx}" y="{cy + 14}" font-size="13" font-weight="bold" fill="#1A202C" text-anchor="middle">evidencia?</text>')
line("M230,260 L275,260")
line(f"M520,260 L{cx - 62},260")
box(735, 180, 215, 70, "out", "file", ["Respuesta citada"], ["cada afirmación con [n]"], llm=True)
box(735, 272, 215, 70, "warn", "alert", ["Aviso de", "insuficiencia"], ["explica el motivo"], llm=True)
line(f"M{cx + 62},{cy} L705,{cy}", end=False)
line("M705,260 L705,215 L735,215")
line("M705,260 L705,307 L735,307", dashed=True)
label(708, 205, "Sí", "#2F855A")
label(708, 328, "No", "#C05621")
box(985, 215, 190, 90, "store", "database", ["Memoria", "conversacional"], ["turno guardado"])
line("M950,215 L967,215 L967,307 L950,307", end=False)
line("M967,260 L985,260")

# Legend.
chip(20, 378)
out.append('<text x="66" y="391" font-size="12.5" fill="#2D3748">paso que usa el modelo de lenguaje</text>')
out.append('<rect x="330" y="379" width="34" height="16" rx="4" fill="#FFF1D6" stroke="#B7791F" stroke-width="1.3"/>')
out.append('<text x="372" y="391" font-size="12.5" fill="#2D3748">lee o guarda datos almacenados</text>')
out.append('<path d="M590,387 L630,387" stroke="#C05621" stroke-dasharray="6 4" stroke-width="1.7"/>')
out.append('<text x="638" y="391" font-size="12.5" fill="#2D3748">rama sin evidencia: no se responde la pregunta</text>')

out.append("</svg>")
OUT.write_text("\n".join(out), encoding="utf-8")
print(OUT)
