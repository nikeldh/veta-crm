# -*- coding: utf-8 -*-
"""Construye index.html + guion.js a partir del CRM original (artifact de Claude).

El original guardaba en la base de datos interna de Claude, que solo admite
miembros de la organizacion: Janice (externa) caia en "modo local" y perdia
todo. Aqui se conserva su HTML/CSS y se sustituye la capa de datos por
app.js, que guarda en Supabase.

Uso: python build.py   (lee la fuente, escribe index.html y guion.js)

De donde sale la fuente, y por que no esta aqui
-----------------------------------------------
Este repo es PUBLICO (GitHub Pages lo sirve). El HTML original lleva nombres de
empresas reales en su bloque <script>, que build.py recorta y por eso nunca se
publica; subirlo al repo si los publicaria. De ahi el .gitignore.

Pero entonces la fuente vivia en una sola carpeta de un solo ordenador, y sin
ella este index.html solo se puede editar a mano. Asi que la copia buena esta en
el vault, que es un repo PRIVADO, y aqui se busca en los dos sitios.
"""
import io, os, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
# La raíz del workspace es la carpeta con .mcp.json (15-dic-2026: crm-web pasó a 20_VETA-OPS/ventas-espana)
RAIZ = BASE
while not os.path.exists(os.path.join(RAIZ, ".mcp.json")) and os.path.dirname(RAIZ) != RAIZ:
    RAIZ = os.path.dirname(RAIZ)
FUENTES = [
    os.path.join(BASE, ".original", "index.html"),
    os.path.join(RAIZ, "10_SEGUNDO-CEREBRO", "Segundo_Cerebro_AI-OPS", "projects", "crm-janice", "fuente", "index.html"),
]

ruta = next((f for f in FUENTES if os.path.exists(f)), None)
if ruta is None:
    sys.exit(
        "No encuentro el HTML original del CRM. Lo busco en:\n  "
        + "\n  ".join(FUENTES)
        + "\n\nEsta en el vault (repo privado), en projects/crm-janice/fuente/.\n"
        "No se sube a ESTE repo porque es publico y el original lleva nombres de clientes."
    )
print("fuente: %s" % ruta)
src = io.open(ruta, encoding="utf-8").read()

# ---------------------------------------------------------------- guion.js
m = re.search(r"const GUION_DEFAULT = (\{.*?\n  \});", src, re.S)
assert m, "no encuentro GUION_DEFAULT"
io.open(os.path.join(BASE, "guion.js"), "w", encoding="utf-8").write(
    "// Guion de llamada por defecto (si nadie lo ha editado en la base de datos).\n"
    "window.GUION_DEFAULT = " + m.group(1) + ";\n")

# ---------------------------------------------------------------- index.html
html = src[:src.index("<script>")]

def sub(old, new, count=1):
    global html
    assert html.count(old) >= 1, "falta: " + old[:60]
    html = html.replace(old, new, count)

sub("Midas Ops", "Veta Ops", -1) if "Midas Ops" in html else None

EXTRA_CSS = """
  .login{position:fixed;inset:0;z-index:50;background:var(--bg);display:flex;align-items:center;justify-content:center;padding:16px}
  .login[hidden]{display:none}
  .login-box{width:100%;max-width:380px;background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:28px 24px;box-shadow:var(--shadow);display:flex;flex-direction:column;gap:12px}
  .login-box h1{font-size:30px}
  .login-box p{margin:0;color:var(--ink-soft);font-size:14px;line-height:1.5}
  .login-box input{font-family:"IBM Plex Mono",monospace;font-size:18px;letter-spacing:.08em;text-transform:uppercase;padding:11px 12px;border-radius:7px;border:1px solid var(--border);background:var(--surface-2);color:var(--ink);width:100%}
  .login-box button{font-family:"Barlow Condensed",sans-serif;font-weight:700;font-size:17px;letter-spacing:.04em;text-transform:uppercase;background:var(--accent);color:var(--accent-ink);border:none;border-radius:7px;padding:11px;cursor:pointer}
  .login-err{color:var(--bad);font-size:13px;font-weight:600;min-height:1em}
  .user-chip{font-family:"IBM Plex Mono",monospace;font-size:12px;padding:3px 8px;border-radius:999px;background:var(--surface-2);color:var(--ink)}
  .logout{font-family:"IBM Plex Mono",monospace;font-size:11.5px;background:none;border:1px solid var(--border);border-radius:5px;padding:3px 8px;color:var(--ink-soft);cursor:pointer}
  .status-line{flex-wrap:wrap}
  .error-banner{margin-top:14px;padding:12px 14px;border-radius:6px;background:var(--bad-soft);color:var(--bad);font-weight:600;font-size:14px;line-height:1.45}
  .error-banner[hidden]{display:none}
  .save-btn{font-family:"IBM Plex Mono",monospace;font-size:12px;padding:6px 10px;border-radius:6px;background:var(--accent);color:var(--accent-ink);border:none;cursor:pointer}
  .card-meta{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
  .save-state{font-family:"IBM Plex Mono",monospace;font-size:11.5px;color:var(--ink-soft)}
  .save-state.ok{color:var(--good)} .save-state.pending{color:var(--warn)} .save-state.err{color:var(--bad);font-weight:600}
  .who-meta{font-family:"IBM Plex Mono",monospace;font-size:10.5px;color:var(--ink-soft)}
  .muted{color:var(--ink-soft)}
  .add-form input{width:100%}
  .prop-btn{font-family:"IBM Plex Mono",monospace;font-size:12px;padding:6px 10px;border-radius:6px;background:var(--surface-2);color:var(--ink);border:1px solid var(--border);cursor:pointer}
  .prop-btn:disabled{opacity:.55;cursor:default}
  .prop-chip{margin-top:8px;font-family:"IBM Plex Mono",monospace;font-size:11.5px;color:var(--ink-soft);background:var(--surface-2);border-radius:6px;padding:5px 8px}
  /* modulo Clinicas */
  .cli-intro{margin:4px 0 14px;padding:12px 14px;border-radius:8px;background:var(--surface);border:1px solid var(--border);font-size:14px;line-height:1.5}
  .cli-intro p{margin:0 0 6px} .cli-intro p:last-child{margin:0}
  .cli-meta{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
  .cli-meta .meta-chip{font-family:"IBM Plex Mono",monospace;font-size:12px;padding:5px 9px;border-radius:999px;background:var(--surface-2);color:var(--ink)}
  .cli-meta .meta-chip.ok{background:var(--good-soft);color:var(--good)}
  .encaje{font-family:"IBM Plex Mono",monospace;font-size:11px;font-weight:600;padding:2px 7px;border-radius:999px;margin-left:6px;vertical-align:middle}
  .encaje.e1{background:var(--good-soft);color:var(--good)} .encaje.e2{background:var(--warn-soft);color:var(--warn)} .encaje.e3{background:var(--surface-2);color:var(--ink-soft)}
  .senales{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
  .senal{font-family:"IBM Plex Mono",monospace;font-size:11px;padding:3px 7px;border-radius:5px;background:var(--surface-2);color:var(--ink-soft)}
  .senal.si{background:var(--info-soft);color:var(--info)}
  #cli-mensajes{margin:0 0 14px}
  /* filtros de Clinicas */
  .cli-panel{border:1px solid var(--border);border-radius:8px;background:var(--surface);margin:0 0 12px}
  .cli-panel summary{cursor:pointer;padding:10px 14px;font-family:"Barlow Condensed",sans-serif;font-weight:700;font-size:16px;letter-spacing:.03em;text-transform:uppercase;list-style:none;display:flex;align-items:center;gap:8px}
  .cli-panel summary::-webkit-details-marker{display:none}
  .cli-panel summary::after{content:"+";margin-left:auto;font-family:"IBM Plex Mono",monospace}
  .cli-panel[open] summary::after{content:"–"}
  .cli-activos{font-family:"IBM Plex Mono",monospace;font-size:11.5px;font-weight:500;text-transform:none;letter-spacing:0;padding:2px 8px;border-radius:999px;background:var(--accent);color:var(--accent-ink)}
  .cli-activos:empty{display:none}
  .cli-panel-body{padding:0 14px 14px;display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px}
  .cli-panel-body .ancho{grid-column:1/-1}
  .cli-senales{display:flex;flex-wrap:wrap;gap:6px}
  .cli-lbl{display:block;margin-bottom:5px;font-size:11px;color:var(--ink-soft);text-transform:uppercase;letter-spacing:.04em}
  .chip[aria-pressed="true"]{border-color:var(--ink);color:var(--ink);background:var(--surface-2);font-weight:500}
  .cli-acciones{display:flex;justify-content:flex-end;align-items:flex-end}
  .cli-count{font-family:"IBM Plex Mono",monospace;font-size:12px;color:var(--ink-soft);margin:-6px 0 12px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
  .cli-quitar{font-family:"IBM Plex Mono",monospace;font-size:11.5px;background:none;border:1px solid var(--border);border-radius:5px;padding:3px 8px;color:var(--ink);cursor:pointer}
  .cli-vacio{grid-column:1/-1;padding:18px;border:1px dashed var(--border);border-radius:8px;color:var(--ink-soft);font-size:14px;text-align:center}
  .cli-proxima{font-family:"IBM Plex Mono",monospace;font-size:11px;padding:3px 7px;border-radius:5px;align-self:flex-start}
  .cli-proxima.vencida{background:var(--bad-soft);color:var(--bad);font-weight:600}
  .cli-proxima.hoy{background:var(--warn-soft);color:var(--warn);font-weight:600}
  .cli-proxima.futura{background:var(--surface-2);color:var(--ink-soft)}
  /* guion de Clinicas */
  #guion-toolbar[hidden],#guion-content[hidden],#guion-clinicas[hidden]{display:none}
  .g-switch{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px;background:var(--surface-2);padding:4px;border-radius:8px;width:fit-content;max-width:100%}
  .g-switch-btn{font-family:"Barlow Condensed",sans-serif;font-weight:700;font-size:15px;letter-spacing:.03em;text-transform:uppercase;padding:8px 14px;border:none;border-radius:6px;cursor:pointer;background:transparent;color:var(--ink-soft)}
  .g-switch-btn.on{background:var(--surface);color:var(--ink);box-shadow:var(--shadow)}
  .g-switch-btn:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
  .gc-head{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap}
  .gc-voz{display:flex;align-items:center;gap:6px;font-family:"IBM Plex Mono",monospace;font-size:11.5px;color:var(--ink-soft)}
  .gc-reglas li{font-size:14px}
  .gc-mapa td:first-child{white-space:normal}
  .gc-mapa a{color:var(--ink);font-weight:600}
  .gc-mapa tr{cursor:pointer}
  .gc-mapa tr:hover td{background:var(--surface-2)}
  .gc-caso summary{font-size:14.5px}
  .gc-caso .gc-tec{font-family:"IBM Plex Mono",monospace;font-size:11.5px;font-weight:500;color:var(--accent);margin-left:6px}
  .gc-dato{font-size:13.5px;line-height:1.5;margin:0 0 8px}
  .gc-dato b.k{font-family:"IBM Plex Mono",monospace;font-size:10.5px;text-transform:uppercase;letter-spacing:.05em;color:var(--ink-soft);display:block;font-weight:500}
  .gc-pasos{margin:4px 0 10px;padding-left:20px}
  .gc-pasos li{font-size:13.5px;line-height:1.55;margin-bottom:5px}
  .gc-crm{font-size:13px;line-height:1.5;background:var(--info-soft);color:var(--ink);border-radius:6px;padding:8px 10px;margin-top:10px}
  .gc-plantilla{border:1px solid var(--border);border-radius:7px;background:var(--surface);margin:6px 0}
  .gc-plantilla summary{cursor:pointer;padding:8px 11px;font-family:"IBM Plex Mono",monospace;font-size:11.5px;list-style:none;display:flex;justify-content:space-between;gap:8px;align-items:center}
  .gc-plantilla summary::-webkit-details-marker{display:none}
  .gc-plantilla pre{margin:0;padding:0 11px 11px;white-space:pre-wrap;font-family:"Public Sans",sans-serif;font-size:13.5px;line-height:1.55}
  .tag-nuevo{font-family:"IBM Plex Mono",monospace;font-size:10px;font-weight:600;text-transform:uppercase;letter-spacing:.05em;padding:2px 6px;border-radius:4px;background:var(--warn-soft);color:var(--warn);margin-left:6px;vertical-align:middle}
  .gc-paso{border-left:3px solid var(--accent);padding:2px 0 2px 12px;margin:12px 0}
  .gc-paso h3{font-size:16px;text-transform:none;letter-spacing:0;margin:0 0 4px}
  .gc-v{white-space:nowrap}
"""
# el primer </style> es el del contenedor; el segundo es el del CRM
i = html.index("</style>", html.index("</style>") + 1)
html = html[:i] + EXTRA_CSS + html[i:]

sub('<span id="conn-text">conectando…</span>',
    '<span id="conn-text">conectando…</span>\n      <span class="user-chip" id="user-chip"></span>'
    '\n      <button class="logout" id="logout" type="button">salir</button>')

sub('</div>\n\n  <div class="tabs"',
    '</div>\n\n  <div class="error-banner" id="error-banner" role="alert" hidden></div>\n\n  <div class="tabs"')

sub('aria-controls="view-guion">Guion de llamada</button>',
    'aria-controls="view-guion">Guion de llamada</button>\n'
    '    <button class="tab-btn" id="tab-btn-actividad" role="tab" aria-selected="false" aria-controls="view-actividad" hidden>Actividad</button>')

# Modulo Clinicas (T-044): pestaña propia, despues de Pipeline. Las clinicas viven
# en crm.empresas con data.modulo = 'clinicas'; sus nombres NUNCA van en este repo.
sub('aria-controls="view-pipeline">Pipeline</button>',
    'aria-controls="view-pipeline">Pipeline</button>\n'
    '    <button class="tab-btn" id="tab-btn-clinicas" role="tab" aria-selected="false" aria-controls="view-clinicas">Clínicas</button>')

sub('  <section class="view" id="view-guion" hidden>',
    '  <section class="view" id="view-clinicas" hidden>\n'
    '    <div class="cli-intro" id="cli-intro"></div>\n'
    '    <div class="cli-meta" id="cli-meta"></div>\n'
    '    <div id="cli-mensajes"></div>\n'
    '    <div class="stats" id="cli-stats"></div>\n'
    # Filtros (24-nov): lugar, fechas, toques, encaje, anuncios y señales. El panel lo
    # rellena app.js una sola vez, para que el refresco de cada 20 s no le quite el foco.
    '    <details class="cli-panel" id="cli-panel"><summary>🔎 Filtrar y ordenar <span class="cli-activos" id="cli-activos"></span></summary>'
    '<div class="cli-panel-body" id="cli-panel-body"></div></details>\n'
    '    <div class="filters" id="cli-filters"></div>\n'
    '    <div class="cli-count" id="cli-count" aria-live="polite"></div>\n'
    '    <div class="grid" id="clinicas-grid"></div>\n'
    '  </section>\n\n'
    '  <section class="view" id="view-guion" hidden>')

# Guion de Clinicas (24-nov): aparte del de industria, dentro de la misma pestaña. Un
# selector arriba elige cual se ve. El de Clinicas no se edita desde el CRM (guion-clinicas.js).
sub('  <section class="view" id="view-guion" hidden>\n    <div class="g-toolbar">\n      <span class="g-toolbar-hint" id="guion-sync">',
    '  <section class="view" id="view-guion" hidden>\n'
    '    <div class="g-switch" role="group" aria-label="Qué guion ver">'
    '<button type="button" class="g-switch-btn" data-gvista="general">🏭 Industria y servicios</button>'
    '<button type="button" class="g-switch-btn" data-gvista="clinicas">🦷 Clínicas dentales</button></div>\n'
    '    <div class="g-toolbar" id="guion-toolbar">\n      <span class="g-toolbar-hint" id="guion-sync">')
sub('    <div id="guion-content"></div>\n',
    '    <div id="guion-content"></div>\n'
    '    <div id="guion-clinicas" hidden></div>\n')

sub('  <footer>',
    '  <section class="view" id="view-actividad" hidden>\n'
    '    <div class="g-toolbar">\n'
    '      <span class="g-toolbar-hint">Cada cambio de cada ficha: quién, cuándo, antes y después.</span>\n'
    '      <button class="edit-btn" id="actividad-refresh" type="button">↻ Actualizar</button>\n'
    '    </div>\n'
    '    <div class="g-section" id="actividad-list"></div>\n'
    '  </section>\n\n  <footer>')

sub('Conectado con Elkin en tiempo real — cualquier ficha que edites aquí, él la ve.',
    'Cada cambio se guarda en la base de datos y queda registrado — Elkin lo ve al momento.')

sub('<div class="wrap">',
    '<div class="login" id="login" hidden>\n'
    '  <div class="login-box">\n'
    '    <span class="eyebrow">Veta Ops · Fuerza de venta</span>\n'
    '    <h1>CRM de Janice</h1>\n'
    '    <p>Escribe tu código de acceso. Solo se pide la primera vez en este dispositivo.</p>\n'
    '    <input id="login-code" autocomplete="off" autocapitalize="characters" placeholder="XXXXXX-XXXXXX" aria-label="Código de acceso">\n'
    '    <button id="login-btn" type="button">Entrar</button>\n'
    '    <span class="login-err" id="login-err" role="alert"></span>\n'
    '  </div>\n'
    '</div>\n\n<div class="wrap">')

# sectores.js es propio (sección 05 del guion): build.py no lo genera ni lo pisa.
# clinicas.js tambien es propio (mensajes de primer contacto del modulo Clinicas).
# guion-clinicas.js es propio: casos, tecnicas y guion de venta de Clinicas (cita las plantillas de clinicas.js).
html += ('<script src="sectores.js"></script>\n<script src="guion.js"></script>\n<script src="clinicas.js"></script>\n'
         '<script src="guion-clinicas.js"></script>\n<script src="app.js"></script>\n</body></html>\n')
html = html.replace("<head>", '<head><meta name="robots" content="noindex">', 1)

io.open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(html)
print("index.html %.1f KB · guion.js ok" % (len(html) / 1024.0))
