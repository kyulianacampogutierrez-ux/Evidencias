#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE CUADRO COMPARATIVO: PETICIÓN, ACCIÓN DE TUTELA Y QUEJA (.JPG)
# Evidencia: GA11-210201501-AA3-EV03
# Salidas en JPG de alta calidad (95%):
#   - GA11-210201501-AA3-EV03_Cuadro_Comparativo_Peticion_Tutela.jpg (1 hoja)
#   - Hoja_1_Cuadro_Comparativo_Mecanismos.jpg (hoja 1 de 2)
#   - Hoja_2_Presentacion_Aplicacion_y_Contexto.jpg (hoja 2 de 2)
# ==============================================================================

import os
import subprocess
from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
GRAF_DIR = os.path.join(BASE_DIR, 'assets', 'cuadros')
os.makedirs(GRAF_DIR, exist_ok=True)

CHROME = 'google-chrome'
WIDTH = 1240

CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1240px;
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #ffffff;
  color: #0f172a;
  padding: 28px 34px 24px 34px;
}
.head {
  display: flex; justify-content: space-between; align-items: flex-end;
  border-left: 12px solid #16a34a; padding-left: 18px; margin-bottom: 16px;
}
.head-left { max-width: 860px; }
.tag {
  display: inline-block; background: #16a34a; color: #fff;
  font-size: 13.5px; font-weight: 800; letter-spacing: 1px;
  padding: 3px 13px; border-radius: 999px; margin-bottom: 7px;
}
.head h1 { font-size: 33px; line-height: 1.13; color: #0f172a; }
.head p  { font-size: 16px; color: #475569; margin-top: 4px; line-height: 1.3; }
.head-meta {
  text-align: right; font-size: 13px; color: #334155;
  background: #f0fdf4; border: 1.5px solid #bbf7d0; border-radius: 10px;
  padding: 8px 13px; line-height: 1.36;
}
.head-meta b { color: #14532d; }

/* Tabla Comparativa */
.comp-wrap {
  border: 2.5px solid #16a34a; border-radius: 13px; overflow: hidden;
  margin-bottom: 15px; background: #ffffff;
}
table.comp { width: 100%; border-collapse: collapse; font-size: 13.3px; }
table.comp th {
  padding: 11px 13px; text-align: left; color: #ffffff; font-size: 15.5px;
  border-right: 1px solid rgba(255,255,255,.22);
}
table.comp th:last-child { border-right: 0; }
table.comp th.c-crit { width: 17%; background: #0f172a; }
table.comp th.c-pet  { width: 27.6%; background: #16a34a; }
table.comp th.c-tut  { width: 27.7%; background: #2563eb; }
table.comp th.c-que  { width: 27.7%; background: #d97706; }
table.comp th span {
  display: block; font-size: 11.5px; font-weight: 600; opacity: .92; margin-top: 2px;
}

table.comp td {
  padding: 9px 12px; border-top: 1px solid #cbd5e1;
  border-right: 1px solid #e2e8f0; vertical-align: top; line-height: 1.36;
  color: #1e293b;
}
table.comp td:last-child { border-right: 0; }
table.comp tr:nth-child(even) td { background: #f8fafc; }
table.comp td.crit {
  background: #f1f5f9 !important; font-weight: 800; color: #0f172a;
  font-size: 13.5px;
}
table.comp td b { color: #0f172a; }

/* Bloque Hoja 2: Pasos de Presentacion + Contexto Historico */
.sec {
  border: 2.5px solid #cbd5e1; border-radius: 13px; background: #f8fafc;
  padding: 14px 17px; margin-bottom: 14px;
}
.sec.dark {
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
  border-color: #16a34a; color: #ffffff;
}
.sec.green { background: #f0fdf4; border-color: #16a34a; }

.sec-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.sec-head h2 { font-size: 19.5px; color: #0f172a; }
.sec.dark .sec-head h2 { color: #ffffff; }
.sec-pill {
  font-size: 11.5px; font-weight: 800; color: #fff; background: #16a34a;
  padding: 3px 11px; border-radius: 999px;
}

.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
.p-card {
  background: #ffffff; border: 2px solid #cbd5e1; border-top: 5px solid #16a34a;
  border-radius: 10px; padding: 11px 13px;
}
.p-card.b { border-top-color: #2563eb; }
.p-card.a { border-top-color: #d97706; }
.p-card h3 { font-size: 16px; color: #0f172a; margin-bottom: 6px; }
.p-card ol { padding-left: 17px; font-size: 12.8px; color: #334155; line-height: 1.36; }
.p-card li { margin-bottom: 4px; }
.p-card .ex {
  margin-top: 7px; padding: 6px 8px; border-radius: 6px;
  background: #f1f5f9; font-size: 12.2px; color: #0f172a; line-height: 1.32;
}

.hist-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.h-box {
  background: rgba(255,255,255,.08); border: 1.5px solid rgba(255,255,255,.22);
  border-radius: 9px; padding: 9px 11px;
}
.h-box b { display: block; font-size: 13px; color: #86efac; margin-bottom: 3px; }
.h-box span { display: block; font-size: 12.2px; color: #e2e8f0; line-height: 1.33; }
.h-box span b { display: inline; font-size: inherit; color: #ffffff; margin: 0; }

.foot {
  margin-top: 6px; font-size: 12.5px; color: #64748b;
  border-top: 2px solid #e2e8f0; padding-top: 7px;
  display: flex; justify-content: space-between;
}
"""

TABLA_COMPARATIVA = """
<div class="comp-wrap">
  <table class="comp">
    <thead>
      <tr>
        <th class="c-crit">Criterio</th>
        <th class="c-pet">Derecho de Petici&oacute;n<span>Art. 23 C.P. &bull; Ley 1755 de 2015</span></th>
        <th class="c-tut">Acci&oacute;n de Tutela<span>Art. 86 C.P. &bull; Decreto 2591 de 1991</span></th>
        <th class="c-que">Queja (Laboral / Administrativa)<span>Art. 486 CST &bull; Ley 1755/2015 &bull; Ley 1010/2006</span></th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="crit">Definici&oacute;n y Naturaleza</td>
        <td><b>Derecho fundamental y mecanismo administrativo</b> para presentar solicitudes respetuosas de informaci&oacute;n, documentos o reconocimiento de derechos ante autoridades o particulares.</td>
        <td><b>Acci&oacute;n judicial constitucional</b> preferente, sumaria y subsidiaria que protege de forma inmediata derechos fundamentales vulnerados o amenazados sin otro medio eficaz.</td>
        <td><b>Denuncia o manifestaci&oacute;n administrativa</b> ante una autoridad de inspecci&oacute;n, vigilancia o control disciplinario para que investigue y sancione conductas irregulares o ilegales.</td>
      </tr>
      <tr>
        <td class="crit">Caracter&iacute;sticas Principales</td>
        <td>
          &bull; <b>Gratuita y sin abogado.</b><br>
          &bull; Respuesta obligatoria de fondo, clara, precisa y congruente.<br>
          &bull; Procede frente a entidades p&uacute;blicas y <b>particulares</b> (ej. empleadores, EPS, AFP).
        </td>
        <td>
          &bull; <b>Inmediata y sin formalismos</b> (no requiere abogado).<br>
          &bull; <b>Subsidiaria:</b> aplica cuando no hay otra v&iacute;a judicial o para evitar perjuicio irremediable.<br>
          &bull; Permite <b>medidas provisionales</b> urgentes.
        </td>
        <td>
          &bull; <b>Preventiva y sancionatoria:</b> impone multas o correctivos, no indemnizaciones directas.<br>
          &bull; No requiere abogado.<br>
          &bull; Puede presentarse con identidad o de forma an&oacute;nima con pruebas.
        </td>
      </tr>
      <tr>
        <td class="crit">Plazos Legales de Respuesta / Fallo</td>
        <td>
          &bull; <b>15 d&iacute;as h&aacute;biles:</b> petici&oacute;n general o particular.<br>
          &bull; <b>10 d&iacute;as h&aacute;biles:</b> documentos e informaci&oacute;n.<br>
          &bull; <b>30 d&iacute;as h&aacute;biles:</b> consultas a autoridades.
        </td>
        <td>
          &bull; <b>10 d&iacute;as h&aacute;biles</b> para fallo de primera instancia.<br>
          &bull; <b>3 d&iacute;as</b> para impugnar.<br>
          &bull; <b>20 d&iacute;as</b> para segunda instancia.
        </td>
        <td>
          &bull; <b>15 d&iacute;as h&aacute;biles</b> para acuse y tr&aacute;mite inicial.<br>
          &bull; Investigaci&oacute;n sancionatoria CPACA: cargos, descargos y multas (1 a 5.000 SMLMV en MinTrabajo).
        </td>
      </tr>
      <tr>
        <td class="crit">Aplicaci&oacute;n Pr&aacute;ctica en el Trabajo</td>
        <td>
          &bull; Exigir copia del contrato, desprendibles de n&oacute;mina y liquidaci&oacute;n.<br>
          &bull; Solicitar certificados de afiliaci&oacute;n EPS, AFP y ARL.<br>
          &bull; Pedir programaci&oacute;n de vacaciones o explicaci&oacute;n de descuentos.
        </td>
        <td>
          &bull; Proteger <b>m&iacute;nimo vital</b> por mora salarial grave.<br>
          &bull; Reintegro por <b>fuero de maternidad</b> o estabilidad por salud.<br>
          &bull; Garantizar <b>libertad sindical</b> o respuesta a petici&oacute;n vencida.
        </td>
        <td>
          &bull; Denunciar ante <b>MinTrabajo</b> jornadas &gt;42 h, no pago de prima/cesant&iacute;as o falta de EPS/ARL.<br>
          &bull; Reportar <b>acoso laboral</b> (Ley 1010/2006) o tercerizaci&oacute;n ilegal ante MinTrabajo / Procuradur&iacute;a.
        </td>
      </tr>
      <tr>
        <td class="crit">Ante Qui&eacute;n y C&oacute;mo se Presenta</td>
        <td>
          &bull; <b>Destinatario:</b> empleador, entidad p&uacute;blica, EPS/ARL.<br>
          &bull; <b>Forma:</b> escrita (f&iacute;sica con sello o correo electr&oacute;nico) o verbal. Con hechos claros, objeto, anexos y direcci&oacute;n de notificaci&oacute;n.
        </td>
        <td>
          &bull; <b>Destinatario:</b> cualquier <b>Juez de la Rep&uacute;blica</b> (presencial o portal Tutela en L&iacute;nea).<br>
          &bull; <b>Forma:</b> relato breve de hechos, derecho violado, pruebas y juramento de no duplicidad (Art. 37 D. 2591).
        </td>
        <td>
          &bull; <b>Destinatario:</b> Inspector de Trabajo (MinTrabajo Cauca), Procuradur&iacute;a o Superintendencias.<br>
          &bull; <b>Forma:</b> escrita, presencial, l&iacute;nea o sede electr&oacute;nica detallando empresa, fechas y pruebas.
        </td>
      </tr>
      <tr>
        <td class="crit">Efecto y Mecanismo si se Incumple</td>
        <td>La falta de respuesta en t&eacute;rmino vulnera un derecho fundamental y habilita interponer <b>Acci&oacute;n de Tutela</b> y sanci&oacute;n disciplinaria.</td>
        <td>El fallo es de <b>cumplimiento inmediato</b>; si el empleador o entidad desobedece, procede <b>Incidente de Desacato</b> (multa y arresto).</td>
        <td>Origina inspecci&oacute;n sorpresa, pliego de cargos, multas al empleador y remisi&oacute;n de copias si hay delito o evasi&oacute;n UGPP.</td>
      </tr>
    </tbody>
  </table>
</div>
"""

BLOQUE_PASOS = """
<div class="sec green">
  <div class="sec-head">
    <h2>Gu&iacute;a Pr&aacute;ctica de Presentaci&oacute;n y Selecci&oacute;n en Casos Laborales (Popay&aacute;n / Colombia)</h2>
    <span class="sec-pill">ANEXO CONSTRUCCI&Oacute;N CUADRO COMPARATIVO</span>
  </div>
  <div class="grid3">
    <div class="p-card">
      <h3>1. C&oacute;mo radicar un Derecho de Petici&oacute;n</h3>
      <ol>
        <li>Encabezado con fecha y destinatario (Gerencia / Talento Humano).</li>
        <li>Referencia: <i>&laquo;Derecho de Petici&oacute;n &ndash; Art. 23 C.P. y Ley 1755/2015&raquo;</i>.</li>
        <li>Hechos numerados y petici&oacute;n concreta (planillas EPS/ARL, liquidaci&oacute;n).</li>
        <li>Correo de notificaci&oacute;n, firma y copia con sello de recibido.</li>
      </ol>
      <div class="ex"><b>Uso en Popay&aacute;n:</b> primer paso obligatorio para recolectar pruebas ante contratos OPS encubiertos o retrasos de n&oacute;mina.</div>
    </div>
    <div class="p-card b">
      <h3>2. C&oacute;mo presentar una Acci&oacute;n de Tutela</h3>
      <ol>
        <li>Dirigida a <i>&laquo;Se&ntilde;or Juez de la Rep&uacute;blica (Reparto)&raquo;</i>.</li>
        <li>Identificar accionante, empleador accionado y derechos violados.</li>
        <li>Anexar pruebas (petici&oacute;n sin respuesta, incapacidad, prueba embarazo).</li>
        <li>Incluir juramento de no duplicidad y enviar por <b>Tutela en L&iacute;nea</b>.</li>
      </ol>
      <div class="ex"><b>Uso en Popay&aacute;n:</b> ampara en 10 d&iacute;as a madres gestantes, trabajadores enfermos o aprendices sin atenci&oacute;n m&eacute;dica.</div>
    </div>
    <div class="p-card a">
      <h3>3. C&oacute;mo interponer una Queja Laboral</h3>
      <ol>
        <li>Acudir a Direcci&oacute;n Territorial Cauca del <b>MinTrabajo</b> (o portal web).</li>
        <li>Indicar raz&oacute;n social, NIT/direcci&oacute;n del establecimiento y hechos.</li>
        <li>Adjuntar soportes de turnos &gt;42 h, vales o desprotecci&oacute;n social.</li>
        <li>Solicitar visita de inspecci&oacute;n preventiva o audiencia de conciliaci&oacute;n.</li>
      </ol>
      <div class="ex"><b>Complemento:</b> protege al colectivo de trabajadores sancionando al empleador infractor sin costo procesal.</div>
    </div>
  </div>
</div>
"""

BLOQUE_HISTORIA = """
<div class="sec dark">
  <div class="sec-head">
    <h2>Devenir Hist&oacute;rico: De la Indefensi&oacute;n Laboral a las Garant&iacute;as Constitucionales (IE-GA11-210201501-AA3-EV03)</h2>
    <span class="sec-pill">EVOLUCI&Oacute;N DE MECANISMOS</span>
  </div>
  <div class="hist-grid">
    <div class="h-box"><b>Siglos XVIII&ndash;XIX &bull; Indefensi&oacute;n</b><span>Sin l&iacute;mites de jornada ni jueces laborales, los reclamos depend&iacute;an de la voluntad patronal o represalias.</span></div>
    <div class="h-box"><b>1919&ndash;1950 &bull; OIT y CST</b><span>La OIT impulsa inspecciones de trabajo (Convenio 81) y Colombia crea el CST y el Ministerio de Trabajo.</span></div>
    <div class="h-box"><b>1991 &bull; Constituci&oacute;n Social</b><span>Nacen la <b>Acci&oacute;n de Tutela (Art. 86)</b> y el <b>Derecho de Petici&oacute;n reforzado (Art. 23)</b> frente a particulares.</span></div>
    <div class="h-box"><b>2015&ndash;2026 &bull; Ciudadan&iacute;a Digital</b><span>Ley 1755/2015, Tutela en L&iacute;nea y jornada de 42 h ampl&iacute;an el acceso real a la justicia laboral.</span></div>
  </div>
</div>
"""


def _render_jpg(nombre, tag, titulo, subtitulo, contenido, alto=2350):
    cuerpo = f"""
    <div class="head">
      <div class="head-left">
        <span class="tag">{tag}</span>
        <h1>{titulo}</h1>
        <p>{subtitulo}</p>
      </div>
      <div class="head-meta">
        <b>Karen Yuliana Campo</b><br>
        ADSO &bull; Ficha 3186681<br>
        SENA CTPI Popay&aacute;n, Cauca
      </div>
    </div>
    {contenido}
    <div class="foot">
      <span>Fuente: Constituci&oacute;n Pol&iacute;tica (Arts. 23, 53, 86), Ley 1755/2015, Decreto 2591/1991, CST (Art. 486), Ley 1010/2006 y Anexo Construcci&oacute;n Cuadro Comparativo.</span>
      <span>GA11-210201501-AA3-EV03</span>
    </div>
    """
    html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
    <style>{CSS}</style></head><body>{cuerpo}</body></html>"""
    tmp_html = os.path.join(GRAF_DIR, f'_{nombre}.html')
    tmp_png = os.path.join(GRAF_DIR, f'_{nombre}.png')
    out_jpg = os.path.join(GRAF_DIR, f'{nombre}.jpg')
    with open(tmp_html, 'w', encoding='utf-8') as f:
        f.write(html)
    subprocess.run([
        CHROME, '--headless', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
        '--force-device-scale-factor=2',
        f'--window-size={WIDTH},{alto}',
        f'--screenshot={tmp_png}',
        f'file://{tmp_html}',
    ], check=True, capture_output=True)
    os.remove(tmp_html)

    with Image.open(tmp_png) as im:
        im = im.convert('RGB')
        ancho, altura = im.size
        pixeles = im.load()
        ultima = 0
        for y in range(altura - 1, -1, -1):
            if any(sum(pixeles[x, y]) < 720 for x in range(0, ancho, 6)):
                ultima = y
                break
        objetivo = min(altura, ultima + 34)
        im.crop((0, 0, ancho, objetivo)).save(out_jpg, 'JPEG', quality=95, optimize=True)
    os.remove(tmp_png)
    print(f'  [OK] {os.path.basename(out_jpg)} {ancho}x{objetivo} ({os.path.getsize(out_jpg) / 1024:.1f} KB)')
    return out_jpg


def main():
    print('=== GENERANDO CUADRO COMPARATIVO .JPG GA11-210201501-AA3-EV03 ===')
    _render_jpg(
        'GA11-210201501-AA3-EV03_Cuadro_Comparativo_Peticion_Tutela_Queja',
        'EVIDENCIA GA11-210201501-AA3-EV03 &bull; CUADRO COMPARATIVO (1 HOJA)',
        'Derecho de Petici&oacute;n, Acci&oacute;n de Tutela y Queja en Colombia',
        'Caracter&iacute;sticas, plazos, aplicaci&oacute;n laboral, requisitos de presentaci&oacute;n y evoluci&oacute;n hist&oacute;rica',
        TABLA_COMPARATIVA + BLOQUE_PASOS + BLOQUE_HISTORIA,
        alto=2450,
    )
    _render_jpg(
        'Hoja_1_Cuadro_Comparativo_Mecanismos',
        'HOJA 1 DE 2 &bull; GA11-210201501-AA3-EV03',
        'Cuadro Comparativo: Petici&oacute;n, Acci&oacute;n de Tutela y Queja',
        'Comparaci&oacute;n normativa de caracter&iacute;sticas, t&eacute;rminos legales, aplicaci&oacute;n laboral y presentaci&oacute;n',
        TABLA_COMPARATIVA,
        alto=1550,
    )
    _render_jpg(
        'Hoja_2_Presentacion_Aplicacion_y_Contexto',
        'HOJA 2 DE 2 &bull; GA11-210201501-AA3-EV03',
        'Gu&iacute;a de Presentaci&oacute;n, Aplicaci&oacute;n en Popay&aacute;n y Devenir Hist&oacute;rico',
        'Pasos pr&aacute;cticos para activar cada mecanismo y evoluci&oacute;n de las garant&iacute;as ciudadanas en el trabajo',
        BLOQUE_PASOS + BLOQUE_HISTORIA,
        alto=1450,
    )
    print('=== CUADROS COMPARATIVOS COMPLETADOS ===')


if __name__ == '__main__':
    main()
