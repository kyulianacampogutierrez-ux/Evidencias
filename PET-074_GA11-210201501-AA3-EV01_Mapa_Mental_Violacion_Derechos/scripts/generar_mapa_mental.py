#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE MAPA MENTAL: VIOLACIÓN DE DERECHOS DEL TRABAJO (OIT - CIDH - CP)
# Evidencia: GA11-210201501-AA3-EV01
# Construye 2 láminas horizontales HD (dentro del máximo de 2 hojas de la Guía):
#   1. Mapa mental radial con ramas curvas SVG (Tony Buzan / Anexo SENA).
#   2. Lluvia de ideas, devenir histórico y rutas de activación OIT - CIDH - CP.
# ==============================================================================

import os
import subprocess
from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
MAP_DIR = os.path.join(BASE_DIR, 'assets', 'mapas')
os.makedirs(MAP_DIR, exist_ok=True)

CHROME = 'google-chrome'
WIDTH = 1440

CSS_COMMON = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1440px;
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #ffffff;
  color: #0f172a;
  padding: 24px 30px 20px 30px;
}
.head {
  display: flex; justify-content: space-between; align-items: center;
  border-left: 11px solid #16a34a; padding-left: 16px; margin-bottom: 14px;
}
.tag {
  display: inline-block; background: #16a34a; color: #fff;
  font-size: 12.5px; font-weight: 800; letter-spacing: 1px;
  padding: 3px 12px; border-radius: 999px; margin-bottom: 5px;
}
.head h1 { font-size: 28px; line-height: 1.15; color: #0f172a; }
.head p  { font-size: 15px; color: #475569; margin-top: 3px; }
.meta {
  text-align: right; font-size: 13px; color: #334155;
  background: #f0fdf4; border: 1.5px solid #bbf7d0; border-radius: 10px;
  padding: 8px 13px; line-height: 1.35;
}
.meta b { color: #14532d; }
.foot {
  margin-top: 10px; font-size: 12.5px; color: #64748b;
  border-top: 2px solid #e2e8f0; padding-top: 7px;
  display: flex; justify-content: space-between;
}

/* ---------- Hoja 1: Mapa Mental Radial ---------- */
.canvas {
  position: relative; width: 1380px; height: 820px;
  background: radial-gradient(circle at center, #f8fafc 0%, #ffffff 72%);
  border: 2px solid #e2e8f0; border-radius: 16px; overflow: hidden;
}
.canvas svg {
  position: absolute; inset: 0; width: 1380px; height: 820px; z-index: 1;
}
.node-center {
  position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%);
  width: 300px; z-index: 3; text-align: center;
  background: linear-gradient(135deg, #0f172a 0%, #14532d 100%);
  color: #ffffff; border: 4px solid #22c55e; border-radius: 999px;
  padding: 22px 20px; box-shadow: 0 10px 24px rgba(15, 23, 42, .18);
}
.node-center .k { font-size: 11px; letter-spacing: 1px; color: #86efac; font-weight: 800; text-transform: uppercase; }
.node-center h2 { font-size: 20px; line-height: 1.18; margin: 4px 0; }
.node-center p  { font-size: 12.5px; color: #e2e8f0; line-height: 1.3; }

.branch {
  position: absolute; z-index: 2; width: 410px;
  background: #ffffff; border: 2.5px solid #cbd5e1; border-radius: 13px;
  padding: 11px 14px; box-shadow: 0 4px 12px rgba(15, 23, 42, .06);
}
.branch .b-head {
  display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;
}
.branch h3 { font-size: 16px; color: #0f172a; }
.branch .pill {
  font-size: 10.5px; font-weight: 800; color: #fff; padding: 2px 9px; border-radius: 999px;
}
.branch ul { padding-left: 16px; font-size: 12.4px; color: #334155; line-height: 1.34; }
.branch li { margin-bottom: 3px; }
.branch li b { color: #0f172a; }

.b-tl { left: 20px; top: 20px; border-color: #7c3aed; background: #faf5ff; }
.b-tl .pill { background: #7c3aed; }

.b-tr { right: 20px; top: 20px; border-color: #0284c7; background: #f0f9ff; }
.b-tr .pill { background: #0284c7; }

.b-ml { left: 16px; top: 295px; width: 380px; border-color: #d97706; background: #fffbeb; }
.b-ml .pill { background: #d97706; }

.b-mr { right: 16px; top: 295px; width: 380px; border-color: #16a34a; background: #f0fdf4; }
.b-mr .pill { background: #16a34a; }

.b-bl { left: 20px; bottom: 18px; border-color: #dc2626; background: #fef2f2; }
.b-bl .pill { background: #dc2626; }

.b-br { right: 20px; bottom: 18px; border-color: #0f766e; background: #f0fdfa; }
.b-br .pill { background: #0f766e; }

/* ---------- Hoja 2: Lluvia de Ideas, Historia y Rutas ---------- */
.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 14px; }
.idea-card {
  border: 2px solid #cbd5e1; border-top: 5px solid #16a34a; border-radius: 11px;
  background: #f8fafc; padding: 12px 14px;
}
.idea-card.blue { border-top-color: #2563eb; }
.idea-card.purp { border-top-color: #7c3aed; }
.idea-card h3 { font-size: 16.5px; color: #0f172a; margin-bottom: 6px; }
.idea-card p, .idea-card li { font-size: 13px; color: #334155; line-height: 1.36; }
.idea-card ul { padding-left: 17px; }

.hist-bar {
  border: 2px solid #0f172a; border-radius: 12px; background: #0f172a; color: #fff;
  padding: 12px 16px; margin-bottom: 14px;
}
.hist-bar h2 { font-size: 17px; color: #86efac; margin-bottom: 9px; }
.hist-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 9px; }
.h-step {
  background: rgba(255, 255, 255, .08); border: 1px solid rgba(255, 255, 255, .2);
  border-radius: 8px; padding: 8px 10px;
}
.h-step b { display: block; font-size: 12.8px; color: #ffffff; margin-bottom: 3px; }
.h-step span { display: block; font-size: 12px; color: #cbd5e1; line-height: 1.3; }

.rutas-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 11px; }
.ruta {
  border: 2px solid #16a34a; background: #f0fdf4; border-radius: 11px; padding: 11px 13px;
}
.ruta.b { border-color: #2563eb; background: #eff6ff; }
.ruta.a { border-color: #d97706; background: #fffbeb; }
.ruta.r { border-color: #dc2626; background: #fef2f2; }
.ruta h3 { font-size: 15px; color: #0f172a; margin-bottom: 5px; }
.ruta ol { padding-left: 17px; font-size: 12.4px; color: #1e293b; line-height: 1.34; }
.ruta li { margin-bottom: 3px; }
"""


def _render(nombre, cuerpo, alto=980):
    html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
    <style>{CSS_COMMON}</style></head><body>{cuerpo}</body></html>"""
    tmp_html = os.path.join(MAP_DIR, f'_{nombre}.html')
    out_png = os.path.join(MAP_DIR, f'{nombre}.png')
    with open(tmp_html, 'w', encoding='utf-8') as f:
        f.write(html)
    subprocess.run([
        CHROME, '--headless', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
        '--force-device-scale-factor=2',
        f'--window-size={WIDTH},{alto}',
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
        if objetivo < altura:
            im.crop((0, 0, ancho, objetivo)).save(out_png)
        print(f'  [OK] {os.path.basename(out_png)} {ancho}x{objetivo}')
    return out_png


def mapa_hoja_1():
    svg = """
    <svg viewBox="0 0 1380 820" xmlns="http://www.w3.org/2000/svg">
      <!-- Ramas curvas orgánicas desde el centro (690,410) -->
      <path d="M 555 370 C 480 280, 450 180, 430 140" fill="none" stroke="#7c3aed" stroke-width="6" stroke-linecap="round"/>
      <path d="M 825 370 C 900 280, 930 180, 950 140" fill="none" stroke="#0284c7" stroke-width="6" stroke-linecap="round"/>
      <path d="M 540 410 C 470 410, 435 395, 396 390" fill="none" stroke="#d97706" stroke-width="6" stroke-linecap="round"/>
      <path d="M 840 410 C 910 410, 945 395, 984 390" fill="none" stroke="#16a34a" stroke-width="6" stroke-linecap="round"/>
      <path d="M 555 450 C 480 540, 450 640, 430 680" fill="none" stroke="#dc2626" stroke-width="6" stroke-linecap="round"/>
      <path d="M 825 450 C 900 540, 930 640, 950 680" fill="none" stroke="#0f766e" stroke-width="6" stroke-linecap="round"/>
    </svg>
    """
    cuerpo = f"""
    <div class="head">
      <div>
        <span class="tag">HOJA 1 DE 2 &bull; MAPA MENTAL RADIAL</span>
        <h1>Violaci&oacute;n de Derechos del Trabajo: Sistemas de Protecci&oacute;n (OIT &ndash; CIDH &ndash; CP)</h1>
        <p>Articulaci&oacute;n de normas internacionales, interamericanas y constitucionales junto con acciones ciudadanas y colectivas en Colombia</p>
      </div>
      <div class="meta"><b>Karen Yuliana Campo</b><br>ADSO &bull; Ficha 3186681<br>SENA CTPI Popay&aacute;n</div>
    </div>

    <div class="canvas">
      {svg}
      <div class="node-center">
        <div class="k">N&uacute;cleo Central</div>
        <h2>VIOLACI&Oacute;N DE DERECHOS DEL TRABAJO</h2>
        <p>Sistemas y acciones de protecci&oacute;n: <b>OIT &bull; CIDH &bull; CP</b> para restituir la dignidad humana</p>
      </div>

      <div class="branch b-tl">
        <div class="b-head"><h3>1. Sistema Universal: OIT</h3><span class="pill">ONU &bull; GINEBRA</span></div>
        <ul>
          <li><b>Normas:</b> Convenios fundamentales (87, 98, 29, 105, 138, 182, 100, 111, 155, 187) y recomendaciones.</li>
          <li><b>Reclamaci&oacute;n (Art. 24):</b> presentada por sindicatos o empleadores ante incumplimiento estatal de un convenio ratificado.</li>
          <li><b>Queja (Art. 26) y CLS:</b> investigaci&oacute;n del <b>Comit&eacute; de Libertad Sindical</b> por represalias o violencia antisindical.</li>
          <li><b>Control CEACR:</b> observaciones p&uacute;blicas anuales al Estado colombiano.</li>
        </ul>
      </div>

      <div class="branch b-tr">
        <div class="b-head"><h3>2. Sistema Interamericano: CIDH</h3><span class="pill">OEA &bull; SAN SALVADOR</span></div>
        <ul>
          <li><b>Normas:</b> Convenci&oacute;n Americana (Pacto de San Jos&eacute;), <b>Protocolo de San Salvador</b> (Arts. 6, 7 y 8) y Declaraci&oacute;n Americana.</li>
          <li><b>Peticiones individuales:</b> denuncias ante la CIDH tras agotar recursos internos en Colombia (o por retardo injustificado).</li>
          <li><b>Medidas Cautelares:</b> protecci&oacute;n urgente ante riesgo grave a la vida o integridad de l&iacute;deres laborales.</li>
          <li><b>Corte IDH:</b> sentencias vinculantes de reparaci&oacute;n y no repetici&oacute;n.</li>
        </ul>
      </div>

      <div class="branch b-ml">
        <div class="b-head"><h3>3. Sistema Nacional: Constituci&oacute;n (CP)</h3><span class="pill">COLOMBIA 1991</span></div>
        <ul>
          <li><b>Mandato (Arts. 1, 25 y 53):</b> trabajo digno, salario vital, estabilidad, seguridad social y primac&iacute;a de la realidad.</li>
          <li><b>Bloque (Art. 93):</b> convenios OIT y tratados de DD.HH. tienen jerarqu&iacute;a constitucional.</li>
          <li><b>Libertad colectiva (Arts. 39, 55, 56):</b> asociaci&oacute;n sindical, negociaci&oacute;n y huelga.</li>
          <li><b>C&oacute;digo Sustantivo (CST):</b> contrato realidad e inspecci&oacute;n MinTrabajo.</li>
        </ul>
      </div>

      <div class="branch b-mr">
        <div class="b-head"><h3>4. Acciones Ciudadanas Directas</h3><span class="pill">ACTIVACI&Oacute;N INMEDIATA</span></div>
        <ul>
          <li><b>Derecho de Petici&oacute;n (Art. 23 CP):</b> exigir pagos, liquidaci&oacute;n o certificaciones (respuesta en <b>15 d&iacute;as h&aacute;biles</b>, Ley 1755/2015).</li>
          <li><b>Acci&oacute;n de Tutela (Art. 86 CP):</b> amparo en <b>10 d&iacute;as h&aacute;biles</b> por m&iacute;nimo vital, salud, embarazo o fuero sindical.</li>
          <li><b>MinTrabajo / Juez Laboral:</b> audiencia de conciliaci&oacute;n, multa patronal y demanda de contrato realidad.</li>
        </ul>
      </div>

      <div class="branch b-bl">
        <div class="b-head"><h3>5. Devenir Hist&oacute;rico y Origen</h3><span class="pill">CONQUISTA SOCIAL</span></div>
        <ul>
          <li><b>Revoluci&oacute;n Industrial:</b> jornadas de 14&ndash;16 h e indignidad impulsan la organizaci&oacute;n obrera.</li>
          <li><b>Hitos clave:</b> Tratado de Versalles y <b>OIT (1919)</b>, Declaraci&oacute;n Universal <b>DUDH Art. 23 (1948)</b>, Constituci&oacute;n de 1991 y <b>SST OIT 2022</b>.</li>
          <li><b>Sujetos obligados:</b> empleadores, intermediarios solidarios y el Estado como garante.</li>
        </ul>
      </div>

      <div class="branch b-br">
        <div class="b-head"><h3>6. Sindicato y Conflicto Colectivo</h3><span class="pill">ARTS. 359&ndash;451 CST</span></div>
        <ul>
          <li><b>Crear sindicato:</b> m&iacute;nimo <b>25 trabajadores</b>, asamblea constitutiva, estatutos y dep&oacute;sito ante MinTrabajo en 5 d&iacute;as h&aacute;biles (nace con personer&iacute;a autom&aacute;tica).</li>
          <li><b>Conflicto colectivo:</b> aprobar <b>pliego de peticiones</b> en asamblea, presentarlo (activa fuero circunstancial) y agotar 20+20 d&iacute;as de arreglo directo.</li>
          <li><b>Cierre:</b> convenci&oacute;n colectiva, huelga pac&iacute;fica o arbitramento.</li>
        </ul>
      </div>
    </div>

    <div class="foot">
      <span>Fuente: Gu&iacute;a 11 (GA11-210201501-AA3-EV01), Anexo Construcci&oacute;n Mapa Mental, C.P. 1991, CST, OIT y Sistema Interamericano (CIDH).</span>
      <span>GA11-210201501-AA3-EV01</span>
    </div>
    """
    return _render('hoja_1_mapa_mental_proteccion', cuerpo, alto=980)


def mapa_hoja_2():
    cuerpo = """
    <div class="head">
      <div>
        <span class="tag">HOJA 2 DE 2 &bull; LLUVIA DE IDEAS, HISTORIA Y RUTAS PR&Aacute;CTICAS</span>
        <h1>Fundamento Hist&oacute;rico de los Derechos del Trabajo y Activaci&oacute;n de Sistemas</h1>
        <p>S&iacute;ntesis de la lluvia de ideas, hitos en la l&iacute;nea del tiempo (IE-GA11-210201501-AA3-EV01) y pasos concretos de defensa</p>
      </div>
      <div class="meta"><b>Karen Yuliana Campo</b><br>Popay&aacute;n, Cauca<br>SENA CTPI &bull; Ficha 3186681</div>
    </div>

    <div class="grid3">
      <div class="idea-card">
        <h3>&iquest;En qu&eacute; consiste el derecho del trabajo?</h3>
        <p>Es el conjunto de derechos humanos irrenunciables que garantizan que toda persona labore en condiciones dignas, con ingreso vital, jornada justa, seguridad social integral, descanso, salud ocupacional y libertad sindical, evitando ser tratada como mercanc&iacute;a.</p>
      </div>
      <div class="idea-card blue">
        <h3>&iquest;C&oacute;mo surgi&oacute; hist&oacute;ricamente?</h3>
        <p>No fue un regalo espont&aacute;neo: surgi&oacute; de la movilizaci&oacute;n social y sindical frente a la explotaci&oacute;n de la Revoluci&oacute;n Industrial, consolid&aacute;ndose en normas internacionales (OIT 1919, DUDH 1948) y constituciones sociales como la colombiana de 1991.</p>
      </div>
      <div class="idea-card purp">
        <h3>&iquest;Ante qui&eacute;n se exige su cumplimiento?</h3>
        <ul>
          <li><b>Nivel local/nacional:</b> empleador directo o solidario, Comit&eacute; de Convivencia, MinTrabajo (Direcci&oacute;n Territorial Cauca), Jueces Laborales y Jueces de Tutela.</li>
          <li><b>Nivel internacional:</b> Comit&eacute; de Libertad Sindical de la OIT y Comisi&oacute;n/Corte Interamericana (CIDH).</li>
        </ul>
      </div>
    </div>

    <div class="hist-bar">
      <h2>Devenir hist&oacute;rico de los derechos humanos y fundamentales en el trabajo (L&iacute;nea de tiempo)</h2>
      <div class="hist-grid">
        <div class="h-step"><b>1760&ndash;1886 &bull; Luchas Obreras</b><span>Revoluci&oacute;n Industrial, jornadas extenuantes, m&aacute;rtires de Chicago y conquista de la jornada de 8 horas.</span></div>
        <div class="h-step"><b>1919 &bull; Creaci&oacute;n de la OIT</b><span>Tratado de Versalles: el trabajo deja de ser mercanc&iacute;a; nace el tripartismo y los primeros convenios.</span></div>
        <div class="h-step"><b>1948&ndash;1966 &bull; DUDH y PIDESC</b><span>ONU consagra el derecho al trabajo digno, salario equitativo, sindicatos y huelga (Art. 23 DUDH; Art. 8 PIDESC).</span></div>
        <div class="h-step"><b>1991 &bull; Constituci&oacute;n Colombia</b><span>Estado Social de Derecho (Arts. 25, 39, 53, 55, 56, 86 y 93): tutela e incorporaci&oacute;n de convenios OIT.</span></div>
        <div class="h-step"><b>1998&ndash;2022 &bull; Declaraci&oacute;n OIT</b><span>5 principios fundamentales universales: asociaci&oacute;n, no trabajo forzoso/infantil, no discriminaci&oacute;n y SST (2022).</span></div>
      </div>
    </div>

    <div class="rutas-grid">
      <div class="ruta">
        <h3>Paso a paso: Derecho de Petici&oacute;n</h3>
        <ol>
          <li>Identificar destinatario (empleador o entidad) y hechos claros.</li>
          <li>Citar Art. 23 C.P. y Ley 1755/2015 solicitando pagos o soportes.</li>
          <li>Radicar con firma y copia sellada o correo electr&oacute;nico trazable.</li>
          <li>Esperar respuesta de fondo en m&aacute;ximo <b>15 d&iacute;as h&aacute;biles</b>.</li>
        </ol>
      </div>
      <div class="ruta r">
        <h3>Paso a paso: Acci&oacute;n de Tutela</h3>
        <ol>
          <li>Verificar afectaci&oacute;n urgente (m&iacute;nimo vital, salud, embarazo o sindicato).</li>
          <li>Redactar hechos, pruebas y derechos vulnerados (sin abogado).</li>
          <li>Presentar ante cualquier juez (Art. 86 C.P. / Decreto 2591/1991).</li>
          <li>Fallo obligatorio en m&aacute;ximo <b>10 d&iacute;as h&aacute;biles</b>.</li>
        </ol>
      </div>
      <div class="ruta b">
        <h3>Paso a paso: Crear Sindicato</h3>
        <ol>
          <li>Reunir m&iacute;nimo <b>25 trabajadores</b> (de empresa, rama o gremio).</li>
          <li>Celebrar asamblea de fundaci&oacute;n, elegir junta y aprobar estatutos.</li>
          <li>Comunicar al empleador (activa fuero de fundadores, Art. 406 CST).</li>
          <li>Depositar acta y estatutos en MinTrabajo en <b>5 d&iacute;as h&aacute;biles</b>.</li>
        </ol>
      </div>
      <div class="ruta a">
        <h3>Paso a paso: Pliego y OIT/CIDH</h3>
        <ol>
          <li>Aprobar <b>pliego de peticiones</b> en asamblea y radicarlo (fuero circunstancial).</li>
          <li>Negociar en arreglo directo (20+20 d&iacute;as) y firmar convenci&oacute;n.</li>
          <li>Si persiste violaci&oacute;n estatal o antisindical: elevar queja al <b>CLS-OIT</b>.</li>
          <li>Ante riesgo grave o denegaci&oacute;n de justicia: petici&oacute;n y medida cautelar ante <b>CIDH</b>.</li>
        </ol>
      </div>
    </div>

    <div class="foot">
      <span>Fuente: Elaboraci&oacute;n propia con base en Componente Formativo SENA &laquo;Derechos fundamentales del trabajo&raquo;, C.P. 1991, CST, OIT y CIDH.</span>
      <span>GA11-210201501-AA3-EV01</span>
    </div>
    """
    return _render('hoja_2_lluvia_ideas_y_rutas', cuerpo, alto=980)


def main():
    print('=== GENERANDO MAPA MENTAL GA11-210201501-AA3-EV01 ===')
    mapa_hoja_1()
    mapa_hoja_2()
    print('=== MAPA MENTAL COMPLETADO ===')


if __name__ == '__main__':
    main()
