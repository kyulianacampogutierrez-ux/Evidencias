#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE INFOGRAFÍA SOBRE LA HUELGA (.JPG)
# Evidencia: GA11-210201501-AA2-EV04
# Salidas en JPG de alta calidad (95%):
#   - GA11-210201501-AA2-EV04_Infografia_Derecho_Huelga.jpg (1 hoja completa)
#   - Hoja_1_Que_Es_y_Condiciones_Huelga.jpg (hoja 1 de 2)
#   - Hoja_2_Normas_Efectos_y_Proteccion.jpg (hoja 2 de 2)
# ==============================================================================

import os
import subprocess
from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
INF_DIR = os.path.join(BASE_DIR, 'assets', 'infografias')
os.makedirs(INF_DIR, exist_ok=True)

CHROME = 'google-chrome'
WIDTH = 1200

CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1200px;
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #ffffff;
  color: #0f172a;
  padding: 32px 38px 26px 38px;
}
.head {
  display: flex; justify-content: space-between; align-items: flex-end;
  border-left: 12px solid #16a34a; padding-left: 18px; margin-bottom: 18px;
}
.head-left { max-width: 830px; }
.tag {
  display: inline-block; background: #16a34a; color: #fff;
  font-size: 13.5px; font-weight: 800; letter-spacing: 1.1px;
  padding: 4px 14px; border-radius: 999px; margin-bottom: 8px;
}
.head h1 { font-size: 36px; line-height: 1.12; color: #0f172a; }
.head p  { font-size: 17px; color: #475569; margin-top: 5px; line-height: 1.3; }
.head-meta {
  text-align: right; font-size: 13.5px; color: #334155;
  background: #f0fdf4; border: 1.5px solid #bbf7d0; border-radius: 10px;
  padding: 9px 13px; line-height: 1.38;
}
.head-meta b { color: #14532d; }

.hero {
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 65%, #14532d 100%);
  color: #ffffff; border: 3px solid #22c55e; border-radius: 14px;
  padding: 16px 20px; margin-bottom: 15px;
}
.hero-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
.hero h2 { font-size: 23px; color: #ffffff; }
.hero-pill {
  background: #22c55e; color: #052e16; font-size: 12px; font-weight: 800;
  padding: 3px 11px; border-radius: 999px; letter-spacing: .7px;
}
.hero-desc { font-size: 15px; color: #e2e8f0; line-height: 1.4; margin-bottom: 11px; }
.hero-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 11px; }
.h-card {
  background: rgba(255, 255, 255, .09); border: 1.5px solid rgba(255, 255, 255, .22);
  border-radius: 10px; padding: 10px 12px;
}
.h-card b { display: block; font-size: 14.5px; color: #86efac; margin-bottom: 4px; }
.h-card span { display: block; font-size: 13px; color: #f1f5f9; line-height: 1.34; }

.sec {
  border: 2.5px solid #cbd5e1; border-radius: 14px; background: #f8fafc;
  padding: 15px 18px; margin-bottom: 15px;
}
.sec.blue  { background: #eff6ff; border-color: #2563eb; }
.sec.green { background: #f0fdf4; border-color: #16a34a; }
.sec.amber { background: #fffbeb; border-color: #d97706; }

.sec-title { display: flex; justify-content: space-between; align-items: center; margin-bottom: 11px; }
.sec-title h2 { font-size: 21px; color: #0f172a; }
.sec-pill {
  font-size: 12px; font-weight: 800; letter-spacing: .8px;
  padding: 3px 11px; border-radius: 999px; color: #fff; background: #16a34a;
}
.sec.blue .sec-pill  { background: #2563eb; }
.sec.amber .sec-pill { background: #d97706; }

.steps6 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 11px; }
.step {
  background: #ffffff; border: 1.8px solid #cbd5e1; border-radius: 10px;
  padding: 11px 13px; position: relative;
}
.step-num {
  display: inline-block; background: #2563eb; color: #fff;
  font-size: 11.5px; font-weight: 800; padding: 2px 9px; border-radius: 999px;
  margin-bottom: 5px;
}
.step.red .step-num { background: #dc2626; }
.step.ok .step-num  { background: #16a34a; }
.step h3 { font-size: 15.8px; color: #0f172a; margin-bottom: 4px; line-height: 1.2; }
.step p  { font-size: 13.2px; color: #334155; line-height: 1.35; }

.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 13px; }
.norma-box {
  background: #ffffff; border: 2px solid #bbf7d0; border-top: 5px solid #16a34a;
  border-radius: 10px; padding: 12px 14px;
}
.norma-box.int { border-color: #bfdbfe; border-top-color: #2563eb; }
.norma-box h3 { font-size: 17px; color: #14532d; margin-bottom: 8px; }
.norma-box.int h3 { color: #1e3a8a; }
.norma-item {
  border-bottom: 1px dashed #cbd5e1; padding: 5px 0; font-size: 13.2px;
  color: #1e293b; line-height: 1.35;
}
.norma-item:last-child { border-bottom: 0; padding-bottom: 0; }
.norma-item b { color: #0f172a; }

.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 11px; }
.ef-card {
  background: #ffffff; border: 1.8px solid #fde68a; border-top: 5px solid #d97706;
  border-radius: 10px; padding: 10px 12px;
}
.ef-card h3 { font-size: 15px; color: #0f172a; margin-bottom: 4px; }
.ef-card p  { font-size: 12.8px; color: #334155; line-height: 1.33; }

.foot {
  margin-top: 8px; font-size: 13px; color: #64748b;
  border-top: 2px solid #e2e8f0; padding-top: 9px;
  display: flex; justify-content: space-between;
}
"""

BLOQUE_QUE_ES = """
<div class="hero">
  <div class="hero-top">
    <h2>1. &iquest;Qu&eacute; es el derecho a la huelga? (Art. 56 C.P. / Art. 429 CST)</h2>
    <span class="hero-pill">DERECHO FUNDAMENTAL COLECTIVO</span>
  </div>
  <p class="hero-desc">Es la <b>suspensi&oacute;n colectiva, temporal y pac&iacute;fica del trabajo</b> efectuada por los trabajadores de una empresa o rama econ&oacute;mica, con fines econ&oacute;micos y profesionales propuestos al empleador tras agotar el arreglo directo, o por incumplimiento grave de obligaciones salariales y de seguridad social.</p>
  <div class="hero-grid">
    <div class="h-card"><b>Naturaleza Democr&aacute;tica</b><span>No busca apoderarse de la empresa ni evadir deberes; equilibra la mesa cuando fracasa la concertaci&oacute;n de un pliego de peticiones.</span></div>
    <div class="h-card"><b>Huelga Imputable al Empleador</b><span>Procede tambi&eacute;n cuando el patrono incumple salarios o aportes sociales; en ese caso debe pagar los salarios ca&iacute;dos.</span></div>
    <div class="h-card"><b>L&iacute;mite Constitucional (Art. 56)</b><span>Garantizada en todo sector econ&oacute;mico salvo en los <b>servicios p&uacute;blicos esenciales</b> definidos expresamente por la ley.</span></div>
  </div>
</div>
"""

BLOQUE_CONDICIONES = """
<div class="sec blue">
  <div class="sec-title">
    <h2>2. &iquest;Cu&aacute;les son las condiciones para el ejercicio del derecho a la huelga?</h2>
    <span class="sec-pill">REQUISITOS LEGALES (ARTS. 430&ndash;451 CST)</span>
  </div>
  <div class="steps6">
    <div class="step red">
      <span class="step-num">CONDICI&Oacute;N 1 &bull; ART. 430 CST</span>
      <h3>No ser Servicio P&uacute;blico Esencial</h3>
      <p>No aplica en actividades cuya interrupci&oacute;n ponga en peligro la vida, salud o seguridad (urgencias m&eacute;dicas, acueducto, energ&iacute;a); all&iacute; procede tribunal de arbitramento.</p>
    </div>
    <div class="step">
      <span class="step-num">CONDICI&Oacute;N 2 &bull; ART. 432 CST</span>
      <h3>Pliego de Peticiones Previo</h3>
      <p>Debe existir un conflicto colectivo iniciado con la aprobaci&oacute;n en asamblea y presentaci&oacute;n formal del pliego de peticiones al empleador.</p>
    </div>
    <div class="step">
      <span class="step-num">CONDICI&Oacute;N 3 &bull; ART. 434 CST</span>
      <h3>Agotar el Arreglo Directo</h3>
      <p>Conversaciones obligatorias de buena fe durante <b>20 d&iacute;as calendario</b> (prorrogables 20 d&iacute;as m&aacute;s de com&uacute;n acuerdo) sin acuerdo total.</p>
    </div>
    <div class="step ok">
      <span class="step-num">CONDICI&Oacute;N 4 &bull; ART. 444 CST</span>
      <h3>Votaci&oacute;n Secreta y Mayoritaria</h3>
      <p>Dentro de los <b>10 d&iacute;as h&aacute;biles</b> posteriores al cierre del arreglo directo, la mayor&iacute;a absoluta vota en asamblea entre huelga o arbitramento.</p>
    </div>
    <div class="step ok">
      <span class="step-num">CONDICI&Oacute;N 5 &bull; ART. 445 CST</span>
      <h3>Plazo de Ejecución (2 a 10 D&iacute;as)</h3>
      <p>Solo puede hacerse efectiva despu&eacute;s de <b>2 d&iacute;as h&aacute;biles</b> desde su declaraci&oacute;n y antes de cumplirse <b>10 d&iacute;as h&aacute;biles</b>, con aviso previo.</p>
    </div>
    <div class="step">
      <span class="step-num">CONDICI&Oacute;N 6 &bull; ART. 446&ndash;448 CST</span>
      <h3>Desarrollo Pac&iacute;fico y Plazo</h3>
      <p>Debe realizarse en forma ordenada y pac&iacute;fica (sin violencia contra personas o bienes) y cuenta con un t&eacute;rmino de <b>60 d&iacute;as</b> para buscar soluci&oacute;n o arbitraje.</p>
    </div>
  </div>
</div>
"""

BLOQUE_NORMAS = """
<div class="sec green">
  <div class="sec-title">
    <h2>3. &iquest;Qu&eacute; normas nacionales e internacionales amparan el derecho a la huelga?</h2>
    <span class="sec-pill">BLOQUE DE CONSTITUCIONALIDAD Y CST</span>
  </div>
  <div class="grid2">
    <div class="norma-box">
      <h3>Marco Normativo Nacional (Colombia)</h3>
      <div class="norma-item"><b>Constituci&oacute;n Pol&iacute;tica Art. 56:</b> garantiza expresamente el derecho de huelga, salvo en servicios p&uacute;blicos esenciales, y promueve la concertaci&oacute;n laboral.</div>
      <div class="norma-item"><b>Constituci&oacute;n Pol&iacute;tica Arts. 39, 55 y 93:</b> amparan la libertad sindical, la negociaci&oacute;n colectiva e integran tratados internacionales al orden interno.</div>
      <div class="norma-item"><b>C&oacute;digo Sustantivo del Trabajo (Arts. 429&ndash;451):</b> define la huelga, etapas del conflicto colectivo, votaci&oacute;n, garant&iacute;as contra esquirolaje y efectos contractuales.</div>
      <div class="norma-item"><b>Ley 1210 de 2008 y Ley 584 de 2000:</b> asignan a los Jueces Laborales (y no al Ministerio) la competencia para calificar la legalidad de una huelga.</div>
    </div>
    <div class="norma-box int">
      <h3>Marco Normativo Internacional (OIT / ONU / OEA)</h3>
      <div class="norma-item"><b>Convenio 87 de la OIT (Arts. 3 y 10):</b> reconoce a las organizaciones sindicales el derecho de formular su programa de acci&oacute;n; el CLS confirma que protege la huelga.</div>
      <div class="norma-item"><b>Convenio 98 y Convenio 154 OIT:</b> protegen contra represalias antisindicales y fomentan la negociaci&oacute;n colectiva libre como contexto de la huelga.</div>
      <div class="norma-item"><b>PIDESC &mdash; Art. 8.1.d (Ley 74 de 1968):</b> Pacto Internacional de Derechos Econ&oacute;micos, Sociales y Culturales de la ONU que consagra el derecho de huelga.</div>
      <div class="norma-item"><b>Protocolo de San Salvador &mdash; Art. 8.1.b (Ley 319/1996):</b> instrumento interamericano vinculante que garantiza la huelga como derecho humano sindical.</div>
    </div>
  </div>
</div>
"""

BLOQUE_EFECTOS = """
<div class="sec amber">
  <div class="sec-title">
    <h2>4. Obligaciones Laborales, Estrategia de Soluci&oacute;n y Mecanismos de Protecci&oacute;n (IE-GA11-210201501-AA2-EV04)</h2>
    <span class="sec-pill">GARANT&Iacute;AS Y DEFENSA CIUDADANA</span>
  </div>
  <div class="grid4">
    <div class="ef-card">
      <h3>Efectos en el Contrato (Art. 449 CST)</h3>
      <p>Suspende temporalmente el deber de laborar y pagar salarios (salvo culpa del empleador), pero <b>mantiene vigentes EPS, pensi&oacute;n y fuero</b>.</p>
    </div>
    <div class="ef-card">
      <h3>Prohibici&oacute;n de Reemplazo</h3>
      <p>El empleador no puede contratar esquiroles ni celebrar nuevos contratos para sustituir a huelguistas mientras dure el cese legal.</p>
    </div>
    <div class="ef-card">
      <h3>Estrategia de Negociaci&oacute;n</h3>
      <p>Priorizar mesa de arreglo directo e integraci&oacute;n de intereses antes de la hora cero, con comit&eacute;s paritarios de verificaci&oacute;n.</p>
    </div>
    <div class="ef-card">
      <h3>Mecanismos de Protecci&oacute;n</h3>
      <p>Acci&oacute;n de Tutela por libertad sindical (Art. 86 C.P.), calificaci&oacute;n judicial (Ley 1210/2008), MinTrabajo y queja ante Comit&eacute; OIT.</p>
    </div>
  </div>
</div>
"""


def _render_jpg(nombre, titulo_tag, subtitulo, bloques, alto=2300):
    cuerpo = f"""
    <div class="head">
      <div class="head-left">
        <span class="tag">{titulo_tag}</span>
        <h1>El Derecho a la Huelga en Colombia y la OIT</h1>
        <p>{subtitulo}</p>
      </div>
      <div class="head-meta">
        <b>Karen Yuliana Campo</b><br>
        ADSO &bull; Ficha 3186681<br>
        SENA CTPI Popay&aacute;n, Cauca
      </div>
    </div>
    {bloques}
    <div class="foot">
      <span>Fuente: Constituci&oacute;n Pol&iacute;tica (Arts. 39, 55, 56, 93), CST (Arts. 429&ndash;451), Ley 1210/2008, Convenios 87, 98 y 154 OIT, PIDESC Art. 8 y Protocolo de San Salvador.</span>
      <span>GA11-210201501-AA2-EV04</span>
    </div>
    """
    html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
    <style>{CSS}</style></head><body>{cuerpo}</body></html>"""
    tmp_html = os.path.join(INF_DIR, f'_{nombre}.html')
    tmp_png = os.path.join(INF_DIR, f'_{nombre}.png')
    out_jpg = os.path.join(INF_DIR, f'{nombre}.jpg')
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
        objetivo = min(altura, ultima + 36)
        im.crop((0, 0, ancho, objetivo)).save(out_jpg, 'JPEG', quality=95, optimize=True)
    os.remove(tmp_png)
    print(f'  [OK] {os.path.basename(out_jpg)} {ancho}x{objetivo} ({os.path.getsize(out_jpg) / 1024:.1f} KB)')
    return out_jpg


def main():
    print('=== GENERANDO INFOGRAFÍA .JPG GA11-210201501-AA2-EV04 ===')
    _render_jpg(
        'GA11-210201501-AA2-EV04_Infografia_Derecho_Huelga',
        'EVIDENCIA GA11-210201501-AA2-EV04 &bull; INFOGRAF&Iacute;A (1 HOJA)',
        'Definici&oacute;n constitucional, condiciones legales para su ejercicio, normas protectoras y mecanismos de defensa',
        BLOQUE_QUE_ES + BLOQUE_CONDICIONES + BLOQUE_NORMAS + BLOQUE_EFECTOS,
        alto=2700,
    )
    _render_jpg(
        'Hoja_1_Que_Es_y_Condiciones_Huelga',
        'HOJA 1 DE 2 &bull; GA11-210201501-AA2-EV04',
        'Qu&eacute; es el derecho a la huelga y las 6 condiciones legales para su ejercicio pac&iacute;fico en Colombia',
        BLOQUE_QUE_ES + BLOQUE_CONDICIONES,
        alto=1700,
    )
    _render_jpg(
        'Hoja_2_Normas_Efectos_y_Proteccion',
        'HOJA 2 DE 2 &bull; GA11-210201501-AA2-EV04',
        'Normas nacionales e internacionales que amparan la huelga, efectos laborales y protecci&oacute;n ciudadana',
        BLOQUE_NORMAS + BLOQUE_EFECTOS,
        alto=1600,
    )
    print('=== INFOGRAFÍAS COMPLETADAS ===')


if __name__ == '__main__':
    main()
