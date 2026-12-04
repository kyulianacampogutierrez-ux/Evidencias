#!/usr/bin/env python3
"""Construye la presentación GA11-210201501-AA4-EV02 usando DeckCraft (.deckcraft, .pptx y .pdf)."""

import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile

BASE_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = BASE_DIR / "docs"
SLIDES_DIR = BASE_DIR / "assets" / "slides"
DOCS_DIR.mkdir(parents=True, exist_ok=True)
SLIDES_DIR.mkdir(parents=True, exist_ok=True)

NOMBRE_BASE = "GA11-210201501-AA4-EV02_Presentacion_Derechos_Pueblos"
DECKCRAFT_OUT = DOCS_DIR / f"{NOMBRE_BASE}.deckcraft"
PPTX_OUT = DOCS_DIR / f"{NOMBRE_BASE}.pptx"
PDF_OUT = DOCS_DIR / f"{NOMBRE_BASE}.pdf"
MD_OUT = DOCS_DIR / "PRESENTACION_CONTENIDO.md"
CMDS_OUT = BASE_DIR / "scripts" / "deckcraft_commands.txt"
LINK_OUT = BASE_DIR / "enlace_repositorio.txt"
ZIP_OUT = BASE_DIR / "KARENCAMPO_210201501_AA4_EV02_GUIA11.zip"

ENTREGA_DIR = Path("/home/danilo/Escritorio/Karen/SENA/ENTREGA_ZAJUNA_GA11-210201501-AA4-EV02")
ARTIFACT_DIR = Path("/home/danilo/.gemini/antigravity/brain/43f89f78-b1e8-4737-9bf7-cb09b24d06c8")
REPO_URL = (
    "https://github.com/kyulianacampogutierrez-ux/Evidencias/tree/main/"
    "PET-079_GA11-210201501-AA4-EV02_Presentacion_Derechos_Pueblos"
)

# Paleta institucional SENA + Meadow
C_DARK = "#14281D"
C_FOREST = "#1E3F2B"
C_GREEN = "#16A34A"
C_SENA = "#39A900"
C_MINT = "#EEF5EE"
C_CREAM = "#F8FAF8"
C_WHITE = "#FFFFFF"
C_SLATE = "#1E293B"
C_MUTED = "#475569"
C_BORDER = "#CBD5E1"
C_AMBER = "#D97706"
C_AMBER_BG = "#FEFCE8"
C_BLUE = "#1D4ED8"
C_BLUE_BG = "#EFF6FF"
C_TEAL = "#0F766E"
C_TEAL_BG = "#F0FDFA"
C_RED = "#B91C1C"
C_RED_BG = "#FEF2F2"


class DeckBuilder:
    def __init__(self):
        self.lines = []

    def cmd(self, name: str, params: dict | None = None):
        if params is None:
            self.lines.append(name)
        else:
            self.lines.append(f"{name}={json.dumps(params, ensure_ascii=False)}")

    def new_blank_slide(self, bg_color: str = C_CREAM):
        self.cmd("slide.new", {"layout": "blank"})
        self.cmd("design.background", {"color": bg_color})

    def rect(self, x, y, w, h, fill, line_color=None, line_w=1.0, radius=False):
        preset = "roundRect" if radius else "rect"
        self.cmd("shape.insert", {"preset": preset, "rect": [x, y, w, h], "text": ""})
        self.cmd("shape.fill", {"color": fill})
        if line_color:
            self.cmd("shape.line", {"color": line_color, "width": line_w})
        else:
            self.cmd("shape.line", {"none": True})

    def textbox(
        self,
        x,
        y,
        w,
        h,
        text,
        size=11.5,
        color=C_SLATE,
        bold=False,
        italic=False,
        align="left",
        anchor="top",
        font="Open Sans",
        line_spacing=1.22,
        margins=(8, 6, 8, 6),
    ):
        self.cmd("insert.textBox", {"rect": [x, y, w, h], "text": text})
        self.cmd("format.wrap", {"on": True})
        self.cmd("format.autofit", {"mode": "shrink"})
        self.cmd(
            "format.margins",
            {"left": margins[0], "top": margins[1], "right": margins[2], "bottom": margins[3]},
        )
        self.cmd("format.font", {"family": font})
        self.cmd("format.size", {"size": size})
        self.cmd("format.color", {"color": color})
        self.cmd("format.bold", {"on": bold})
        self.cmd("format.italic", {"on": italic})
        self.cmd("format.align", {"align": align})
        self.cmd("format.anchor", {"anchor": anchor})
        self.cmd("format.lineSpacing", {"lines": line_spacing})

    def pill(self, x, y, w, h, text, fill, text_color=C_WHITE, size=9.5):
        self.cmd("shape.insert", {"preset": "roundRect", "rect": [x, y, w, h], "text": text})
        self.cmd("shape.fill", {"color": fill})
        self.cmd("shape.line", {"none": True})
        self.cmd("format.font", {"family": "Open Sans"})
        self.cmd("format.size", {"size": size})
        self.cmd("format.bold", {"on": True})
        self.cmd("format.color", {"color": text_color})
        self.cmd("format.align", {"align": "center"})
        self.cmd("format.anchor", {"anchor": "middle"})

    def header_and_footer(self, slide_num: int, total: int, kicker: str, title: str):
        # Franja superior verde oscura y acento SENA
        self.rect(0, 0, 960, 68, fill=C_DARK)
        self.rect(0, 68, 960, 4, fill=C_SENA)
        self.textbox(
            28,
            7,
            720,
            18,
            kicker.upper(),
            size=8.8,
            color="#86EFAC",
            bold=True,
            margins=(0, 0, 0, 0),
            line_spacing=1.0,
        )
        self.textbox(
            28,
            24,
            880,
            38,
            title,
            size=19.5,
            color=C_WHITE,
            bold=True,
            font="Merriweather",
            margins=(0, 0, 0, 0),
            line_spacing=1.08,
        )
        # Pie de diapositiva consistente
        self.rect(0, 514, 960, 26, fill="#EDF2F7")
        self.textbox(
            28,
            517,
            740,
            20,
            "SENA CTPI Popayán (Ficha 3186681) · GA11-210201501-AA4-EV02 · Aprendiz: Karen Yuliana Campo",
            size=8.5,
            color=C_MUTED,
            margins=(0, 2, 0, 0),
            line_spacing=1.0,
        )
        self.textbox(
            820,
            517,
            112,
            20,
            f"Diapositiva {slide_num:02d} / {total:02d}",
            size=8.5,
            color=C_DARK,
            bold=True,
            align="right",
            margins=(0, 2, 0, 0),
            line_spacing=1.0,
        )

    def card_with_top_bar(
        self, x, y, w, h, accent, bg=C_WHITE, title="", body="", title_size=12.5, body_size=10.5, title_h=44
    ):
        self.rect(x, y, w, h, fill=bg, line_color=C_BORDER, line_w=1.0, radius=False)
        self.rect(x, y, w, 6, fill=accent)
        if title:
            self.textbox(
                x + 14,
                y + 13,
                w - 28,
                title_h,
                title,
                size=title_size,
                color=C_DARK,
                bold=True,
                font="Merriweather",
                margins=(0, 0, 0, 0),
                line_spacing=1.14,
            )
        if body:
            top_offset = (18 + title_h) if title else 14
            self.textbox(
                x + 14,
                y + top_offset,
                w - 28,
                h - top_offset - 12,
                body,
                size=body_size,
                color=C_SLATE,
                margins=(0, 0, 0, 0),
                line_spacing=1.24,
            )


def build_deck() -> list[str]:
    d = DeckBuilder()
    total = 10

    # Configuración global del tema
    d.cmd("design.theme", {"name": "Meadow"})
    d.cmd(
        "file.properties",
        {
            "title": "Derechos de los pueblos, solidaridad y ciudadanía laboral",
            "subject": "GA11-210201501-AA4-EV02 — Presentación",
            "author": "Karen Yuliana Campo",
            "company": "SENA CTPI Popayán",
        },
    )

    # =========================================================================
    # DIAPOSITIVA 1: PORTADA (Slide 0 existente -> blank + portada personalizada)
    # =========================================================================
    d.cmd("slide.layout", {"layout": "blank"})
    d.cmd("design.background", {"color": C_DARK})
    d.rect(0, 0, 18, 540, fill=C_SENA)
    d.rect(740, 0, 220, 540, fill=C_FOREST)
    d.pill(52, 48, 330, 28, "SENA · CTPI POPAYÁN · FICHA 3186681", fill=C_SENA, size=9.8)
    d.textbox(
        52,
        102,
        655,
        145,
        "Derechos de los Pueblos,\nSolidaridad y Ciudadanía Laboral",
        size=32,
        color=C_WHITE,
        bold=True,
        font="Merriweather",
        line_spacing=1.16,
        margins=(0, 0, 0, 0),
    )
    d.rect(52, 258, 140, 5, fill=C_SENA)
    d.textbox(
        52,
        278,
        645,
        74,
        "Visión integral de los derechos humanos de tercera generación, desarrollo sostenible, derechos de la naturaleza y paz territorial en Popayán y el departamento del Cauca.",
        size=13.5,
        color="#DCFCE7",
        line_spacing=1.28,
        margins=(0, 0, 0, 0),
    )
    d.rect(52, 385, 650, 108, fill="#0D1C14", line_color="#2F6F4E", line_w=1.2, radius=True)
    d.textbox(
        70,
        396,
        614,
        88,
        "Evidencia: GA11-210201501-AA4-EV02 — Presentación\n"
        "Competencia: 210201501 Derechos Fundamentales en el Trabajo\n"
        "Aprendiz: Karen Yuliana Campo  |  Programa: ADSO (Ficha 3186681)\n"
        "Lugar y fecha: Popayán, Cauca  ·  Diciembre de 2026",
        size=10.8,
        color="#E2E8F0",
        line_spacing=1.35,
        margins=(0, 0, 0, 0),
    )
    # Tarjeta derecha decorativa en portada
    d.rect(766, 80, 168, 380, fill=C_DARK, line_color="#4C9A2A", line_w=1.5, radius=True)
    d.textbox(
        778,
        102,
        144,
        340,
        "EJES CLAVE\n\n"
        "• Autodeterminación\n\n"
        "• Ambiente sano\n\n"
        "• Desarrollo sostenible\n\n"
        "• Derechos de la\n  naturaleza\n\n"
        "• Educación ambiental\n\n"
        "• Solidaridad y paz\n\n"
        "• Soluciones en el Cauca",
        size=11,
        color="#BBF7D0",
        bold=True,
        line_spacing=1.18,
        margins=(2, 2, 2, 2),
    )

    # =========================================================================
    # DIAPOSITIVA 2: INTRODUCCIÓN Y DERECHOS DE 3.ª GENERACIÓN
    # =========================================================================
    d.new_blank_slide()
    d.header_and_footer(
        2,
        total,
        "Introducción · Contexto histórico y constitucional",
        "Los derechos de los pueblos y la solidaridad (3.ª Generación)",
    )
    d.card_with_top_bar(
        28,
        88,
        445,
        245,
        accent=C_SENA,
        title="¿Por qué surgen desde los años ochenta?",
        body="Frente a las crisis ecológicas, la desigualdad global y los conflictos armados, los derechos de tercera generación trascienden el plano estrictamente individual para proteger bienes colectivos indispensables para la vida digna.\n\n"
        "Su propósito es articular el progreso social con el respeto por la identidad cultural, la justicia internacional, el uso ético de la ciencia y la tecnología, y la preservación del planeta para las generaciones presentes y futuras.",
        body_size=10.8,
    )
    # Cita Jefe Seattle
    d.rect(28, 348, 445, 148, fill=C_MINT, line_color=C_GREEN, line_w=1.4, radius=False)
    d.rect(28, 348, 6, 148, fill=C_GREEN)
    d.textbox(
        44,
        358,
        415,
        24,
        "Referente ético: Carta del Jefe Piel Roja (Jefe Seattle)",
        size=11.5,
        color=C_FOREST,
        bold=True,
        font="Merriweather",
        margins=(0, 0, 0, 0),
    )
    d.textbox(
        44,
        386,
        415,
        100,
        "«La tierra no pertenece al hombre, sino el hombre a la tierra. Todo está enlazado como la sangre que une a una familia. Lo que ocurra a la tierra les ocurrirá a los hijos de la tierra.»\n"
        "Esta cosmovisión anticipa el biocentrismo constitucional actual y recuerda que destruir el agua o los suelos vulnera directamente la dignidad humana y laboral.",
        size=10.2,
        color=C_SLATE,
        italic=True,
        line_spacing=1.24,
        margins=(0, 0, 0, 0),
    )
    # Panel derecho: mosaico de derechos de 3.ª generación
    d.rect(492, 88, 440, 408, fill=C_WHITE, line_color=C_BORDER, line_w=1.0, radius=False)
    d.rect(492, 88, 440, 6, fill=C_DARK)
    d.textbox(
        508,
        104,
        408,
        28,
        "Catálogo esencial de derechos de solidaridad",
        size=13,
        color=C_DARK,
        bold=True,
        font="Merriweather",
        margins=(0, 0, 0, 0),
    )
    pills = [
        ("Autodeterminación de los pueblos", C_BLUE),
        ("Independencia económica y política", C_FOREST),
        ("Identidad nacional y cultural", C_TEAL),
        ("Paz y coexistencia pacífica", C_GREEN),
        ("Cooperación y justicia internacional", C_DARK),
        ("Uso ético de ciencia y tecnología", C_BLUE),
        ("Solución alimentaria y ecológica", C_AMBER),
        ("Medio ambiente sano y vida digna", C_SENA),
    ]
    for idx, (label, col) in enumerate(pills):
        col_i = idx % 2
        row_i = idx // 2
        px = 508 + col_i * 208
        py = 142 + row_i * 84
        d.rect(px, py, 198, 70, fill="#F8FAFC", line_color=col, line_w=1.4, radius=False)
        d.rect(px, py, 7, 70, fill=col)
        d.textbox(
            px + 15,
            py + 10,
            175,
            50,
            label,
            size=10.5,
            color=C_DARK,
            bold=True,
            anchor="middle",
            margins=(0, 0, 0, 0),
            line_spacing=1.18,
        )

    # =========================================================================
    # DIAPOSITIVA 3: PREGUNTAS 1 Y 2
    # =========================================================================
    d.new_blank_slide()
    d.header_and_footer(
        3,
        total,
        "Cuerpo · Preguntas 1 y 2 del componente formativo",
        "Ambiente sano e integralidad de los derechos humanos",
    )
    d.card_with_top_bar(
        28,
        90,
        442,
        405,
        accent=C_GREEN,
        title="1. ¿Cómo interactúa el derecho a un medio ambiente sano con los derechos individuales y sociales?",
        title_h=50,
        body="• Condición habilitante de la vida: El ambiente sano (Art. 79 C.P.) es el soporte material que hace posibles la vida, la salud física y mental, y la integridad personal.\n\n"
        "• Vínculo directo con el trabajo decente: Un entorno contaminado por vertimientos, agroquímicos o ruido extremo impide ejercer el derecho al trabajo en condiciones dignas y seguras (Art. 25 C.P.).\n\n"
        "• Interdependencia con derechos sociales: La degradación de cuencas hídricas y suelos amenaza la seguridad alimentaria, el acceso al agua potable y la vivienda adecuada.\n\n"
        "• Justicia intergeneracional: Obliga al Estado y a las empresas a producir sin comprometer los recursos de las futuras generaciones.",
        body_size=10.2,
    )
    d.card_with_top_bar(
        490,
        90,
        442,
        405,
        accent=C_BLUE,
        title="2. ¿Por qué desarrollar una visión integral y global de los DD. HH. para evitar su distorsión?",
        title_h=50,
        body="• Principio de indivisibilidad: Todos los derechos humanos tienen igual jerarquía; no se puede defender la libertad económica sacrificando derechos laborales, sociales o ambientales.\n\n"
        "• Evita reduccionismos políticos: Una mirada fragmentada suele ocultar la precarización laboral o la exclusión rural bajo discursos de supuesto crecimiento económico.\n\n"
        "• Responsabilidad compartida sin fronteras: Los retos contemporáneos —cambio climático, migraciones y cadenas globales de valor— exigen cooperación internacional y cumplimiento universal de convenios OIT.\n\n"
        "• Enfoque territorial: Permite conectar los derechos humanos universales con las realidades concretas de comunidades campesinas, étnicas y urbanas del Cauca.",
        body_size=10.2,
    )

    # =========================================================================
    # DIAPOSITIVA 4: PREGUNTAS 3 Y 4
    # =========================================================================
    d.new_blank_slide()
    d.header_and_footer(
        4,
        total,
        "Cuerpo · Preguntas 3 y 4 del componente formativo",
        "Desarrollo sostenible y reconocimiento de los derechos de la naturaleza",
    )
    d.card_with_top_bar(
        28,
        90,
        430,
        405,
        accent=C_AMBER,
        title="3. Incidencia del desarrollo sostenible en la conservación del planeta",
        title_h=44,
        body="• Equilibrio tridimensional: Articula crecimiento económico justo, inclusión social (trabajo decente, salud, educación) y respeto por la capacidad de regeneración de los ecosistemas (Art. 80 C.P.).\n\n"
        "• Prevención sobre remediación: Sustituye el modelo extractivo lineal por economía circular, transición energética, producción limpia y uso eficiente del agua.\n\n"
        "• Impacto en el desarrollo humano: Garantiza medios de vida duraderos para campesinos y trabajadores sin agotar bosques, páramos ni fuentes hídricas.",
        body_size=10.5,
    )
    d.card_with_top_bar(
        476,
        90,
        456,
        245,
        accent=C_TEAL,
        title="4. ¿La naturaleza tiene derechos? ¿Cuáles y por qué?",
        title_h=38,
        body="• Sí, tiene derechos propios (enfoque biocéntrico): La naturaleza no es una simple mercancía ni objeto inerte; constituye un sujeto de derechos porque de su equilibrio depende toda forma de vida.\n\n"
        "• Derechos fundamentales de la naturaleza: Derecho a existir, mantener y regenerar sus ciclos vitales, conservar su estructura y funciones ecológicas, y ser restaurada integralmente cuando resulte degradada.",
        body_size=10.2,
    )
    d.rect(476, 350, 456, 145, fill=C_TEAL_BG, line_color=C_TEAL, line_w=1.4, radius=False)
    d.rect(476, 350, 6, 145, fill=C_TEAL)
    d.textbox(
        490,
        360,
        428,
        24,
        "Activismo judicial territorial en Colombia (jurisprudencia)",
        size=11.5,
        color=C_TEAL,
        bold=True,
        font="Merriweather",
        margins=(0, 0, 0, 0),
    )
    d.textbox(
        490,
        388,
        428,
        98,
        "• Sentencia T-622 de 2016 (Corte Constitucional): Reconoció al Río Atrato como sujeto de derechos bioculturales (protección, conservación, mantenimiento y restauración).\n"
        "• Sentencia STC4360 de 2018 (Corte Suprema): Reconoció a la Amazonía colombiana como sujeto de derechos frente a la deforestación.\n"
        "• Precedente clave aplicable a las cuencas y páramos del departamento del Cauca.",
        size=10.0,
        color=C_SLATE,
        line_spacing=1.22,
        margins=(0, 0, 0, 0),
    )

    # =========================================================================
    # DIAPOSITIVA 5: PREGUNTA 5 (EDUCACIÓN AMBIENTAL)
    # =========================================================================
    d.new_blank_slide()
    d.header_and_footer(
        5,
        total,
        "Cuerpo · Pregunta 5 del componente formativo",
        "Educación ambiental: ¿Por qué y para qué debe educarse la sociedad?",
    )
    d.card_with_top_bar(
        28,
        92,
        286,
        398,
        accent=C_BLUE,
        title="¿Por qué educarse?",
        body="• Cambio de mentalidad: Supera la visión utilitarista que ve los ríos, bosques y suelos como recursos ilimitados.\n\n"
        "• Conciencia de interdependencia: Permite comprender que cada hábito industrial, laboral o doméstico tiene huella hídrica y ecológica.\n\n"
        "• Prevención temprana: Resulta más eficaz formar ciudadanos conscientes que intentar reparar daños ambientales irreversibles.",
        body_size=10.5,
    )
    d.card_with_top_bar(
        337,
        92,
        286,
        398,
        accent=C_SENA,
        title="¿Para qué educarse?",
        body="• Ciudadanía ambiental activa: Capacita a comunidades y trabajadores para ejercer veeduría, derechos de petición y acciones populares (Ley 472/1998).\n\n"
        "• Producción y consumo responsable: Impulsa prácticas laborales seguras, manejo de residuos, agroecología y ahorro energético.\n\n"
        "• Gobernanza democrática: Promueve el cumplimiento del Acuerdo de Escazú (acceso a información y justicia ambiental).",
        body_size=10.5,
    )
    d.card_with_top_bar(
        646,
        92,
        286,
        398,
        accent=C_FOREST,
        bg=C_MINT,
        title="Aporte desde ADSO · SENA",
        body="• Software verde (Green IT): Diseñar aplicaciones eficientes que reduzcan consumo de cómputo y energía.\n\n"
        "• Ciencia y tecnología abierta: Desarrollar sistemas de monitoreo de calidad del agua y tableros comunitarios transparentes.\n\n"
        "• Trazabilidad ética: Integrar el cumplimiento ambiental y laboral en los requisitos de sistemas de información empresariales.",
        body_size=10.5,
    )

    # =========================================================================
    # DIAPOSITIVA 6: PREGUNTAS 6 Y 7 (SOLIDARIDAD Y CULTURA DE PAZ)
    # =========================================================================
    d.new_blank_slide()
    d.header_and_footer(
        6,
        total,
        "Cuerpo · Preguntas 6 y 7 del componente formativo",
        "Solidaridad, construcción de paz y cualidades para la cultura de paz",
    )
    d.card_with_top_bar(
        28,
        92,
        408,
        398,
        accent=C_GREEN,
        title="6. ¿Por qué ser solidario facilita la construcción de paz en un país?",
        title_h=46,
        body="• De la indiferencia a la corresponsabilidad: La solidaridad (Art. 95 C.P.) transforma los problemas del otro —pobreza, informalidad, desplazamiento o contaminación— en un compromiso colectivo.\n\n"
        "• Reduce las causas estructurales del conflicto: Ninguna paz es duradera cuando persisten el hambre, el trabajo indigno o el despojo territorial.\n\n"
        "• Fortalece el tejido social: Promueve redes de apoyo campesino, sindicalismo constructivo y cooperación comunitaria en regiones históricamente golpeadas como el Cauca.",
        body_size=10.4,
    )
    d.rect(456, 92, 476, 398, fill=C_WHITE, line_color=C_BORDER, line_w=1.0, radius=False)
    d.rect(456, 92, 476, 6, fill=C_DARK)
    d.textbox(
        472,
        106,
        444,
        36,
        "7. Cualidades observables de quien construye cultura de paz",
        size=12.5,
        color=C_DARK,
        bold=True,
        font="Merriweather",
        margins=(0, 0, 0, 0),
    )
    qualities = [
        ("1. Empatía y escucha activa", "Comprende el sufrimiento ajeno y dialoga sin estigmatización.", C_BLUE),
        ("2. Resolución pacífica", "Prioriza la mediación y la concertación frente a la violencia.", C_GREEN),
        ("3. Sentido de justicia", "Rechaza el abuso laboral, la discriminación y la corrupción.", C_AMBER),
        ("4. Respeto intercultural", "Valora saberes indígenas, afros, campesinos y urbanos.", C_TEAL),
        ("5. Responsabilidad ecológica", "Cuida el agua, la biodiversidad y los bienes comunes.", C_SENA),
        ("6. Participación cívica", "Defiende derechos mediante vías constitucionales legítimas.", C_DARK),
    ]
    for idx, (qt, qb, qc) in enumerate(qualities):
        ci = idx % 2
        ri = idx // 2
        qx = 472 + ci * 226
        qy = 152 + ri * 108
        d.rect(qx, qy, 214, 96, fill="#F8FAFC", line_color=qc, line_w=1.4, radius=False)
        d.rect(qx, qy, 6, 96, fill=qc)
        d.textbox(
            qx + 14,
            qy + 8,
            190,
            24,
            qt,
            size=10.0,
            color=qc,
            bold=True,
            margins=(0, 0, 0, 0),
            line_spacing=1.1,
        )
        d.textbox(
            qx + 14,
            qy + 34,
            190,
            56,
            qb,
            size=9.4,
            color=C_SLATE,
            margins=(0, 0, 0, 0),
            line_spacing=1.2,
        )

    # =========================================================================
    # DIAPOSITIVA 7: PROBLEMÁTICAS TERRITORIALES EN POPAYÁN Y EL CAUCA (TABLA)
    # =========================================================================
    d.new_blank_slide()
    d.header_and_footer(
        7,
        total,
        "Cuerpo · Punto 5 — Diagnóstico del entorno social y territorial",
        "Problemáticas observadas en Popayán y el departamento del Cauca",
    )
    d.textbox(
        28,
        82,
        904,
        30,
        "Articulación entre los derechos de tercera generación, el trabajo decente y la situación socioambiental del territorio:",
        size=10.8,
        color=C_SLATE,
        italic=True,
        margins=(0, 0, 0, 0),
    )

    # Tabla nativa DeckCraft (5 filas x 4 cols)
    d.cmd("insert.table", {"rows": 5, "cols": 4, "rect": [28, 116, 904, 382]})
    d.cmd("table.style", {"style": "none"})
    d.cmd("table.borders", {"which": "all", "color": C_BORDER, "width": 0.9})
    col_widths = [185, 255, 232, 232]
    for c_i, cw in enumerate(col_widths):
        d.cmd("table.columnWidth", {"col": c_i, "width": cw})

    table_data = [
        [
            "Ámbito / Problema territorial",
            "Evidencia en Popayán y el Cauca",
            "Derechos vulnerados (3.ª Gen. y Trabajo)",
            "Impacto en desarrollo humano",
        ],
        [
            "1. Precarización laboral y OPS encubiertas",
            "Jornadas de 10-12 h en servicios, agroindustria y tecnología sin EPS, ARL ni prestaciones.",
            "Trabajo decente (Art. 25/53 C.P.), primacía de la realidad y seguridad social.",
            "Inestabilidad económica familiar, accidentes sin cobertura y estrés crónico.",
        ],
        [
            "2. Contaminación hídrica y vertimientos",
            "Descargas sin planta de tratamiento sobre microcuencas tributarias (Palacé / alto Cauca).",
            "Medio ambiente sano (Art. 79), derechos de la naturaleza y agua limpia.",
            "Enfermedades gastrointestinales, mortandad de fauna y pérdida de acueductos.",
        ],
        [
            "3. Seguridad alimentaria y brecha tecnológica",
            "Pérdida de cultivos de pan coger y escaso acceso a datos ambientales y conectividad rural.",
            "Seguridad alimentaria, autodeterminación y uso ético de ciencia y tecnología.",
            "Desplazamiento rural, encarecimiento de alimentos y exclusión digital.",
        ],
        [
            "4. Debilidad de participación y conflictividad",
            "Presiones contra veedurías comunitarias y baja organización sindical en empresas privadas.",
            "Libertad de asociación (Art. 39), participación ciudadana y derecho a la paz.",
            "Desconfianza institucional y escalamiento evitable de conflictos sociales.",
        ],
    ]

    for r_i, row in enumerate(table_data):
        for c_i, val in enumerate(row):
            d.cmd("text.set", {"cell": [r_i, c_i], "text": val})
            if r_i == 0:
                d.cmd("table.cellFill", {"cells": [[r_i, c_i]], "color": C_FOREST})
                d.cmd("table.cellAlign", {"cells": [[r_i, c_i]], "anchor": "middle", "align": "left"})
                d.cmd("table.cellMargins", {"cells": [[r_i, c_i]], "left": 8, "right": 8, "top": 6, "bottom": 6})
                d.cmd("text.edit", {"cell": [r_i, c_i]})
                d.cmd("text.selectAll")
                d.cmd("format.font", {"family": "Open Sans"})
                d.cmd("format.size", {"size": 10.2})
                d.cmd("format.bold", {"on": True})
                d.cmd("format.color", {"color": C_WHITE})
                d.cmd("text.exit")
            else:
                bg_c = C_WHITE if r_i % 2 == 1 else "#F1F5F9"
                d.cmd("table.cellFill", {"cells": [[r_i, c_i]], "color": bg_c})
                d.cmd("table.cellAlign", {"cells": [[r_i, c_i]], "anchor": "middle", "align": "left"})
                d.cmd("table.cellMargins", {"cells": [[r_i, c_i]], "left": 8, "right": 8, "top": 6, "bottom": 6})
                d.cmd("text.edit", {"cell": [r_i, c_i]})
                d.cmd("text.selectAll")
                d.cmd("format.font", {"family": "Open Sans"})
                d.cmd("format.size", {"size": 9.8})
                d.cmd("format.bold", {"on": c_i == 0})
                d.cmd("format.color", {"color": C_DARK if c_i == 0 else C_SLATE})
                d.cmd("text.exit")

    # =========================================================================
    # DIAPOSITIVA 8: SOLUCIONES PROPUESTAS Y GRÁFICA DE IMPACTO
    # =========================================================================
    d.new_blank_slide()
    d.header_and_footer(
        8,
        total,
        "Cuerpo · Punto 5 — Propuestas de solución territorial",
        "Acciones efectivas de defensa del trabajo, los pueblos y la naturaleza",
    )
    # Panel izquierdo con gráfico nativo DeckCraft
    d.rect(28, 90, 415, 405, fill=C_WHITE, line_color=C_BORDER, line_w=1.0, radius=False)
    d.rect(28, 90, 415, 6, fill=C_SENA)
    d.textbox(
        42,
        104,
        388,
        34,
        "Prioridad de impacto en Desarrollo Humano (0–100)",
        size=11.5,
        color=C_DARK,
        bold=True,
        font="Merriweather",
        margins=(0, 0, 0, 0),
    )
    d.cmd(
        "insert.chart",
        {
            "type": "column",
            "rect": [40, 140, 392, 290],
            "categories": [
                "Empleo\nformal",
                "Agua\nlimpia",
                "Alimento\nlocal",
                "TIC\nabierta",
                "Diálogo\ny paz",
            ],
            "series": [{"name": "Impacto (%)", "values": [95, 92, 88, 84, 90]}],
        },
    )
    d.cmd("chart.options", {"title": "Impacto esperado (%)", "legend": None, "dataLabels": True, "gridlines": True})
    d.textbox(
        42,
        438,
        388,
        46,
        "Las cinco líneas articulan medidas jurídicas inmediatas con herramientas tecnológicas y participación comunitaria en Popayán.",
        size=9.5,
        color=C_MUTED,
        italic=True,
        margins=(0, 0, 0, 0),
        line_spacing=1.2,
    )

    # Panel derecho: 5 soluciones apiladas
    solutions = [
        (
            "1. Formalización e inspección laboral (MinTrabajo Cauca)",
            "Sustituir OPS encubiertas por contratos laborales reales, EPS/ARL y jornada de 42 h (Ley 2101/2021 y Ley 2466/2025).",
            C_BLUE,
        ),
        (
            "2. Acción Popular y control CRC (Art. 88 C.P. / Ley 472)",
            "Exigir PTAR certificada, suspensión cautelar de vertimientos y restauración de quebradas veredales.",
            C_GREEN,
        ),
        (
            "3. Soberanía alimentaria y economía campesina",
            "Huertas agroecológicas protegidas, riego limpio y compras públicas locales para familias rurales.",
            C_AMBER,
        ),
        (
            "4. Ciencia abierta y tecnología cívica (Acuerdo de Escazú)",
            "Publicar mediciones hídricas en tiempo real y formar talento SENA para monitoreo ambiental comunitario.",
            C_TEAL,
        ),
        (
            "5. Mesas de diálogo, sindicalismo y educación ambiental",
            "Fortalecer veedurías ciudadanas, Personería y Defensoría del Pueblo para prevenir conflictos territoriales.",
            C_FOREST,
        ),
    ]
    for idx, (st, sb, sc) in enumerate(solutions):
        sy = 90 + idx * 82
        d.rect(458, sy, 474, 73, fill=C_WHITE, line_color=C_BORDER, line_w=1.0, radius=False)
        d.rect(458, sy, 8, 73, fill=sc)
        d.textbox(
            474,
            sy + 6,
            446,
            22,
            st,
            size=10.6,
            color=C_DARK,
            bold=True,
            margins=(0, 0, 0, 0),
            line_spacing=1.05,
        )
        d.textbox(
            474,
            sy + 28,
            446,
            40,
            sb,
            size=9.6,
            color=C_SLATE,
            margins=(0, 0, 0, 0),
            line_spacing=1.18,
        )

    # =========================================================================
    # DIAPOSITIVA 9: CONCLUSIONES
    # =========================================================================
    d.new_blank_slide()
    d.header_and_footer(
        9,
        total,
        "Cierre · Síntesis reflexiva y compromiso ciudadano",
        "Conclusiones: ciudadanía laboral, pueblos y sostenibilidad",
    )
    conclusions = [
        (
            "01",
            "Derechos inseparables",
            "El ambiente sano, los derechos de los pueblos y el trabajo decente forman una unidad indivisible: no hay bienestar humano sobre ecosistemas destruidos ni progreso sostenible con precarización laboral.",
            C_SENA,
        ),
        (
            "02",
            "Naturaleza como sujeto de protección",
            "El activismo judicial colombiano y la sabiduría ancestral del Jefe Seattle demuestran que reconocer derechos propios a los ríos, bosques y páramos es vital para garantizar el agua y la seguridad alimentaria.",
            C_TEAL,
        ),
        (
            "03",
            "Solidaridad, educación y rol del SENA",
            "La educación ambiental, la solidaridad activa y el uso ético de la tecnología desde nuestra formación en ADSO permiten pasar de la denuncia a soluciones verificables que construyen paz en Popayán y el Cauca.",
            C_BLUE,
        ),
    ]
    for idx, (num, ctitle, cbody, ccol) in enumerate(conclusions):
        cx = 28 + idx * 308
        d.rect(cx, 100, 288, 345, fill=C_WHITE, line_color=C_BORDER, line_w=1.1, radius=False)
        d.rect(cx, 100, 288, 7, fill=ccol)
        d.pill(cx + 18, 122, 54, 34, num, fill=ccol, size=14)
        d.textbox(
            cx + 18,
            168,
            252,
            42,
            ctitle,
            size=13.5,
            color=C_DARK,
            bold=True,
            font="Merriweather",
            margins=(0, 0, 0, 0),
            line_spacing=1.15,
        )
        d.textbox(
            cx + 18,
            218,
            252,
            210,
            cbody,
            size=10.8,
            color=C_SLATE,
            margins=(0, 0, 0, 0),
            line_spacing=1.28,
        )
    d.rect(28, 458, 904, 42, fill=C_MINT, line_color=C_GREEN, line_w=1.2, radius=False)
    d.textbox(
        44,
        461,
        872,
        36,
        "Compromiso de ciudadanía laboral: ejercer y defender los derechos fundamentales mediante diálogo, tecnología transparente y vías constitucionales.",
        size=10.8,
        color=C_FOREST,
        bold=True,
        align="center",
        anchor="middle",
        margins=(0, 0, 0, 0),
    )

    # =========================================================================
    # DIAPOSITIVA 10: REFERENTES BIBLIOGRÁFICOS
    # =========================================================================
    d.new_blank_slide()
    d.header_and_footer(
        10,
        total,
        "Cierre · Fuentes normativas, jurisprudenciales y académicas",
        "Referentes bibliográficos",
    )
    d.rect(28, 92, 904, 402, fill=C_WHITE, line_color=C_BORDER, line_w=1.1, radius=False)
    d.rect(28, 92, 10, 402, fill=C_SENA)
    refs_text = (
        "• Asamblea Nacional Constituyente. (1991). Constitución Política de Colombia (Artículos 1, 13, 22, 23, 25, 39, 53, 79, 80, 86, 88, 93 y 95). Bogotá D.C.\n\n"
        "• Congreso de la República de Colombia. (1998). Ley 472 de 1998, por la cual se desarrolla el artículo 88 de la Constitución Política sobre acciones populares y de grupo.\n\n"
        "• Congreso de la República de Colombia. (2021 / 2025). Ley 2101 de 2021 (jornada máxima de 42 horas) y Ley 2466 de 2025 (Reforma Laboral).\n\n"
        "• Congreso de la República de Colombia. (2022). Ley 2273 de 2022 — Aprobación del Acuerdo de Escazú sobre acceso a la información, participación y justicia ambiental.\n\n"
        "• Corte Constitucional de Colombia. (2016). Sentencia T-622 de 2016 — Reconocimiento del Río Atrato como sujeto de derechos bioculturales.\n\n"
        "• Corte Suprema de Justicia. (2018). Sentencia STC4360 de 2018 — Amazonía colombiana como sujeto de derechos.\n\n"
        "• Jefe Seattle (Sealth). (1854). Carta de un jefe piel roja al presidente de los Estados Unidos. Recurso audiovisual SENA.\n\n"
        "• Organización Internacional del Trabajo (OIT). (1998 / 2022). Declaración relativa a los principios y derechos fundamentales en el trabajo.\n\n"
        "• Servicio Nacional de Aprendizaje (SENA). (2024). Guía de aprendizaje 11 y componente formativo: Derechos de los pueblos, solidaridad y activismo judicial territorial."
    )
    d.textbox(
        52,
        108,
        864,
        372,
        refs_text,
        size=10.3,
        color=C_SLATE,
        margins=(0, 0, 0, 0),
        line_spacing=1.18,
    )

    return d.lines


def write_markdown_summary() -> None:
    md = """# PRESENTACIÓN — DERECHOS DE LOS PUEBLOS, SOLIDARIDAD Y CIUDADANÍA LABORAL
**Evidencia:** GA11-210201501-AA4-EV02 | **Aprendiz:** Karen Yuliana Campo | **Ficha:** 3186681 | **SENA CTPI Popayán**

## Estructura de la presentación (10 diapositivas generadas con DeckCraft)
1. **Título:** Derechos de los Pueblos, Solidaridad y Ciudadanía Laboral (Popayán, Cauca).
2. **Introducción:** Origen de los derechos de tercera generación (1980), Carta del Jefe Seattle y catálogo de solidaridad.
3. **Cuerpo (P1 y P2):** Interacción del ambiente sano con derechos individuales/sociales y necesidad de una visión integral de DD. HH.
4. **Cuerpo (P3 y P4):** Incidencia del desarrollo sostenible y derechos propios de la naturaleza (T-622/2016 Río Atrato, STC4360/2018 Amazonía).
5. **Cuerpo (P5):** Por qué y para qué de la educación ambiental, y aporte ético desde ADSO SENA.
6. **Cuerpo (P6 y P7):** Papel de la solidaridad en la paz y seis cualidades observables de la cultura de paz.
7. **Cuerpo (Diagnóstico territorial):** Problemáticas de Popayán y el Cauca (OPS, vertimientos hídricos, seguridad alimentaria, participación).
8. **Cuerpo (Soluciones propuestas):** Gráfica de impacto y cinco líneas de acción territorial (MinTrabajo, Acción Popular CRC, agroecología, datos abiertos Escazú, diálogo social).
9. **Conclusiones:** Unidad de ambiente, derechos de los pueblos y trabajo decente; compromiso desde SENA ADSO.
10. **Referentes bibliográficos:** Constitución de 1991, Leyes 472/1998, 2101/2021, 2273/2022 y 2466/2025, sentencias T-622/2016 y STC4360/2018, Jefe Seattle, OIT y Guía 11 SENA.
"""
    MD_OUT.write_text(md, encoding="utf-8")


def main():
    lines = build_deck()
    CMDS_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_markdown_summary()

    # Ejecutar DeckCraft CLI para guardar .deckcraft y exportar .pdf
    subprocess.run(
        [
            "deckcraft-cli",
            "run",
            "--cmd-file",
            str(CMDS_OUT),
            "--save",
            str(DECKCRAFT_OUT),
            "--export",
            str(PDF_OUT),
        ],
        check=True,
    )

    # Exportar a .pptx estándar con DeckCraft
    subprocess.run(
        ["deckcraft-cli", "convert", str(DECKCRAFT_OUT), str(PPTX_OUT)],
        check=True,
    )

    # Renderizar todas las diapositivas en PNG HD para inspección visual
    for old in SLIDES_DIR.glob("*.png"):
        old.unlink()
    subprocess.run(
        ["deckcraft-cli", "render", str(DECKCRAFT_OUT), "--all", "--scale", "2", str(SLIDES_DIR)],
        check=True,
    )

    # Archivo enlace_repositorio.txt
    LINK_OUT.write_text(
        f"Evidencia: GA11-210201501-AA4-EV02 — Presentación (DeckCraft)\n"
        f"Aprendiz: Karen Yuliana Campo | Ficha: 3186681 | SENA CTPI Popayán, Cauca\n"
        f"Repositorio GitHub:\n{REPO_URL}\n"
        f"Carpeta local de entrega:\n{ENTREGA_DIR}\n",
        encoding="utf-8",
    )

    # Empaquetado ZIP para Zajuna
    files_to_zip = [
        (PPTX_OUT, PPTX_OUT.name),
        (PDF_OUT, PDF_OUT.name),
        (DECKCRAFT_OUT, DECKCRAFT_OUT.name),
        (MD_OUT, MD_OUT.name),
        (LINK_OUT, LINK_OUT.name),
    ]
    with zipfile.ZipFile(ZIP_OUT, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arcname in files_to_zip:
            zf.write(src, arcname=arcname)

    ENTREGA_DIR.mkdir(parents=True, exist_ok=True)
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    for fpath in [PPTX_OUT, PDF_OUT, DECKCRAFT_OUT, MD_OUT, LINK_OUT, ZIP_OUT]:
        shutil.copy2(fpath, ENTREGA_DIR / fpath.name)
        shutil.copy2(fpath, ARTIFACT_DIR / fpath.name)

    print("OK:", PPTX_OUT, PDF_OUT, DECKCRAFT_OUT, ZIP_OUT)


if __name__ == "__main__":
    main()
