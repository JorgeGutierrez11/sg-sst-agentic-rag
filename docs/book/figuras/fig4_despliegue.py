"""Generate Figure 4 (deployment and delivery) as a self-contained SVG."""

from pathlib import Path

W, H = 1200, 450
OUT = Path(__file__).with_name("fig4-despliegue.svg")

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
ICONS["cloud"] = '<path d="M7 19a5 5 0 0 1-.6-9.96A6.5 6.5 0 0 1 18.8 9.5 4.75 4.75 0 0 1 18 19z"/>'
ICONS["server"] = '<rect x="3" y="3" width="18" height="8" rx="2"/><rect x="3" y="13" width="18" height="8" rx="2"/><path d="M7 7h.01M7 17h.01"/>'
ICONS["git"] = '<circle cx="6" cy="5" r="2.5"/><circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="9" r="2.5"/><path d="M6 7.5v9M18 11.5c0 4-6 3-11 5"/>'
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
    "ext": ("#F1E8FB", "#6B46C1", True),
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

def marker(n, x, y):
    out.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{STAGE}"/>')
    out.append(f'<text x="{x}" y="{y + 5}" font-size="14" font-weight="bold" fill="#FFF" text-anchor="middle">{n}</text>')


def note(x, y, text, anchor="middle", size=12):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-style="italic" fill="#4A5568" text-anchor="{anchor}">{text}</text>')


# Runtime: user, public access, server with containers, external LLM.
box(20, 80, 140, 80, "neutral", "user", ["Usuario"], ["navegador"])
box(215, 80, 155, 80, "ext", "cloud", ["Cloudflare"], ["acceso público"])
out.append('<rect x="390" y="20" width="630" height="230" rx="12" fill="#F3F7FF" stroke="#C9DAF8" stroke-width="1.2"/>')
out.append('<g transform="translate(406,30) scale(0.9167)" fill="none" stroke="#2B6CB0" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + ICONS["server"] + '</g>')
out.append('<text x="440" y="47" font-size="14.5" font-weight="bold" fill="#1A202C">Servidor VPS Linux · Docker Compose</text>')
out.append('<text x="1005" y="47" font-size="12.5" fill="#2D3748" text-anchor="end">2 vCPU · 8 GB RAM · 100 GB</text>')
marker(2, 394, 24)
box(410, 80, 150, 80, "own", "cloud", ["Túnel"], ["cloudflared"])
box(585, 80, 170, 80, "own", "monitor", ["Interfaz web"], ["Next.js"])
marker(1, 589, 84)
box(815, 80, 190, 80, "own", "code", ["API REST"], ["FastAPI · consulta", "y diagnóstico"])
box(815, 182, 190, 56, "store", "database", ["Índices y corpus"], ["solo lectura"])
box(1045, 80, 145, 80, "ext", "chip", ["DeepSeek"], ["LLM vía API"])
line("M160,120 L215,120")
note(187, 112, "HTTPS", size=11)
line("M370,120 L410,120")
line("M560,120 L585,120")
line("M755,120 L815,120")
note(785, 112, "red", size=11)
note(785, 140, "interna", size=11)
line("M910,160 L910,182")
line("M1005,120 L1045,120")
note(485, 205, "sin puertos públicos:")
note(485, 221, "el túnel es la única entrada")

# Delivery: repositories, CI, registry, manual deployment.
out.append('<rect x="20" y="275" width="1170" height="125" rx="12" fill="#F7F7FA" stroke="#D5D9E0" stroke-width="1.2"/>')
marker(3, 24, 279)
box(40, 300, 215, 80, "neutral", "git", ["Repositorios"], ["backend y frontend"])
box(290, 300, 290, 80, "own", "refresh", ["GitHub Actions"], ["pruebas → imagen →", "prueba de endpoints"])
box(615, 300, 225, 80, "store", "layers", ["GHCR"], ["imagen por commit", "(etiqueta sha)"])
line("M255,340 L290,340")
line("M580,340 L615,340")
line("M727,300 L727,250", dashed=True)
note(745, 268, "despliegue manual: fijar versión, pull y up", anchor="start")
note(870, 345, "la VPS no se actualiza sola:", anchor="start")
note(870, 362, "cada versión se instala a mano", anchor="start")

# Legend.
out.append('<rect x="20" y="420" width="34" height="16" rx="4" fill="#F1E8FB" stroke="#6B46C1" stroke-width="1.3" stroke-dasharray="5 3"/>')
out.append('<text x="62" y="432" font-size="12.5" fill="#2D3748">servicio externo</text>')
out.append('<rect x="210" y="420" width="34" height="16" rx="4" fill="#FFF1D6" stroke="#B7791F" stroke-width="1.3"/>')
out.append('<text x="252" y="432" font-size="12.5" fill="#2D3748">datos o imágenes almacenadas</text>')
out.append('<path d="M480,428 L520,428" stroke="#C05621" stroke-dasharray="6 4" stroke-width="1.7"/>')
out.append('<text x="528" y="432" font-size="12.5" fill="#2D3748">paso manual</text>')

out.append("</svg>")
OUT.write_text("\n".join(out), encoding="utf-8")
print(OUT)
