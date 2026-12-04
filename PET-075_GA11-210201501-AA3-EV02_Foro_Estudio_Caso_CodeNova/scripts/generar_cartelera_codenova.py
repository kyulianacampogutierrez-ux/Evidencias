#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE CARTELERA DIGITAL: ESTUDIO DE CASO CODENOVA SOLUCIONES DIGITALES
# Evidencia: GA11-210201501-AA3-EV02
# Exporta Cartelera Digital en PNG y JPG (2400 px de ancho, alta definición).
# ==============================================================================

import os
import subprocess
from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
CART_DIR = os.path.join(BASE_DIR, 'assets', 'cartelera')
os.makedirs(CART_DIR, exist_ok=True)

CHROME = 'google-chrome'
WIDTH = 1200

CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1200px;
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #ffffff;
  color: #0f172a;
  padding: 28px 34px 24px 34px;
}
.banner {
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 65%, #14532d 100%);
  color: #ffffff; border: 3px solid #22c55e; border-radius: 15px;
  padding: 18px 24px; margin-bottom: 16px;
  display: flex; justify-content: space-between; align-items: center;
}
.banner-left { max-width: 840px; }
.pill {
  display: inline-block; background: #22c55e; color: #052e16;
  font-size: 13px; font-weight: 800; letter-spacing: 1px;
  padding: 3px 13px; border-radius: 999px; margin-bottom: 7px;
}
.banner h1 { font-size: 31px; line-height: 1.14; margin-bottom: 5px; }
.banner p  { font-size: 15.5px; color: #cbd5e1; line-height: 1.32; }
.banner-meta {
  text-align: right; background: rgba(255, 255, 255, .1);
  border: 1.5px solid rgba(255, 255, 255, .25); border-radius: 10px;
  padding: 10px 14px; font-size: 13px; color: #e2e8f0; line-height: 1.4;
}
.banner-meta b { color: #86efac; }

.sec {
  border: 2.5px solid #cbd5e1; border-radius: 13px; background: #f8fafc;
  padding: 14px 17px; margin-bottom: 14px;
}
.sec.red   { border-color: #dc2626; background: #fef2f2; }
.sec.blue  { border-color: #2563eb; background: #eff6ff; }
.sec.green { border-color: #16a34a; background: #f0fdf4; }

.sec-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.sec-head h2 { font-size: 20px; color: #0f172a; }
.sec.red .sec-head h2   { color: #991b1b; }
.sec.blue .sec-head h2  { color: #1e3a8a; }
.sec.green .sec-head h2 { color: #14532d; }
.sec-tag {
  font-size: 11.5px; font-weight: 800; color: #fff; padding: 3px 10px; border-radius: 999px;
}
.red .sec-tag   { background: #dc2626; }
.blue .sec-tag  { background: #2563eb; }
.green .sec-tag { background: #16a34a; }

.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 11px; }
.card {
  background: #ffffff; border: 1.6px solid #fecaca; border-top: 4px solid #dc2626;
  border-radius: 9px; padding: 10px 12px;
}
.card h3 { font-size: 15px; color: #0f172a; margin-bottom: 4px; line-height: 1.2; }
.card p  { font-size: 12.6px; color: #334155; line-height: 1.34; }
.card .law { margin-top: 5px; font-size: 11.8px; font-weight: 700; color: #991b1b; }

.cuantias-grid { display: grid; grid-template-columns: 1.25fr 1fr; gap: 12px; }
.q-box {
  background: #ffffff; border: 1.8px solid #bfdbfe; border-radius: 10px;
  padding: 11px 13px;
}
.q-box h3 { font-size: 15.5px; color: #1e3a8a; margin-bottom: 7px; }
table.qt { width: 100%; border-collapse: collapse; font-size: 12.2px; }
table.qt th {
  background: #1e3a8a; color: #fff; text-align: left; padding: 5px 7px;
  border: 1px solid #1e40af;
}
table.qt td {
  padding: 5px 7px; border: 1px solid #cbd5e1; color: #1e293b; vertical-align: top;
}
table.qt tr:nth-child(even) td { background: #f8fafc; }
.num { text-align: right; font-weight: 700; color: #0f172a; white-space: nowrap; }

.concl-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 11px; }
.c-card {
  background: #ffffff; border: 1.8px solid #bbf7d0; border-left: 5px solid #16a34a;
  border-radius: 9px; padding: 10px 12px;
}
.c-card h3 { font-size: 14.8px; color: #14532d; margin-bottom: 4px; }
.c-card p  { font-size: 12.6px; color: #334155; line-height: 1.34; }

.foot {
  margin-top: 6px; font-size: 12.5px; color: #64748b;
  border-top: 2px solid #e2e8f0; padding-top: 7px;
  display: flex; justify-content: space-between;
}
"""


def generar():
    cuerpo = """
    <div class="banner">
      <div class="banner-left">
        <span class="pill">CARTELERA DIGITAL &bull; FORO ESTUDIO DE CASO (GA11-210201501-AA3-EV02)</span>
        <h1>Vulneraci&oacute;n de Derechos Laborales: Caso CodeNova Soluciones Digitales S.A.S.</h1>
        <p>Diagn&oacute;stico jur&iacute;dico de incumplimientos, liquidaci&oacute;n estimada de cuant&iacute;as (vigencia 2026) y conclusiones de protecci&oacute;n ciudadana</p>
      </div>
      <div class="banner-meta">
        <b>Karen Yuliana Campo</b><br>
        ADSO &bull; Ficha 3186681<br>
        SENA CTPI Popay&aacute;n, Cauca
      </div>
    </div>

    <div class="sec red">
      <div class="sec-head">
        <h2>1. Derechos de los Trabajadores y Aprendices que NO se Cumplen</h2>
        <span class="sec-tag">6 INCUMPLIMIENTOS GRAVES</span>
      </div>
      <div class="grid3">
        <div class="card">
          <h3>Jornada M&aacute;xima y Horas Extras</h3>
          <p>Turnos de 10&ndash;12 h/d&iacute;a superan la jornada m&aacute;xima semanal de <b>42 h</b> (Ley 2101/2021) y el tope diario de 2 extras sin pago adicional.</p>
          <div class="law">Arts. 158&ndash;168 CST; Ley 2101/2021</div>
        </div>
        <div class="card">
          <h3>Descanso Dominical / Festivo</h3>
          <p>Trabajo habitual en fines de semana sin compensatorio ni pago del recargo dominical vigente del <b>90%</b> en 2026.</p>
          <div class="law">Arts. 172&ndash;179 CST; Ley 2466/2025</div>
        </div>
        <div class="card">
          <h3>Pago Oportuno y M&iacute;nimo Vital</h3>
          <p>Retrasos reiterados en salarios violan el principio de remuneraci&oacute;n puntual, dejando al trabajador sin sustento ni auxilio de transporte.</p>
          <div class="law">Art. 53 C.P.; Arts. 57, 134 CST</div>
        </div>
        <div class="card">
          <h3>Vacaciones y Prestaciones</h3>
          <p>Negaci&oacute;n de 15 d&iacute;as h&aacute;biles anuales de descanso y mora en prima de servicios, cesant&iacute;as (12% intereses) y dotaci&oacute;n.</p>
          <div class="law">Arts. 186, 230, 249, 306 CST</div>
        </div>
        <div class="card">
          <h3>Seguridad Social (EPS / AFP / ARL)</h3>
          <p>Aprendices y auxiliares asumen gastos m&eacute;dicos propios por falta o duda de afiliaci&oacute;n a salud, pensi&oacute;n y riesgos laborales.</p>
          <div class="law">Art. 48 C.P.; Ley 100/1993; Ley 789/2002</div>
        </div>
        <div class="card">
          <h3>Desnaturalizaci&oacute;n del Aprendizaje</h3>
          <p>Aprendices con carga y responsabilidad plena de desarrollador configuran <b>contrato realidad</b>; es nulo excusarse en plazos de clientes.</p>
          <div class="law">Art. 53 C.P.; Arts. 14, 23 y 28 CST</div>
        </div>
      </div>
    </div>

    <div class="sec blue">
      <div class="sec-head">
        <h2>2. Cuant&iacute;as Estimadas de los Derechos Incumplidos (Base 2026: SMLMV $1.750.905 | Aux. Transp. $249.095)</h2>
        <span class="sec-tag">C&Aacute;LCULO NORMATIVO DETALLADO</span>
      </div>
      <div class="cuantias-grid">
        <div class="q-box">
          <h3>A. Auxiliar de Desarrollo (Salario $1.800.000 &bull; Hora ord. $8.571 [÷210 h])</h3>
          <table class="qt">
            <thead><tr><th>Concepto adeudado / omitido</th><th>F&oacute;rmula / Base legal</th><th class="num">Cuant&iacute;a</th></tr></thead>
            <tbody>
              <tr><td><b>Auxilio de transporte</b> (si no se paga)</td><td>Obligatorio &le; 2 SMLMV ($3.501.810)</td><td class="num">$249.095 / mes</td></tr>
              <tr><td><b>Horas extras diurnas (+25%)</b></td><td>Ej. 3 h/d&iacute;a &times; 20 d = 60 h &times; $10.714</td><td class="num">$642.840 / mes</td></tr>
              <tr><td><b>Dominicales diurnos (+90%)</b></td><td>Ej. 2 domingos (14 h) &times; $16.286</td><td class="num">$228.004 / mes</td></tr>
              <tr><td><b>Prima + Cesant&iacute;as (1 mes c/u)</b></td><td>Base ($1.800.000 + $249.095) = $2.049.095</td><td class="num">$4.098.190 / a&ntilde;o</td></tr>
              <tr><td><b>Intereses cesant&iacute;as (12%) + Vacaciones</b></td><td>$245.891 int. + $900.000 (15 d&iacute;as h&aacute;biles)</td><td class="num">$1.145.891 / a&ntilde;o</td></tr>
              <tr><td><b>Sanci&oacute;n moratoria al retiro</b></td><td>1 d&iacute;a de salario ($60.000) por d&iacute;a de mora</td><td class="num">$60.000 / d&iacute;a</td></tr>
            </tbody>
          </table>
        </div>
        <div class="q-box">
          <h3>B. Aprendiz Desnaturalizado y Resumen Mensual / Anual</h3>
          <table class="qt">
            <thead><tr><th>Concepto aplicable</th><th>Criterio jur&iacute;dico</th><th class="num">Cuant&iacute;a</th></tr></thead>
            <tbody>
              <tr><td><b>Diferencia apoyo vs. salario</b></td><td>Nivelaci&oacute;n a $1.800.000 (vs. 75% o 100% SMLMV)</td><td class="num">$49.095&ndash;$486.821/mes</td></tr>
              <tr><td><b>Reembolso gastos m&eacute;dicos</b></td><td>100% facturas m&eacute;dicas + aportes EPS/ARL</td><td class="num">100% soportado</td></tr>
              <tr><td><b>Brecha mensual auxiliar (ej.)</b></td><td>Aux. transp. + extras + dominic. + 1/12 prest.</td><td class="num">~$1.556.946 / mes</td></tr>
              <tr><td><b>Deuda anual estimada (1 aux.)</b></td><td>Sin contar moratoria ni recargo nocturno (+75%)</td><td class="num">~$18.683.352 / a&ntilde;o</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <div class="sec green">
      <div class="sec-head">
        <h2>3. Conclusiones y Ruta de Protecci&oacute;n Ciudadana (CP &ndash; OIT &ndash; CIDH)</h2>
        <span class="sec-tag">EXIGIBILIDAD DE DERECHOS</span>
      </div>
      <div class="concl-grid">
        <div class="c-card">
          <h3>1. Nulidad de la excusa comercial</h3>
          <p>Las entregas a clientes no autorizan violar la jornada de 42 h ni retener salarios: el riesgo del negocio es del empleador (Art. 28 CST) y los m&iacute;nimos son irrenunciables (Art. 53 C.P.).</p>
        </div>
        <div class="c-card">
          <h3>2. Activaci&oacute;n inmediata de defensa</h3>
          <p><b>Derecho de Petici&oacute;n</b> (15 d&iacute;as) para soportes EPS/n&oacute;mina, <b>Acci&oacute;n de Tutela</b> (10 d&iacute;as) por m&iacute;nimo vital/salud y queja ante <b>MinTrabajo</b> + demanda laboral.</p>
        </div>
        <div class="c-card">
          <h3>3. Prevenci&oacute;n colectiva y OIT</h3>
          <p>La organizaci&oacute;n sindical en el sector TI (Convenios 87 y 98 OIT; Art. 39 C.P.) y el cumplimiento legal protegen la salud, reducen la rotaci&oacute;n y aseguran software de calidad.</p>
        </div>
      </div>
    </div>

    <div class="foot">
      <span>Fuente: Constituci&oacute;n Pol&iacute;tica (Arts. 23, 25, 48, 53, 86), CST, Ley 2101/2021 (42 h), Ley 2466/2025, Decreto SMLMV 2026 ($1.750.905) y OIT.</span>
      <span>GA11-210201501-AA3-EV02 &bull; Caso CodeNova S.A.S.</span>
    </div>
    """
    html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
    <style>{CSS}</style></head><body>{cuerpo}</body></html>"""
    tmp_html = os.path.join(CART_DIR, '_cartelera.html')
    out_png = os.path.join(CART_DIR, 'GA11-210201501-AA3-EV02_Cartelera_Digital_CodeNova.png')
    out_jpg = os.path.join(CART_DIR, 'GA11-210201501-AA3-EV02_Cartelera_Digital_CodeNova.jpg')
    with open(tmp_html, 'w', encoding='utf-8') as f:
        f.write(html)
    subprocess.run([
        CHROME, '--headless', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
        '--force-device-scale-factor=2',
        f'--window-size={WIDTH},1900',
        f'--screenshot={out_png}',
        f'file://{tmp_html}',
    ], check=True, capture_output=True)
    os.remove(tmp_html)

    with Image.open(out_png) as im:
        im = im.convert('RGB')
        ancho, altura = im.size
        pixeles = im.load()
        ultima = 0
        for y in range(altura - 1, -1, -1):
            if any(sum(pixeles[x, y]) < 720 for x in range(0, ancho, 6)):
                ultima = y
                break
        objetivo = min(altura, ultima + 30)
        im_rec = im.crop((0, 0, ancho, objetivo))
        im_rec.save(out_png)
        im_rec.save(out_jpg, 'JPEG', quality=95, optimize=True)
        print(f'[OK] Cartelera PNG/JPG: {ancho}x{objetivo}')


if __name__ == '__main__':
    generar()
