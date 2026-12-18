#!/usr/bin/env python3
"""Render a course thumbnail following the measured PE template.

Usage:
    python3 thumbnail.py 12 13      # writes /tmp/thumb-session<session>.png

Each session needs an entry in SPECS. The shared geometry and palette come from
the reference images in 2026/assets/thumbnails; do not edit the frame for one
session, add a spec instead.
"""
import subprocess
import sys
from xml.sax.saxutils import escape

NAVY = "#14253B"
CREAM = "#F3EFE7"
CORAL = "#EF4838"
GREY = "#5B6472"
TEAL_A = "#65AEB1"
TEAL_B = "#9AC9C4"

W, H = 3840, 2160
LEFT = 617
RIGHT = 3005


def top_size(label):
    """Accent panel label shrinks as it grows so it never leaves the panel."""
    n = len(label)
    if n <= 4:
        return 150
    if n <= 7:
        return 116
    return 92


def frame(accent, top_label, bottom_label, illustration):
    """Navy monogram panel, cream body, accent panel, shared by every session."""
    squares = []
    x = 198
    for i in range(4):
        col = TEAL_A if i % 2 == 0 else TEAL_B
        squares.append(f'<rect x="{x}" y="840" width="38" height="46" fill="{col}"/>')
        x += 38 + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<rect width="{W}" height="{H}" fill="{CREAM}"/>
<rect width="{LEFT}" height="{H}" fill="{NAVY}"/>
<rect x="{RIGHT}" width="{W - RIGHT}" height="{H}" fill="{accent}"/>

<text x="96" y="698" font-family="Helvetica Neue" font-weight="700" font-size="322" fill="{CREAM}" letter-spacing="-6">PE</text>
<rect x="150" y="770" width="314" height="20" fill="{CORAL}"/>
{''.join(squares)}

<text x="3422" y="340" text-anchor="middle" font-family="Helvetica Neue" font-weight="700" font-size="{top_size(top_label)}" fill="{NAVY}" letter-spacing="2">{escape(top_label)}</text>

{illustration}

<text x="3168" y="1831" font-family="Helvetica Neue" font-weight="700" font-size="70" fill="{NAVY}" letter-spacing="5">{escape(bottom_label)}</text>
</svg>'''


def left_column(kicker, line1, line2, subtitle, meta, size1=260):
    """Kicker, two headline lines, subtitle, rule, meta line and footer."""
    return f'''<rect x="800" y="300" width="16" height="98" fill="{CORAL}"/>
<text x="882" y="380" font-family="Helvetica Neue" font-weight="700" font-size="68" fill="{NAVY}" letter-spacing="4">{escape(kicker)}</text>
<text x="806" y="864" font-family="Helvetica Neue" font-weight="700" font-size="{size1}" fill="{NAVY}" letter-spacing="-2">{escape(line1)}</text>
<text x="806" y="1154" font-family="Helvetica Neue" font-weight="700" font-size="240" fill="{CORAL}" letter-spacing="-2">{escape(line2)}</text>
<text x="804" y="1332" font-family="Helvetica Neue" font-weight="700" font-size="70" fill="{NAVY}" letter-spacing="3">{escape(subtitle)}</text>
<rect x="800" y="1556" width="1898" height="4" fill="#D6D1C7"/>
<text x="804" y="1691" font-family="Helvetica Neue" font-weight="700" font-size="52" fill="{GREY}" letter-spacing="5">{escape(meta)}</text>
<text x="810" y="1815" font-family="Helvetica Neue" font-weight="500" font-size="50" fill="{GREY}" letter-spacing="5">PLATFORM ENGINEERING · 2026—2027</text>'''


def tiles(items, top=600, step=250, box_h=190):
    """Vertical stack of labelled tiles joined by arrows."""
    s = [f'<g fill="none" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round">']
    y = top
    for i, (label, sub) in enumerate(items):
        s.append(f'<rect x="3210" y="{y}" width="424" height="{box_h}" rx="18"/>')
        s.append(f'<text x="3422" y="{y + (100 if sub else 120)}" text-anchor="middle" font-family="Helvetica Neue" font-weight="700" font-size="56" fill="{NAVY}" stroke="none" letter-spacing="1" textLength="368" lengthAdjust="spacingAndGlyphs">{label}</text>')
        if sub:
            s.append(f'<text x="3422" y="{y + 148}" text-anchor="middle" font-family="Helvetica Neue" font-weight="600" font-size="30" fill="{NAVY}" stroke="none" letter-spacing="2" textLength="330" lengthAdjust="spacingAndGlyphs">{sub}</text>')
        y += box_h
        if i < len(items) - 1:
            s.append(f'<path d="M3422 {y + 8} v42"/>')
            s.append(f'<path d="M3400 {y + 30} l22 26 22 -26"/>')
            y += step - box_h + 12
    s.append('</g>')
    return "".join(s)


def layers_illustration():
    return tiles([("KUSTOMIZE", None), ("HELM", None), ("OPERATOR", None)],
                 top=590, step=310, box_h=200)


def cluster_illustration():
    return tiles([("ETCD", None), ("API SERVER", None), ("SCHEDULER", None), ("KUBELET", None)],
                 top=530, step=250, box_h=165)


SPECS = {
    "12": dict(
        accent="#57B3B0",
        top="BUNDLES",
        kicker="SESIÓN 12 / EMPAQUETADO",
        line1="DEL MANIFIESTO",
        size1=232,
        line2="AL OPERADOR",
        subtitle="TAINTS · KUSTOMIZE · HELM · CRDS",
        meta="KUSTOMIZE · HELM · GRAFANA OPERATOR",
        illustration=layers_illustration,
    ),
    "13": dict(
        accent="#7E93E8",
        top="DESDE CERO",
        kicker="SESIÓN 13 / DESDE CERO",
        line1="KUBERNETES",
        line2="PASO A PASO",
        subtitle="ETCD · API SERVER · SCHEDULER · KUBELET",
        meta="CONTROL PLANE · WORKER · KUBE-PROXY",
        illustration=cluster_illustration,
    ),
}


def build(session, out_png):
    spec = SPECS[session]
    base = frame(spec["accent"], spec["top"], "KUBERNETES", spec["illustration"]())
    left = left_column(spec["kicker"], spec["line1"], spec["line2"],
                       spec["subtitle"], spec["meta"], spec.get("size1", 260))
    svg = base.replace("</svg>", left + "</svg>")
    svg_path = out_png.replace(".png", ".svg")
    with open(svg_path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), "-o", out_png, svg_path], check=True)
    return svg_path


if __name__ == "__main__":
    for session in sys.argv[1:]:
        out = f"/tmp/thumb-session{session}.png"
        print(build(session, out), "->", out)
