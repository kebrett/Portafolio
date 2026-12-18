# -*- coding: utf-8 -*-
"""Diagramas SVG de cada caso de estudio, con textos en ES y EN.

Son diagramas de arquitectura dibujados a mano a partir de las auditorías,
no capturas de pantalla. Los colores salen de variables CSS del tema.
"""
from html import escape


def _box(x, y, w, h, title, sub="", kind="node"):
    t = escape(title)
    cx = x + w / 2
    out = [f'<g class="d-{kind}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>']
    if sub:
        out.append(f'<text x="{cx}" y="{y + h/2 - 4}" class="d-t">{t}</text>')
        out.append(f'<text x="{cx}" y="{y + h/2 + 15}" class="d-s">{escape(sub)}</text>')
    else:
        out.append(f'<text x="{cx}" y="{y + h/2 + 5}" class="d-t">{t}</text>')
    out.append("</g>")
    return "".join(out)


def _line(d, label="", lx=0, ly=0, both=False, dashed=False):
    cls = "d-edge" + (" d-dash" if dashed else "")
    start = ' marker-start="url(#arrow-s)"' if both else ""
    s = f'<path d="{d}" class="{cls}" marker-end="url(#arrow)"{start}/>'
    if label:
        s += f'<text x="{lx}" y="{ly}" class="d-l">{escape(label)}</text>'
    return s


def _plain(d):
    return f'<path d="{d}" class="d-edge"/>'


def _label(x, y, text, cls="d-l"):
    return f'<text x="{x}" y="{y}" class="{cls}">{escape(text)}</text>'


def _svg(w, h, body, title):
    return (
        f'<svg class="diagram" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}" xmlns="http://www.w3.org/2000/svg">'
        f"<title>{escape(title)}</title>"
        '<defs>'
        '<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="d-head"/></marker>'
        '<marker id="arrow-s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="d-head"/></marker>'
        "</defs>"
        + body + "</svg>"
    )


T = {
    "es": {
        "ff_title": "Arquitectura de Fudflow",
        "pos": ("Punto de venta web", "React 19 · Vite"),
        "apps": ("Apps iOS y Android", "Capacitor · push"),
        "menu": ("Carta digital", "SSR · autopedidos"),
        "api": ("API Express + Socket.IO", "Node.js · desplegada en Render"),
        "printity": ("Printity", "PC del restaurante"),
        "printers": ("Impresoras térmicas", "USB · red · Windows"),
        "mongo": ("MongoDB Atlas", "transacciones"),
        "wompi": ("Wompi", "pagos"),
        "r2": ("Cloudflare R2", "imágenes"),
        "resend": ("Resend", "correo"),
        "push": ("Firebase · APNs", "notificaciones"),
        "http": "HTTP + socket en vivo",
        "socket": "socket + JWT",
        "pr_title": "Arquitectura de Printity",
        "ff_server": ("Fudflow", "servidor en la nube"),
        "core": "Printity · núcleo en Rust",
        "sock": ("Socket", "tokio · tungstenite"),
        "tpl": ("Plantillas", "comanda y factura → ESC/POS"),
        "img": ("Logo y QR", "dibujados como imagen"),
        "ui": ("Ventana en Vue", "configuración y personalización"),
        "usb": ("USB", "directo o usbprint.sys"),
        "net": ("Red", "TCP puerto 9100"),
        "spool": ("Cola de Windows", "API Win32"),
        "req": "trabajo + jobId",
        "res": "resultado por impresora",
        "ms_title": "Arquitectura del sistema de Master",
        "office": ("App web de oficina", "React"),
        "tech": ("App Android de técnicos", "Capacitor"),
        "msapi": ("API Express", "Node.js"),
        "msdb": ("MongoDB", "oficina → Atlas"),
        "fcm": ("Firebase", "recordatorios push"),
        "recon": ("Conciliación bancaria", "Python · FastAPI · SQLite"),
        "pdf": ("Extracto bancario", "PDF"),
        "ledger": ("Auxiliar contable", "Excel"),
        "out": ("Sugerencias", "y exportación a Excel"),
        "tsa_title": "Avance automático en el cuadro del torneo",
        "qf": "Cuartos",
        "sf": "Semifinal",
        "f": "Final",
        "grp": ["1.º Grupo A", "2.º Grupo B", "1.º Grupo C", "2.º Grupo D", "1.º Grupo B", "2.º Grupo A", "1.º Grupo D", "2.º Grupo C"],
        "win": "Ganador",
        "slot": "posición",
    },
    "en": {
        "ff_title": "Fudflow architecture",
        "pos": ("Web point of sale", "React 19 · Vite"),
        "apps": ("iOS and Android apps", "Capacitor · push"),
        "menu": ("Digital menu", "SSR · self-ordering"),
        "api": ("Express + Socket.IO API", "Node.js · deployed on Render"),
        "printity": ("Printity", "restaurant PC"),
        "printers": ("Thermal printers", "USB · network · Windows"),
        "mongo": ("MongoDB Atlas", "transactions"),
        "wompi": ("Wompi", "payments"),
        "r2": ("Cloudflare R2", "images"),
        "resend": ("Resend", "email"),
        "push": ("Firebase · APNs", "notifications"),
        "http": "HTTP + live socket",
        "socket": "socket + JWT",
        "pr_title": "Printity architecture",
        "ff_server": ("Fudflow", "cloud server"),
        "core": "Printity · Rust core",
        "sock": ("Socket", "tokio · tungstenite"),
        "tpl": ("Templates", "ticket and receipt → ESC/POS"),
        "img": ("Logo and QR", "drawn as images"),
        "ui": ("Vue window", "settings and customization"),
        "usb": ("USB", "direct or usbprint.sys"),
        "net": ("Network", "TCP port 9100"),
        "spool": ("Windows queue", "Win32 API"),
        "req": "job + jobId",
        "res": "result per printer",
        "ms_title": "Master system architecture",
        "office": ("Office web app", "React"),
        "tech": ("Technicians' Android app", "Capacitor"),
        "msapi": ("Express API", "Node.js"),
        "msdb": ("MongoDB", "office → Atlas"),
        "fcm": ("Firebase", "push reminders"),
        "recon": ("Bank reconciliation", "Python · FastAPI · SQLite"),
        "pdf": ("Bank statement", "PDF"),
        "ledger": ("Accounting ledger", "Excel"),
        "out": ("Suggestions", "and Excel export"),
        "tsa_title": "Automatic advancement in the tournament bracket",
        "qf": "Quarterfinals",
        "sf": "Semifinal",
        "f": "Final",
        "grp": ["Group A #1", "Group B #2", "Group C #1", "Group D #2", "Group B #1", "Group A #2", "Group D #1", "Group C #2"],
        "win": "Winner",
        "slot": "slot",
    },
}


def fudflow(lang):
    t = T[lang]
    b = []
    # clientes
    b.append(_box(20, 20, 260, 64, *t["pos"]))
    b.append(_box(300, 20, 260, 64, *t["apps"]))
    b.append(_box(580, 20, 260, 64, *t["menu"]))
    # API
    b.append(_box(150, 160, 380, 72, *t["api"], kind="accent"))
    b.append(_line("M150,84 L260,158"))
    b.append(_line("M430,84 L340,158"))
    b.append(_line("M710,84 L440,158"))
    b.append(_label(560, 128, t["http"]))
    # Printity
    b.append(_box(610, 160, 230, 72, *t["printity"], kind="alt"))
    b.append(_line("M532,196 L608,196", both=True))
    b.append(_label(570, 182, t["socket"]))
    b.append(_box(610, 272, 230, 64, *t["printers"], kind="muted"))
    b.append(_line("M725,232 L725,270"))
    # bus inferior
    xs = [20, 187, 354, 521, 688]
    keys = ["mongo", "wompi", "r2", "resend", "push"]
    b.append(_plain("M340,232 L340,372"))
    b.append(_plain(f"M{xs[0]+76},372 L{xs[-1]+76},372"))
    for x, k in zip(xs, keys):
        b.append(_line(f"M{x+76},372 L{x+76},398"))
        b.append(_box(x, 400, 152, 60, *t[k], kind="muted" if k != "mongo" else "node"))
    return _svg(860, 480, "".join(b), t["ff_title"])


def printity(lang):
    t = T[lang]
    b = []
    b.append(_box(10, 70, 160, 72, *t["ff_server"], kind="muted"))
    # contenedor núcleo
    b.append('<g class="d-group"><rect x="300" y="20" width="310" height="320" rx="14"/></g>')
    b.append(_label(455, 44, t["core"], cls="d-gl"))
    b.append(_box(325, 60, 260, 64, *t["sock"], kind="accent"))
    b.append(_box(325, 158, 260, 64, *t["tpl"]))
    b.append(_box(325, 256, 260, 64, *t["img"]))
    b.append(_line("M455,124 L455,156"))
    b.append(_line("M455,222 L455,254"))
    # ida y vuelta con Fudflow
    b.append(_line("M170,88 L323,88"))
    b.append(_label(247, 78, t["req"]))
    b.append(_line("M323,116 L172,116"))
    b.append(_label(247, 136, t["res"]))
    # salidas
    outs = [("usb", 50), ("net", 158), ("spool", 266)]
    for k, y in outs:
        b.append(_box(670, y, 180, 60, *t[k], kind="alt"))
    b.append(_plain("M585,190 L635,190"))
    b.append(_plain("M635,80 L635,296"))
    for k, y in outs:
        b.append(_line(f"M635,{y+30} L668,{y+30}"))
    # ventana
    b.append(_box(325, 372, 260, 56, *t["ui"], kind="muted"))
    b.append(_line("M455,370 L455,342", dashed=True))
    return _svg(860, 450, "".join(b), t["pr_title"])


def master(lang):
    t = T[lang]
    b = []
    b.append(_box(20, 20, 230, 64, *t["office"]))
    b.append(_box(20, 110, 230, 64, *t["tech"]))
    b.append(_box(320, 64, 220, 68, *t["msapi"], kind="accent"))
    b.append(_box(610, 30, 230, 64, *t["msdb"]))
    b.append(_box(610, 116, 230, 60, *t["fcm"], kind="muted"))
    b.append(_line("M250,52 L318,88"))
    b.append(_line("M250,142 L318,110"))
    b.append(_line("M540,88 L608,64"))
    b.append(_line("M540,110 L608,140"))
    b.append(_line("M610,160 L252,160", dashed=True))
    # conciliación
    b.append(_box(320, 240, 220, 68, *t["recon"], kind="alt"))
    b.append(_box(20, 214, 230, 56, *t["pdf"], kind="muted"))
    b.append(_box(20, 286, 230, 56, *t["ledger"], kind="muted"))
    b.append(_box(610, 244, 230, 60, *t["out"], kind="muted"))
    b.append(_line("M250,242 L318,262"))
    b.append(_line("M250,314 L318,290"))
    b.append(_line("M540,274 L608,274"))
    return _svg(860, 362, "".join(b), t["ms_title"])


def tsa(lang):
    t = T[lang]
    b = []
    W, H = 210, 64
    cols = [20, 330, 640]
    b.append(_label(cols[0] + W / 2, 26, t["qf"], cls="d-gl"))
    b.append(_label(cols[1] + W / 2, 26, t["sf"], cls="d-gl"))
    b.append(_label(cols[2] + W / 2, 26, t["f"], cls="d-gl"))
    qy = [44, 124, 204, 284]
    sy = [84, 244]
    fy = [164]
    g = t["grp"]
    for i, y in enumerate(qy):
        b.append(_match(cols[0], y, W, H, g[2 * i], g[2 * i + 1], f'{t["slot"]} {i}'))
    for i, y in enumerate(sy):
        b.append(_match(cols[1], y, W, H, t["win"] + f" {2*i}", t["win"] + f" {2*i+1}", f'{t["slot"]} {i}', kind="accent"))
    b.append(_match(cols[2], fy[0], W, H, t["win"] + " 0", t["win"] + " 1", f'{t["slot"]} 0', kind="alt"))
    # conectores
    for i in range(2):
        a, c = qy[2 * i] + H / 2, qy[2 * i + 1] + H / 2
        mid = sy[i] + H / 2
        x0, x1, xm = cols[0] + W, cols[1], (cols[0] + W + cols[1]) / 2
        b.append(_plain(f"M{x0},{a} L{xm},{a} L{xm},{c} L{x0},{c}"))
        b.append(_line(f"M{xm},{mid} L{x1 - 2},{mid}"))
    a, c = sy[0] + H / 2, sy[1] + H / 2
    x0, x1, xm = cols[1] + W, cols[2], (cols[1] + W + cols[2]) / 2
    b.append(_plain(f"M{x0},{a} L{xm},{a} L{xm},{c} L{x0},{c}"))
    b.append(_line(f"M{xm},{fy[0] + H/2} L{x1 - 2},{fy[0] + H/2}"))
    return _svg(870, 372, "".join(b), t["tsa_title"])


def _match(x, y, w, h, p1, p2, slot, kind="node"):
    return (
        f'<g class="d-{kind}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>'
        f'<line x1="{x}" y1="{y + h/2}" x2="{x + w}" y2="{y + h/2}" class="d-sep"/>'
        f'<text x="{x + 14}" y="{y + 21}" class="d-p">{escape(p1)}</text>'
        f'<text x="{x + 14}" y="{y + h/2 + 21}" class="d-p">{escape(p2)}</text>'
        f'<text x="{x + w - 12}" y="{y + h + 15}" class="d-slot">{escape(slot)}</text></g>'
    )


DIAGRAMS = {"fudflow": fudflow, "printity": printity, "master": master, "tsa": tsa}
