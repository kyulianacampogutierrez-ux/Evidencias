#!/usr/bin/env python3
# ==============================================================================
# COMPILADOR DEL DOCUMENTO DE AJUSTES EN LOS PROCESOS DE DESARROLLO
# Evidencia: GA11-220501098-AA3-EV01
# Fuente única: docs/AJUSTES_PROCESOS_DESARROLLO_SOFTWARE.md
# Salidas: PDF institucional (Chrome headless) + DOCX editable con imágenes
#          embebidas (python-docx) + paquete ZIP de Zajuna + distribución.
# ==============================================================================

import os
import re
import shutil
import subprocess
import zipfile

import markdown
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DOCS_DIR = os.path.join(BASE_DIR, 'docs')
ASSETS_DIR = os.path.join(BASE_DIR, 'assets')
MD_PATH = os.path.join(DOCS_DIR, 'AJUSTES_PROCESOS_DESARROLLO_SOFTWARE.md')
NOMBRE_BASE = 'GA11-220501098-AA3-EV01_Ajustes_Procesos_Desarrollo_Software'
PDF_OUT = os.path.join(DOCS_DIR, NOMBRE_BASE + '.pdf')
DOCX_OUT = os.path.join(DOCS_DIR, NOMBRE_BASE + '.docx')
ZIP_NAME = 'KARENCAMPO_AA3_EV01_GUIA11.zip'
ENTREGA_DIR = '/home/danilo/Escritorio/Karen/SENA/ENTREGA_ZAJUNA_GA11-220501098-AA3-EV01'
ARTIFACT_DIR = '/home/danilo/.gemini/antigravity/brain/abb27f79-dee2-489b-8c72-e5eac1b56603'
REPO_URL = ('https://github.com/kyulianacampogutierrez-ux/Evidencias/tree/main/'
            'PET-066_GA11-220501098-AA3-EV01_Ajustes_Procesos_Desarrollo_Software')

VERDE = '16A34A'
VERDE_TEXTO = '14532D'
AZUL_OSCURO = '0F172A'

CSS = """
@page {
  size: letter;
  margin: 1.9cm 1.8cm 1.7cm 1.8cm;
  @bottom-left {
    content: "GA11-220501098-AA3-EV01 | SENA CTPI Popayan | Karen Yuliana Campo";
    font-family: 'Segoe UI', Arial, sans-serif; font-size: 7.5pt; color: #64748b;
  }
  @bottom-right {
    content: "Pag. " counter(page) " de " counter(pages);
    font-family: 'Segoe UI', Arial, sans-serif; font-size: 7.5pt; color: #64748b;
  }
}
* { box-sizing: border-box; }
body {
  font-family: 'Segoe UI', Arial, sans-serif;
  font-size: 9.4pt; line-height: 1.5; color: #1e293b;
  text-align: justify; hyphens: auto;
}
h1 {
  font-size: 16.5pt; color: #0f172a; text-align: center;
  border-bottom: 3px solid #16a34a; padding-bottom: 8px;
  margin: 6px 0 8px 0; line-height: 1.25;
}
h2 {
  font-size: 12.5pt; color: #0f172a; margin: 20px 0 9px 0;
  border-left: 5px solid #16a34a; padding-left: 10px;
  page-break-after: avoid;
}
h3 {
  font-size: 10.6pt; color: #14532d; margin: 15px 0 7px 0;
  page-break-after: avoid;
}
h4 { font-size: 9.8pt; color: #14532d; margin: 12px 0 6px 0; }
p { margin: 6px 0; }
ul, ol { margin: 7px 0; padding-left: 20px; }
li { margin: 3px 0; }
strong { color: #0f172a; }
code {
  font-family: 'DejaVu Sans Mono', Consolas, monospace;
  font-size: 8.4pt; background: #f1f5f9; color: #b91c1c;
  padding: 1px 4px; border-radius: 3px;
}
pre {
  background: #0f172a; color: #e2e8f0; border-radius: 6px;
  padding: 9px 11px; font-size: 8pt; line-height: 1.38;
  white-space: pre-wrap; page-break-inside: avoid; margin: 8px 0;
}
pre code { background: none; color: #e2e8f0; padding: 0; font-size: 8pt; }
table {
  width: 100%; border-collapse: collapse; margin: 9px 0;
  font-size: 8.2pt;
}
thead { display: table-header-group; }
tr { page-break-inside: avoid; page-break-after: auto; }
th {
  background: #16a34a; color: #ffffff; font-weight: 700;
  padding: 6px 7px; border: 1px solid #15803d; text-align: left;
}
td { padding: 5px 7px; border: 1px solid #cbd5e1; vertical-align: top; }
tbody tr:nth-child(even) { background: #f8fafc; }
img { width: 100%; max-width: 100%; display: block; margin: 10px auto 3px auto;
      page-break-inside: avoid; }
p:has(> img) { text-align: center; page-break-inside: avoid; }
hr { border: 0; border-top: 1px solid #cbd5e1; margin: 14px 0; }

/* ---------------------------------------------------------------- PORTADA */
.portada { page-break-after: always; }
.portada hr { display: none; }
.portada h1:nth-of-type(1) {
  font-size: 12.2pt; letter-spacing: .10em; text-align: center; color: #14532d;
  border: 0; padding: 26px 0 0 0; margin: 0; line-height: 1.3;
}
.portada h2:nth-of-type(1) {
  font-size: 9.2pt; text-align: center; color: #475569; font-weight: 600;
  border: 0; padding: 0; margin: 6px 0 0 0;
}
.portada h3:nth-of-type(1) {
  font-size: 9.2pt; text-align: center; color: #475569; font-weight: 600;
  margin: 2px 0 0 0;
}
.portada h1:nth-of-type(2) {
  font-size: 22pt; text-align: center; color: #0f172a; letter-spacing: -.01em;
  border: 0; border-top: 3px solid #16a34a; border-bottom: 3px solid #16a34a;
  padding: 22px 10px; margin: 118px 0 0 0; line-height: 1.18;
}
.portada h2:nth-of-type(2) {
  font-size: 11.4pt; text-align: center; color: #334155; font-weight: 500;
  border: 0; border-left: 0; padding: 0; margin: 16px 0 0 0; font-style: italic;
}
.portada table {
  margin: 76px 0 0 0; font-size: 8.6pt; border: 0;
  border-top: 1px solid #cbd5e1; border-bottom: 1px solid #cbd5e1;
}
.portada thead { display: none; }
.portada tbody tr:nth-child(even) { background: transparent; }
.portada td { border: 0; border-bottom: 1px solid #e2e8f0; padding: 6px 8px; }
.portada tr:last-child td { border-bottom: 0; }
.portada td:first-child {
  width: 27%; color: #14532d; font-weight: 700; text-transform: uppercase;
  font-size: 7.6pt; letter-spacing: .05em; text-align: right; padding-right: 12px;
}
.portada td:last-child { color: #1e293b; text-align: left; }
.portada p { text-align: center; font-size: 7.9pt; color: #64748b; font-style: italic;
  margin: 34px 30px 0 30px; line-height: 1.55; }
.portada + h2 { margin-top: 0; }

/* ----------------------------------------------------------------- FIRMAS */
.firmas { margin-top: 14px; page-break-inside: avoid; }
.firmas-titulo {
  text-align: center; font-size: 9pt; font-weight: 700; color: #14532d;
  text-transform: uppercase; letter-spacing: .09em;
  border-top: 2px solid #16a34a; border-bottom: 2px solid #16a34a;
  padding: 6px 0; margin-bottom: 30px;
}
.firmas-tabla { width: 100%; border: 0; margin: 0; }
.firmas-tabla td {
  border: 0; width: 50%; text-align: center; padding: 0 16px; vertical-align: top;
}
.firma-linea { border-top: 1px solid #334155; margin: 0 6px 7px 6px; }
.firma-nombre { font-size: 9pt; font-weight: 700; color: #0f172a; letter-spacing: .04em; }
.firma-rol { font-size: 8pt; color: #475569; line-height: 1.45; }
.firmas-lugar {
  text-align: center; font-size: 8.2pt; color: #475569;
  margin-top: 28px; font-style: italic;
}
"""


# ----------------------------------------------------------------------- PDF
def generar_pdf(md_texto):
    html_cuerpo = markdown.markdown(
        md_texto,
        extensions=['tables', 'fenced_code', 'sane_lists', 'attr_list'],
    )
    partes = html_cuerpo.split('<hr />')
    if len(partes) >= 3:
        portada = '<hr />'.join(partes[:2])
        resto = '<hr />'.join(partes[2:])
        html_cuerpo = f'<div class="portada">{portada}</div>{resto}'

    html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<base href="file://{BASE_DIR}/">
<title>Ajustes en los Procesos de Desarrollo de Software | Karen Campo</title>
<style>{CSS}</style></head>
<body>{html_cuerpo}</body></html>"""

    html_tmp = os.path.join(DOCS_DIR, '_informe_experiencias.html')
    with open(html_tmp, 'w', encoding='utf-8') as f:
        f.write(html)

    subprocess.run([
        'google-chrome', '--headless', '--disable-gpu', '--no-sandbox',
        '--no-pdf-header-footer', '--virtual-time-budget=15000',
        f'--print-to-pdf={PDF_OUT}', f'file://{html_tmp}',
    ], check=True, capture_output=True)
    os.remove(html_tmp)
    print(f'[OK] PDF generado: {PDF_OUT} ({os.path.getsize(PDF_OUT) / 1024:.1f} KB)')


# ---------------------------------------------------------------------- DOCX
def _sombra_celda(celda, color_hex):
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), color_hex)
    celda._tc.get_or_add_tcPr().append(shd)


def _borde_izquierdo(parrafo, color=VERDE, tamano='18'):
    pPr = parrafo._p.get_or_add_pPr()
    bordes = OxmlElement('w:pBdr')
    izq = OxmlElement('w:left')
    izq.set(qn('w:val'), 'single')
    izq.set(qn('w:sz'), tamano)
    izq.set(qn('w:space'), '6')
    izq.set(qn('w:color'), color)
    bordes.append(izq)
    pPr.append(bordes)


def _agregar_inline(parrafo, texto):
    """Interpreta **negrita**, *cursiva* y `codigo` en un párrafo."""
    patron = re.compile(r'(\*\*.+?\*\*|`[^`]+?`|\*[^*]+?\*)')
    for trozo in patron.split(texto):
        if not trozo:
            continue
        if trozo.startswith('**') and trozo.endswith('**') and len(trozo) > 4:
            run = parrafo.add_run(trozo[2:-2])
            run.bold = True
            run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        elif trozo.startswith('`') and trozo.endswith('`') and len(trozo) > 2:
            run = parrafo.add_run(trozo[1:-1])
            run.font.name = 'Consolas'
            run.font.size = Pt(8.6)
            run.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)
        elif trozo.startswith('*') and trozo.endswith('*') and len(trozo) > 2:
            run = parrafo.add_run(trozo[1:-1])
            run.italic = True
        else:
            parrafo.add_run(trozo)


def _tabla_md(doc, filas):
    encabezado = [c.strip() for c in filas[0].strip().strip('|').split('|')]
    tabla = doc.add_table(rows=1, cols=len(encabezado))
    tabla.style = 'Table Grid'
    tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, titulo in enumerate(encabezado):
        celda = tabla.rows[0].cells[i]
        _sombra_celda(celda, VERDE)
        celda.text = ''
        run = celda.paragraphs[0].add_run(titulo.replace('**', ''))
        run.bold = True
        run.font.size = Pt(7.8)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for fila in filas[2:]:
        valores = [c.strip() for c in fila.strip().strip('|').split('|')]
        if not valores:
            continue
        celdas = tabla.add_row().cells
        for i, valor in enumerate(valores[:len(encabezado)]):
            celdas[i].text = ''
            parrafo = celdas[i].paragraphs[0]
            parrafo.paragraph_format.space_after = Pt(0)
            _agregar_inline(parrafo, valor)
            for run in parrafo.runs:
                run.font.size = Pt(7.8)
    _anchos_proporcionales(tabla, filas, len(encabezado))
    _filas_sin_corte(tabla)
    doc.add_paragraph()


def _filas_sin_corte(tabla):
    """Evita que una fila se parta entre dos paginas y repite el encabezado."""
    for indice, fila in enumerate(tabla.rows):
        trPr = fila._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        if indice == 0:
            trPr.append(OxmlElement('w:tblHeader'))


def _anchos_proporcionales(tabla, filas, ncols, total_cm=16.6, minimo_cm=1.5):
    """Reparte el ancho de la tabla segun el volumen de texto de cada columna."""
    largos = []
    for i in range(ncols):
        mayor = len(filas[0].strip().strip('|').split('|')[i])
        for fila in filas[2:]:
            celdas_txt = fila.strip().strip('|').split('|')
            if i < len(celdas_txt):
                mayor = max(mayor, len(celdas_txt[i]))
        largos.append(min(mayor, 60) ** 0.75)
    suma = sum(largos) or 1
    anchos = [max(minimo_cm, total_cm * l / suma) for l in largos]
    factor = total_cm / sum(anchos)
    anchos = [a * factor for a in anchos]
    tabla.autofit = False
    tblPr = tabla._tbl.tblPr
    layout = OxmlElement('w:tblLayout')
    layout.set(qn('w:type'), 'fixed')
    tblPr.append(layout)
    for grid_col, ancho in zip(tabla._tbl.findall(qn('w:tblGrid'))[0], anchos):
        grid_col.set(qn('w:w'), str(int(round(ancho * 567))))
    for col, ancho in zip(tabla.columns, anchos):
        for celda in col.cells:
            celda.width = Cm(round(ancho, 2))


def _firmas_docx(doc):
    """Bloque de firmas maquetado en dos columnas."""
    titulo = doc.add_paragraph()
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    titulo.paragraph_format.space_before = Pt(22)
    titulo.paragraph_format.space_after = Pt(34)
    run = titulo.add_run('CONSTANCIA DE SOCIALIZACIÓN Y APROBACIÓN TÉCNICA')
    run.bold = True
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(0x14, 0x53, 0x2D)
    _borde_titulo(titulo)

    tabla = doc.add_table(rows=2, cols=2)
    tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
    firmantes = [
        ('KAREN YULIANA CAMPO', ['Aprendiz Tecnóloga en ADSO — Ficha 3186681',
                                 'Líder de Desarrollo y Aseguramiento QA']),
        ('DON GIUSEPPE ROSSI', ['Representante Legal / Gerente',
                                'Pizzería Gourmet Bella Italia Popayán']),
    ]
    for col, (nombre, roles) in enumerate(firmantes):
        linea = tabla.rows[0].cells[col].paragraphs[0]
        linea.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _borde_superior(linea)
        nom = tabla.rows[1].cells[col].paragraphs[0]
        nom.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = nom.add_run(nombre)
        r.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        for rol in roles:
            rp = tabla.rows[1].cells[col].add_paragraph()
            rp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            rp.paragraph_format.space_after = Pt(0)
            rr = rp.add_run(rol)
            rr.font.size = Pt(8)
            rr.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    lugar = doc.add_paragraph()
    lugar.alignment = WD_ALIGN_PARAGRAPH.CENTER
    lugar.paragraph_format.space_before = Pt(26)
    rl = lugar.add_run('Popayán, Cauca — 27 de noviembre de 2026')
    rl.italic = True
    rl.font.size = Pt(8.2)
    rl.font.color.rgb = RGBColor(0x47, 0x55, 0x69)


def _borde_superior(parrafo, color='334155'):
    pPr = parrafo._p.get_or_add_pPr()
    bordes = OxmlElement('w:pBdr')
    borde = OxmlElement('w:top')
    borde.set(qn('w:val'), 'single')
    borde.set(qn('w:sz'), '8')
    borde.set(qn('w:space'), '1')
    borde.set(qn('w:color'), color)
    bordes.append(borde)
    pPr.append(bordes)


def _borde_titulo(parrafo, color=VERDE):
    """Reglas verde superior e inferior para el bloque de título de la portada."""
    pPr = parrafo._p.get_or_add_pPr()
    bordes = OxmlElement('w:pBdr')
    for lado in ('top', 'bottom'):
        borde = OxmlElement(f'w:{lado}')
        borde.set(qn('w:val'), 'single')
        borde.set(qn('w:sz'), '18')
        borde.set(qn('w:space'), '10')
        borde.set(qn('w:color'), color)
        bordes.append(borde)
    pPr.append(bordes)


def _portada_docx(doc, lineas_portada):
    """Maqueta la portada institucional en una página independiente."""
    from docx.enum.text import WD_BREAK
    inst, titulo, datos, nota = [], [], [], []
    etapa = 'inst'
    for cruda in lineas_portada:
        t = cruda.strip()
        if not t or t == '---':
            continue
        if t.startswith('|'):
            datos.append(t)
            continue
        if t.startswith('# ') and not titulo:
            inst.append(('h1', t[2:].strip()))
        elif t.startswith('## ') and not titulo:
            inst.append(('h2', t[3:].strip()))
        elif t.startswith('### ') and not titulo:
            inst.append(('h3', t[4:].strip()))
        elif t.startswith('# '):
            titulo.append(t[2:].strip())
            etapa = 'datos'
        elif t.startswith('## '):
            titulo.append(t[3:].strip())
        elif t.startswith('*') and t.endswith('*') and etapa == 'nota':
            nota.append(t.strip('*').strip())
        elif t.startswith('*') and t.endswith('*'):
            nota.append(t.strip('*').strip())
            etapa = 'nota'
    for nivel, texto in inst:
        parrafo = doc.add_paragraph()
        parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        parrafo.paragraph_format.space_after = Pt(1)
        run = parrafo.add_run(texto)
        run.bold = nivel == 'h1'
        run.font.size = Pt(12.5 if nivel == 'h1' else 9.2)
        run.font.color.rgb = RGBColor(0x14, 0x53, 0x2D) if nivel == 'h1' else RGBColor(0x47, 0x55, 0x69)
        if nivel == 'h1':
            run.font.all_caps = True

    for idx, texto in enumerate(titulo):
        parrafo = doc.add_paragraph()
        parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        parrafo.paragraph_format.space_before = Pt(14 if idx else 132)
        parrafo.paragraph_format.space_after = Pt(4)
        run = parrafo.add_run(texto)
        run.bold = idx == 0
        run.font.size = Pt(21 if idx == 0 else 11.5)
        run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A) if idx == 0 else RGBColor(0x33, 0x41, 0x55)
        if idx == 1:
            run.italic = True
        if idx == 0:
            _borde_titulo(parrafo)

    for _ in range(5):
        hueco = doc.add_paragraph()
        hueco.paragraph_format.space_after = Pt(0)
        hueco.paragraph_format.line_spacing = 1.0

    if datos:
        filas = [f for f in datos if not re.match(r'^\|[\s:|-]+\|$', f)]
        tabla = doc.add_table(rows=0, cols=2)
        tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
        tabla.autofit = False
        layout = OxmlElement('w:tblLayout')
        layout.set(qn('w:type'), 'fixed')
        tabla._tbl.tblPr.append(layout)
        for grid_col, ancho_cm in zip(tabla._tbl.findall(qn('w:tblGrid'))[0], (4.6, 12.2)):
            grid_col.set(qn('w:w'), str(int(ancho_cm * 567)))
        for fila in filas[1:]:
            valores = [c.strip() for c in fila.strip().strip('|').split('|')]
            if len(valores) < 2:
                continue
            celdas = tabla.add_row().cells
            celdas[0].width = Cm(4.6)
            celdas[1].width = Cm(12.2)
            p0 = celdas[0].paragraphs[0]
            p0.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            r0 = p0.add_run(valores[0].replace('**', '').upper())
            r0.bold = True
            r0.font.size = Pt(7.8)
            r0.font.color.rgb = RGBColor(0x14, 0x53, 0x2D)
            p1 = celdas[1].paragraphs[0]
            _agregar_inline(p1, valores[1])
            for run in p1.runs:
                run.font.size = Pt(8.6)

    for texto in nota:
        parrafo = doc.add_paragraph()
        parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        parrafo.paragraph_format.space_before = Pt(26)
        parrafo.paragraph_format.left_indent = Cm(1.6)
        parrafo.paragraph_format.right_indent = Cm(1.6)
        run = parrafo.add_run(texto)
        run.italic = True
        run.font.size = Pt(7.9)
        run.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def generar_docx(md_texto):
    doc = Document()
    seccion = doc.sections[0]
    seccion.page_width = Cm(21.59)
    seccion.page_height = Cm(27.94)
    seccion.left_margin = Cm(2.0)
    seccion.right_margin = Cm(2.0)
    seccion.top_margin = Cm(2.0)
    seccion.bottom_margin = Cm(1.8)

    estilo = doc.styles['Normal']
    estilo.font.name = 'Segoe UI'
    estilo.font.size = Pt(9.5)
    estilo.paragraph_format.space_after = Pt(5)
    estilo.paragraph_format.line_spacing = 1.3

    encabezado = seccion.header.paragraphs[0]
    encabezado.text = 'Ajustes en los Procesos de Desarrollo de Software | Karen Campo'
    encabezado.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in encabezado.runs:
        run.font.size = Pt(7.5)
        run.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    pie = seccion.footer.paragraphs[0]
    pie.text = 'GA11-220501098-AA3-EV01 | SENA CTPI Popayán'
    pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in pie.runs:
        run.font.size = Pt(7.5)
        run.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    lineas = md_texto.splitlines()
    dentro_firmas = False
    lineas_limpias = []
    for cruda in lineas:
        if cruda.strip().startswith('<div class="firmas">'):
            dentro_firmas = True
            lineas_limpias.append('@@FIRMAS@@')
            continue
        if dentro_firmas:
            if cruda.strip() == '</div>' or cruda.strip() == '':
                if cruda.strip() == '</div>':
                    dentro_firmas = False
            continue
        lineas_limpias.append(cruda)
    lineas = [l for l in lineas_limpias if '<table class="firmas-tabla">' not in l
              and '<div class="firmas-' not in l and '<div class="firma-' not in l
              and not l.strip().startswith('<tr>') and not l.strip().startswith('<td>')
              and l.strip() not in ('</tr>', '</td>', '</table>')]
    guiones = [n for n, l in enumerate(lineas) if l.strip() == '---']
    if len(guiones) >= 2:
        _portada_docx(doc, lineas[:guiones[1] + 1])
        lineas = lineas[guiones[1] + 1:]
    i = 0
    en_codigo = False
    buffer_codigo = []
    while i < len(lineas):
        linea = lineas[i]
        desnuda = linea.strip()

        if desnuda == '@@FIRMAS@@':
            _firmas_docx(doc)
            i += 1
            continue

        if desnuda.startswith('```'):
            if en_codigo:
                parrafo = doc.add_paragraph()
                parrafo.paragraph_format.space_before = Pt(4)
                parrafo.paragraph_format.space_after = Pt(6)
                parrafo.paragraph_format.left_indent = Cm(0.3)
                run = parrafo.add_run('\n'.join(buffer_codigo))
                run.font.name = 'Consolas'
                run.font.size = Pt(7.9)
                run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
                buffer_codigo = []
                en_codigo = False
            else:
                en_codigo = True
            i += 1
            continue

        if en_codigo:
            buffer_codigo.append(linea)
            i += 1
            continue

        if not desnuda or desnuda.startswith('---'):
            i += 1
            continue

        if desnuda.startswith('|'):
            filas = []
            while i < len(lineas) and lineas[i].strip().startswith('|'):
                filas.append(lineas[i])
                i += 1
            if len(filas) >= 2:
                _tabla_md(doc, filas)
            continue

        coincidencia = re.match(r'!\[(.*?)\]\((.*?)\)', desnuda)
        if coincidencia:
            ruta = os.path.join(BASE_DIR, coincidencia.group(2))
            if os.path.exists(ruta):
                doc.add_picture(ruta, width=Cm(16.2))
                doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                print(f'[AVISO] Imagen no encontrada para DOCX: {ruta}')
            i += 1
            continue

        if desnuda.startswith('####'):
            parrafo = doc.add_paragraph()
            parrafo.paragraph_format.keep_with_next = True
            run = parrafo.add_run(desnuda.lstrip('#').strip())
            run.bold = True
            run.font.size = Pt(9.9)
            i += 1
            continue

        if desnuda.startswith('###'):
            parrafo = doc.add_paragraph()
            parrafo.paragraph_format.space_before = Pt(11)
            parrafo.paragraph_format.keep_with_next = True
            run = parrafo.add_run(desnuda[3:].strip())
            run.bold = True
            run.font.size = Pt(10.8)
            run.font.color.rgb = RGBColor(0x14, 0x53, 0x2D)
            i += 1
            continue

        if desnuda.startswith('## '):
            parrafo = doc.add_paragraph()
            parrafo.paragraph_format.space_before = Pt(15)
            parrafo.paragraph_format.keep_with_next = True
            run = parrafo.add_run(desnuda[3:].strip())
            run.bold = True
            run.font.size = Pt(12.5)
            run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
            _borde_izquierdo(parrafo)
            i += 1
            continue

        if desnuda.startswith('# '):
            parrafo = doc.add_paragraph()
            parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER
            parrafo.paragraph_format.space_before = Pt(6)
            run = parrafo.add_run(desnuda[2:].strip())
            run.bold = True
            run.font.size = Pt(16)
            run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
            i += 1
            continue

        if re.match(r'^\s*[-*]\s+', linea):
            sangria = len(linea) - len(linea.lstrip())
            parrafo = doc.add_paragraph(style='List Bullet')
            parrafo.paragraph_format.left_indent = Cm(0.6 + 0.55 * (sangria // 2))
            parrafo.paragraph_format.space_after = Pt(2)
            _agregar_inline(parrafo, re.sub(r'^\s*[-*]\s+', '', linea))
            i += 1
            continue

        num = re.match(r'^\s*(\d+)\.\s+(.*)$', linea)
        if num:
            sangria = len(linea) - len(linea.lstrip())
            parrafo = doc.add_paragraph()
            parrafo.paragraph_format.left_indent = Cm(0.6 + 0.55 * (sangria // 2) + 0.55)
            parrafo.paragraph_format.first_line_indent = Cm(-0.55)
            parrafo.paragraph_format.space_after = Pt(2)
            parrafo.add_run(f'{num.group(1)}.\t')
            _agregar_inline(parrafo, num.group(2))
            i += 1
            continue

        parrafo = doc.add_paragraph()
        if desnuda.startswith('*') and desnuda.endswith('*') and not desnuda.startswith('**'):
            run = parrafo.add_run(desnuda.strip('*'))
            run.italic = True
            run.font.size = Pt(8.2)
            run.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
            parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        else:
            parrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            _agregar_inline(parrafo, desnuda)
        i += 1

    doc.save(DOCX_OUT)
    print(f'[OK] DOCX generado: {DOCX_OUT} ({os.path.getsize(DOCX_OUT) / 1024:.1f} KB)')


# ------------------------------------------------------- enlace de repositorio
def generar_enlace():
    contenido = f"""================================================================================
SERVICIO NACIONAL DE APRENDIZAJE - SENA
CENTRO DE TELEINFORMÁTICA Y PRODUCCIÓN INDUSTRIAL (CTPI) - REGIONAL CAUCA
TECNÓLOGO EN ANÁLISIS Y DESARROLLO DE SOFTWARE (ADSO) - FICHA: 3186681
================================================================================
EVIDENCIA: GA11-220501098-AA3-EV01: Realiza ajustes en los procesos de desarrollo.
COMPETENCIA: 220501098 - Controlar la calidad del servicio de software de acuerdo con
             los estándares técnicos.
ACTIVIDAD: GA11-220501098-AA3 - Ajustar procesos del desarrollo de software, según
           los resultados de la verificación.
FASE DEL PROYECTO: Fase 5 - Evaluación (AP9 / AP11)
APRENDIZ: Karen Yuliana Campo
PROYECTO: Sistema de Gestión Gastronómica "Pizzería Gourmet Bella Italia Popayán"
================================================================================

ENLACE AL REPOSITORIO OFICIAL GITHUB:
{REPO_URL}

CARPETA LOCAL DE ARTEFACTOS Y ENTREGA ZAJUNA:
file:///home/danilo/Escritorio/Karen/SENA/ENTREGA_ZAJUNA_GA11-220501098-AA3-EV01/

DOCUMENTOS ENTREGABLES DE LA EVIDENCIA:
- PDF Formal Maquetado: {NOMBRE_BASE}.pdf
- Documento Word Editable: {NOMBRE_BASE}.docx
- Documento Fuente en Markdown: AJUSTES_PROCESOS_DESARROLLO_SOFTWARE.md
- Paquete ZIP Oficial de Entrega: {ZIP_NAME}

INSUMOS DE TRAZABILIDAD UTILIZADOS:
- GA11-220501098-AA1-EV01: caracterización de los procesos de desarrollo.
- GA11-220501098-AA1-EV02 / EV03: buenas prácticas e instrumentos de calidad aplicados.
- GA11-220501098-AA1-EV04: bitácoras BIT-01 a BIT-12 y ADR-01 a ADR-08.
- GA11-220501098-AA2-EV01: resultados del comportamiento del software y pruebas no funcionales.
- GA11-220501098-AA2-EV02: informe de experiencias y lecciones aprendidas LA-01 a LA-10.
- GA11-220501098-AA3-EV02: verificaciones de condiciones de calidad del producto ajustado.

DIAGNÓSTICO QUE ORIGINA EL AJUSTE (HALLAZGOS H-01 A H-08):
- H-01: 59% de los defectos fueron errores de chequeo y lógica visibles en diseño.
- H-02: requisitos ambiguos generaron 45% de retrabajo en el módulo de comandas.
- H-03: 6 incidentes críticos detectados en etapas avanzadas del ciclo.
- H-04: cobertura inicial del 41% sin umbral mínimo obligatorio.
- H-05: despliegues manuales con 4 intervenciones propensas a error.
- H-06: gestión de configuración informal y sin versionado del proceso.
- H-07: ADR redactados a posteriori en lugar de decisiones vivas.
- H-08: matriz de trazabilidad reconstruida al final del ciclo.

AJUSTES APLICADOS AL PROCESO (V1.0 -> V2.0):
- Secuencia: de 7 fases lineales a 6 fases con 6 puertas de calidad (G1 a G6).
- Operativo: matriz RACI, ceremonias, DoR/DoD, límites WIP y ciclo de vida del defecto.
- Técnico: pipeline de 5 etapas, ganchos de Git, cobertura mínima 85%, contenedores sin root.
- Documental: 8 solicitudes RCC, 5 decisiones PADR y control de versiones del proceso.

COMPORTAMIENTO DEL PROCESO AJUSTADO:
1. Eficacia de remoción de defectos (DRE): 62.5% -> 100%.
2. Cobertura de pruebas: 41.0% -> 87.4%.
3. Defectos escapados a producción: 3 -> 0.
4. Retrabajo por requisitos ambiguos: 45% -> 18%.
5. Defectos detectados en revisión de diseño: 0 -> 14.
6. Lead time por historia: 6.5 d -> 3.2 d.
7. Frecuencia de despliegue: 1 -> 5 por semana.
8. Tiempo de integración: 8 min -> 4 min 20 s.
================================================================================
"""
    ruta = os.path.join(BASE_DIR, 'enlace_repositorio.txt')
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(contenido)
    print(f'[OK] Enlace de repositorio: {ruta}')


# ----------------------------------------------------------------------- ZIP
def generar_zip():
    zip_path = os.path.join(BASE_DIR, ZIP_NAME)
    fijos = [
        (PDF_OUT, os.path.basename(PDF_OUT)),
        (DOCX_OUT, os.path.basename(DOCX_OUT)),
        (MD_PATH, os.path.basename(MD_PATH)),
        (os.path.join(BASE_DIR, 'enlace_repositorio.txt'), 'enlace_repositorio.txt'),
    ]
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for absoluto, arcname in fijos:
            if os.path.exists(absoluto):
                z.write(absoluto, arcname)
        for carpeta in ('figuras', 'evidencias_soporte'):
            directorio = os.path.join(ASSETS_DIR, carpeta)
            if not os.path.isdir(directorio):
                continue
            for archivo in sorted(os.listdir(directorio)):
                if archivo.lower().endswith(('.png', '.jpg', '.jpeg')):
                    absoluto = os.path.join(directorio, archivo)
                    z.write(absoluto, os.path.join('assets', carpeta, archivo))
    print(f'[OK] Paquete ZIP: {zip_path} ({os.path.getsize(zip_path) / 1024:.1f} KB)')
    return zip_path


def distribuir(zip_path):
    os.makedirs(ENTREGA_DIR, exist_ok=True)
    for archivo in (PDF_OUT, DOCX_OUT, MD_PATH, zip_path,
                    os.path.join(BASE_DIR, 'enlace_repositorio.txt')):
        shutil.copy(archivo, ENTREGA_DIR)
        if os.path.isdir(ARTIFACT_DIR):
            shutil.copy(archivo, ARTIFACT_DIR)
    print(f'[OK] Distribuido a Zajuna: {ENTREGA_DIR}')
    if os.path.isdir(ARTIFACT_DIR):
        print(f'[OK] Distribuido a Brain Artifacts: {ARTIFACT_DIR}')


def main():
    print('=== COMPILACIÓN DEL DOCUMENTO DE AJUSTES AL PROCESO ===')
    md_texto = open(MD_PATH, encoding='utf-8').read()
    generar_pdf(md_texto)
    generar_docx(md_texto)
    generar_enlace()
    zip_path = generar_zip()
    distribuir(zip_path)
    print('=== COMPILACIÓN COMPLETADA EXITOSAMENTE ===')


if __name__ == '__main__':
    main()
