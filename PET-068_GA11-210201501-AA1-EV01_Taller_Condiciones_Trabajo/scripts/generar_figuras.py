#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE FIGURAS DEL TALLER DE CONDICIONES DEL TRABAJO
# Evidencia: GA11-210201501-AA1-EV01
# Figuras:
#   1. Mapa conceptual: Trabajo, precarizacion, tercerizacion, deslaboralizacion
#      y su relacion con la dignidad humana.
#   2. Linea de tiempo: Periodos historicos de la produccion y caracteristicas
#      del trabajo (basada en Jose Silvestre Mendez Morales, 1996).
#   3. Dimensiones del trabajo y mecanismos constitucionales/legales de proteccion.
# ==============================================================================

import os
import subprocess
from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
FIG_DIR = os.path.join(BASE_DIR, 'assets', 'figuras')
os.makedirs(FIG_DIR, exist_ok=True)

CHROME = 'google-chrome'
WIDTH = 1040

CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1040px;
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #ffffff;
  color: #0f172a;
  padding: 28px 34px 24px 34px;
}
.head { border-left: 11px solid #16a34a; padding-left: 16px; margin-bottom: 18px; }
.head h1 { font-size: 32px; line-height: 1.15; letter-spacing: -.3px; }
.head p  { font-size: 17.5px; color: #475569; margin-top: 5px; line-height: 1.3; }
.tag {
  display: inline-block; background: #16a34a; color: #fff;
  font-size: 14.5px; font-weight: 700; letter-spacing: 1.2px;
  padding: 4px 13px; border-radius: 999px; margin-bottom: 9px;
}
.foot {
  margin-top: 16px; font-size: 13.5px; color: #64748b;
  border-top: 2px solid #e2e8f0; padding-top: 9px; line-height: 1.35;
}

/* ---------- Figura 1: Mapa Conceptual ---------- */
.mc-wrap { position: relative; }
.mc-top {
  width: 580px; margin: 0 auto;
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
  color: #ffffff; border: 3px solid #16a34a; border-radius: 14px;
  padding: 14px 20px; text-align: center;
  box-shadow: 0 6px 14px rgba(15, 23, 42, .10);
}
.mc-top .lbl {
  font-size: 12px; text-transform: uppercase; letter-spacing: 1.3px;
  color: #86efac; font-weight: 700; margin-bottom: 3px;
}
.mc-top h2 { font-size: 24px; margin-bottom: 4px; }
.mc-top p { font-size: 14.5px; color: #e2e8f0; line-height: 1.32; }

.mc-conn-down {
  display: flex; flex-direction: column; align-items: center; margin: 6px 0;
}
.mc-line-v { width: 3px; height: 14px; background: #16a34a; }
.mc-verb {
  background: #dcfce7; color: #14532d; border: 1.5px solid #16a34a;
  font-size: 13px; font-weight: 700; padding: 3px 12px; border-radius: 999px;
}

.mc-cols {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px;
  margin-top: 6px;
}
.mc-col {
  border: 2.5px solid #cbd5e1; border-radius: 12px; background: #f8fafc;
  padding: 13px 14px; display: flex; flex-direction: column; gap: 8px;
}
.mc-col.red   { border-color: #ef4444; background: #fef2f2; }
.mc-col.amber { border-color: #f59e0b; background: #fffbeb; }
.mc-col.blue  { border-color: #3b82f6; background: #eff6ff; }
.mc-col .pill {
  display: inline-block; align-self: flex-start;
  font-size: 12px; font-weight: 800; letter-spacing: .8px;
  padding: 3px 10px; border-radius: 999px; color: #fff;
}
.mc-col.red   .pill { background: #dc2626; }
.mc-col.amber .pill { background: #d97706; }
.mc-col.blue  .pill { background: #2563eb; }
.mc-col h3 { font-size: 19px; color: #0f172a; line-height: 1.15; }
.mc-col p  { font-size: 14px; color: #334155; line-height: 1.35; }
.mc-sub {
  background: #ffffff; border: 1.5px solid #e2e8f0; border-radius: 8px;
  padding: 8px 10px; font-size: 13.2px; color: #1e293b; line-height: 1.35;
}
.mc-sub b { color: #0f172a; }

.mc-merge {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; margin-top: 6px;
}
.mc-merge-item {
  display: flex; flex-direction: column; align-items: center;
}
.mc-merge-verb {
  background: #fee2e2; color: #991b1b; border: 1.5px solid #ef4444;
  font-size: 12.2px; font-weight: 700; padding: 3px 9px; border-radius: 999px;
  text-align: center;
}

.mc-dignidad {
  margin-top: 6px;
  background: linear-gradient(135deg, #14532d 0%, #166534 100%);
  color: #ffffff; border: 3px solid #22c55e; border-radius: 14px;
  padding: 15px 20px; text-align: center;
}
.mc-dignidad .lbl {
  font-size: 12px; letter-spacing: 1.2px; text-transform: uppercase;
  color: #bbf7d0; font-weight: 700;
}
.mc-dignidad h2 { font-size: 22px; margin: 3px 0 5px 0; }
.mc-dignidad p { font-size: 14.2px; color: #ecfdf5; line-height: 1.35; }

.mc-shield {
  margin-top: 10px; display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px;
}
.mc-shield-card {
  background: #f0fdf4; border: 2px solid #16a34a; border-radius: 10px;
  padding: 10px 13px;
}
.mc-shield-card h4 { font-size: 15px; color: #14532d; margin-bottom: 4px; }
.mc-shield-card p  { font-size: 13.3px; color: #1e293b; line-height: 1.33; }

/* ---------- Figura 2: Linea de Tiempo ---------- */
.tl-list { display: flex; flex-direction: column; gap: 10px; position: relative; }
.tl-item {
  display: flex; gap: 14px; align-items: stretch;
  border: 2.5px solid #cbd5e1; border-radius: 12px; background: #f8fafc;
  padding: 11px 14px;
}
.tl-era {
  flex: 0 0 185px; border-radius: 9px; padding: 10px 11px;
  color: #ffffff; display: flex; flex-direction: column; justify-content: center;
}
.tl-era .num { font-size: 12px; letter-spacing: 1px; font-weight: 700; opacity: .88; }
.tl-era h3 { font-size: 18px; line-height: 1.15; margin: 3px 0; }
.tl-era .epoca { font-size: 12.5px; color: #e2e8f0; line-height: 1.25; }
.tl-era.e1 { background: #334155; }
.tl-era.e2 { background: #0f766e; }
.tl-era.e3 { background: #b45309; }
.tl-era.e4 { background: #7c2d12; }
.tl-era.e5 { background: #1d4ed8; }
.tl-era.e6 { background: #15803d; }

.tl-body {
  flex: 1; display: grid; grid-template-columns: 1fr 1fr; gap: 10px;
  align-items: center;
}
.tl-box {
  background: #ffffff; border: 1.5px solid #e2e8f0; border-radius: 8px;
  padding: 8px 10px; height: 100%;
}
.tl-box b {
  display: block; font-size: 12.5px; color: #14532d;
  text-transform: uppercase; letter-spacing: .5px; margin-bottom: 3px;
}
.tl-box p { font-size: 13.6px; color: #1e293b; line-height: 1.33; }

/* ---------- Figura 3: Dimensiones y Proteccion ---------- */
.dim-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.dim-card {
  border: 2.5px solid #cbd5e1; border-radius: 12px; background: #f8fafc;
  padding: 14px 16px;
}
.dim-card.ant { border-color: #16a34a; }
.dim-card.soc { border-color: #0284c7; }
.dim-card.eco { border-color: #d97706; }
.dim-card.jur { border-color: #7c3aed; }
.dim-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 7px; }
.dim-head h3 { font-size: 19px; color: #0f172a; }
.dim-badge {
  font-size: 12px; font-weight: 800; color: #fff; padding: 3px 10px; border-radius: 999px;
}
.ant .dim-badge { background: #16a34a; }
.soc .dim-badge { background: #0284c7; }
.eco .dim-badge { background: #d97706; }
.jur .dim-badge { background: #7c3aed; }
.dim-card p { font-size: 14px; color: #334155; line-height: 1.36; margin-bottom: 8px; }
.dim-local {
  background: #ffffff; border-left: 4px solid #0f172a; border-radius: 6px;
  padding: 7px 10px; font-size: 13.2px; color: #1e293b; line-height: 1.33;
}
.mec-strip {
  margin-top: 14px; border: 2.5px solid #16a34a; border-radius: 12px;
  background: #f0fdf4; padding: 13px 16px;
}
.mec-strip h3 { font-size: 17.5px; color: #14532d; margin-bottom: 9px; }
.mec-items { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.mec-item {
  background: #ffffff; border: 1.5px solid #bbf7d0; border-radius: 8px;
  padding: 8px 10px;
}
.mec-item b { display: block; font-size: 13.5px; color: #14532d; margin-bottom: 3px; }
.mec-item span { font-size: 12.6px; color: #334155; line-height: 1.3; display: block; }
"""


def _render(nombre, cuerpo, alto=1550):
    html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>{cuerpo}</body></html>"""
    tmp_html = os.path.join(FIG_DIR, f'_{nombre}.html')
    with open(tmp_html, 'w', encoding='utf-8') as f:
        f.write(html)
    out_png = os.path.join(FIG_DIR, f'{nombre}.png')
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
        objetivo = min(altura, ultima + 34)
        if objetivo < altura:
            im.crop((0, 0, ancho, objetivo)).save(out_png)
        print(f'  [OK] {os.path.basename(out_png)} {ancho}x{objetivo}')
    return out_png


def figura_mapa_conceptual():
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 1 &bull; MAPA CONCEPTUAL</span>
      <h1>Trabajo, transformaciones contempor&aacute;neas y dignidad humana</h1>
      <p>Articulaci&oacute;n conceptual frente a los cambios en el mundo del trabajo y sus riesgos sobre los derechos fundamentales</p>
    </div>
    <div class="mc-wrap">
      <div class="mc-top">
        <div class="lbl">Concepto Eje &bull; Derecho Humano Fundamental (Art. 25 C.P.)</div>
        <h2>EL TRABAJO HUMANO</h2>
        <p>Actividad consciente, social y productiva que genera sustento, construye identidad, transforma la naturaleza y exige condiciones de <b>trabajo decente</b> (OIT).</p>
      </div>

      <div class="mc-conn-down">
        <div class="mc-line-v"></div>
        <div class="mc-verb">se ve tensionado en la globalizaci&oacute;n y digitalizaci&oacute;n por tres fen&oacute;menos</div>
        <div class="mc-line-v"></div>
      </div>

      <div class="mc-cols">
        <div class="mc-col red">
          <span class="pill">FEN&Oacute;MENO 1</span>
          <h3>Precarizaci&oacute;n</h3>
          <p>Deterioro de la estabilidad, el ingreso y la protecci&oacute;n social en actividades formales o informales.</p>
          <div class="mc-sub"><b>Manifestaciones en Popay&aacute;n:</b> turnos extensos en comercio y restaurantes sin afiliaci&oacute;n a EPS/ARL, pago por d&iacute;as por debajo del SMMLV, ventas ambulantes y mototaxismo.</div>
          <div class="mc-sub"><b>Efecto:</b> traslada el riesgo econ&oacute;mico y de salud al trabajador y su familia.</div>
        </div>

        <div class="mc-col amber">
          <span class="pill">FEN&Oacute;MENO 2</span>
          <h3>Tercerizaci&oacute;n</h3>
          <p>Delegaci&oacute;n de procesos productivos o misionales a contratistas, temporales o cooperativas intermediarias.</p>
          <div class="mc-sub"><b>Manifestaciones locales:</b> aseo, vigilancia, mensajer&iacute;a o soporte TI contratados v&iacute;a terceros con menores salarios frente al personal de planta.</div>
          <div class="mc-sub"><b>Efecto:</b> fragmenta la responsabilidad patronal y debilita la negociaci&oacute;n colectiva.</div>
        </div>

        <div class="mc-col blue">
          <span class="pill">FEN&Oacute;MENO 3</span>
          <h3>Deslaboralizaci&oacute;n</h3>
          <p>Sustituci&oacute;n del contrato de trabajo subordinado por v&iacute;nculos civiles, comerciales o plataformas digitales.</p>
          <div class="mc-sub"><b>Manifestaciones locales:</b> &oacute;rdenes de prestaci&oacute;n de servicios (OPS) con horario impuesto y repartidores en apps tratados como &laquo;socios aut&oacute;nomos&raquo;.</div>
          <div class="mc-sub"><b>Efecto:</b> excluye prestaciones (prima, cesant&iacute;as, vacaciones) y el fuero del CST.</div>
        </div>
      </div>

      <div class="mc-merge">
        <div class="mc-merge-item"><div class="mc-line-v"></div><div class="mc-merge-verb">invisibiliza derechos y seguridad</div><div class="mc-line-v"></div></div>
        <div class="mc-merge-item"><div class="mc-line-v"></div><div class="mc-merge-verb">diluye responsabilidad del empleador</div><div class="mc-line-v"></div></div>
        <div class="mc-merge-item"><div class="mc-line-v"></div><div class="mc-merge-verb">niega la relaci&oacute;n laboral real</div><div class="mc-line-v"></div></div>
      </div>

      <div class="mc-dignidad">
        <div class="lbl">N&uacute;cleo &Eacute;tico y Constitucional (Art. 1 y Art. 53 C.P.)</div>
        <h2>VULNERACI&Oacute;N O GARANT&Iacute;A DE LA DIGNIDAD HUMANA</h2>
        <p>Cuando el trabajador es tratado como costo prescindible se lesiona su dignidad; cuando rige el <b>contrato realidad</b>, el salario m&iacute;nimo vital y m&oacute;vil, la seguridad social integral y la libertad sindical, el trabajo dignifica la vida.</p>
      </div>

      <div class="mc-shield">
        <div class="mc-shield-card">
          <h4>Mecanismos Jur&iacute;dicos de Protecci&oacute;n (Colombia)</h4>
          <p>Primac&iacute;a de la realidad sobre las formas (Art. 53 C.P.), Derecho de Petici&oacute;n (Art. 23), Acci&oacute;n de Tutela (Art. 86), inspecci&oacute;n ante MinTrabajo y demanda ordinaria laboral.</p>
        </div>
        <div class="mc-shield-card">
          <h4>Pilares de Trabajo Decente (OIT)</h4>
          <p>1) Empleo productivo y remuneraci&oacute;n justa, 2) Derechos fundamentales en el trabajo, 3) Protecci&oacute;n social integral y 4) Di&aacute;logo social y organizaci&oacute;n sindical.</p>
        </div>
      </div>
    </div>
    <div class="foot">Fuente: Elaboraci&oacute;n propia con base en el Componente Formativo SENA &laquo;Derechos fundamentales del trabajo&raquo;, lectura &laquo;Cambios en el mundo del trabajo&raquo;, C.P. 1991 y CST.</div>
    """
    return _render('figura_1_mapa_conceptual_trabajo', cuerpo, alto=1450)


def figura_linea_tiempo():
    periodos = [
        ('e1', 'PERIODO 1', 'Comunidad Primitiva', 'Prehistoria hasta ~4000 a.C.',
         'Instrumentos rústicos de piedra, hueso y madera; caza, pesca, recolección y agricultura incipiente de subsistencia.',
         'Propiedad colectiva de los medios, ayuda mutua, división natural del trabajo por edad y sexo; ausencia de clases sociales y de explotación.'),
        ('e2', 'PERIODO 2', 'Modo Asiático de Producción', 'Antigüedad oriental (Egipto, Mesopotamia, China)',
         'Agricultura de regadío, canales y obras monumentales que exigían coordinación técnica colectiva a gran escala.',
         'Régimen despótico-tributario: propiedad comunal de la tierra subordinada a un Estado central que exigía tributos en trabajo y especie.'),
        ('e3', 'PERIODO 3', 'Esclavismo', 'Antigüedad clásica (Grecia, Roma, hasta s. V d.C.)',
         'Metalurgia del hierro y bronce, agricultura extensiva, comercio marítimo y separación entre trabajo manual e intelectual.',
         'Propiedad privada sobre los medios y sobre el productor (el esclavo); trabajo forzado sin derechos, remuneración ni libertad personal.'),
        ('e4', 'PERIODO 4', 'Feudalismo', 'Edad Media europea (s. V – s. XV)',
         'Arado de hierro, molinos hidráulicos y de viento, talleres artesanales organizados en gremios (maestros, oficiales, aprendices).',
         'Propiedad señorial de la tierra; siervos de la gleba ligados al feudo obligados a pagar renta en trabajo (corvea), especie o dinero.'),
        ('e5', 'PERIODO 5', 'Capitalismo (Mercantil, Industrial y Digital)', 'Siglo XVI a la actualidad',
         'Revolución Industrial (máquina de vapor, fábrica), taylorismo-fordismo, automatización, TIC e inteligencia artificial.',
         'Propiedad privada del capital y trabajo asalariado formalmente libre; surgimiento de sindicatos y derecho laboral (OIT), hoy tensionado por plataformas y tercerización.'),
        ('e6', 'PERIODO 6', 'Socialismo y Economías Mixtas Contemporáneas', 'Siglo XX – XXI (Debate histórico y trabajo decente)',
         'Industria avanzada, planificación tecnológica y economía del conocimiento orientada a bienes públicos y sostenibilidad.',
         'Propiedad social/estatal en el modelo socialista clásico («según su trabajo»); en democracias sociales actuales, coexistencia de mercado con Estado Social de Derecho.'),
    ]
    items = ''
    for cls, num, tit, epoca, fuerzas, relaciones in periodos:
        items += f"""
        <div class="tl-item">
          <div class="tl-era {cls}">
            <span class="num">{num}</span>
            <h3>{tit}</h3>
            <span class="epoca">{epoca}</span>
          </div>
          <div class="tl-body">
            <div class="tl-box"><b>Fuerzas productivas</b><p>{fuerzas}</p></div>
            <div class="tl-box"><b>Relaciones y condiciones del trabajo</b><p>{relaciones}</p></div>
          </div>
        </div>"""

    cuerpo = f"""
    <div class="head">
      <span class="tag">FIGURA 2 &bull; L&Iacute;NEA DE TIEMPO HIST&Oacute;RICA</span>
      <h1>Periodos hist&oacute;ricos de la producci&oacute;n y evoluci&oacute;n del trabajo</h1>
      <p>S&iacute;ntesis cronol&oacute;gica de los modos de producci&oacute;n y su impacto en la condici&oacute;n humana del trabajador</p>
    </div>
    <div class="tl-list">{items}</div>
    <div class="foot">Fuente: Elaboraci&oacute;n propia basada en M&eacute;ndez Morales, Jos&eacute; Silvestre (1996). <i>Fundamentos de Econom&iacute;a</i> (3.&ordf; ed.), Cap. II &laquo;Sistemas hist&oacute;ricos de organizaci&oacute;n econ&oacute;mica&raquo;, McGraw-Hill.</div>
    """
    return _render('figura_2_linea_tiempo_produccion', cuerpo, alto=1550)


def figura_dimensiones_proteccion():
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 3 &bull; DIMENSIONES Y PROTECCI&Oacute;N CIUDADANA</span>
      <h1>Las cuatro dimensiones del trabajo y mecanismos de defensa en Popay&aacute;n</h1>
      <p>De la comprensi&oacute;n integral del trabajo a la selecci&oacute;n pr&aacute;ctica de herramientas normativas en Colombia</p>
    </div>
    <div class="dim-grid">
      <div class="dim-card ant">
        <div class="dim-head"><h3>1. Dimensi&oacute;n Antropol&oacute;gica</h3><span class="dim-badge">SER HUMANO</span></div>
        <p>El trabajo es expresi&oacute;n creativa de la conciencia humana, fuente de dignidad, autonom&iacute;a y sentido de vida; no es un objeto ni una mercanc&iacute;a.</p>
        <div class="dim-local"><b>En nuestra comunidad:</b> el orgullo del maestro pizzero, la artesana de empanadas de pipi&aacute;n o la desarrolladora ADSO que construye soluciones &uacute;tiles desde Popay&aacute;n.</div>
      </div>
      <div class="dim-card soc">
        <div class="dim-head"><h3>2. Dimensi&oacute;n Sociol&oacute;gica</h3><span class="dim-badge">HECHO SOCIAL</span></div>
        <p>Articula la cooperaci&oacute;n humana, los v&iacute;nculos familiares, la organizaci&oacute;n sindical, la equidad de g&eacute;nero y la movilidad social territorial.</p>
        <div class="dim-local"><b>En nuestra comunidad:</b> redes de apoyo familiar en micronegocios de barrios como La Esmeralda y Alfonso L&oacute;pez, y asociaciones de trabajadores y aprendices.</div>
      </div>
      <div class="dim-card eco">
        <div class="dim-head"><h3>3. Dimensi&oacute;n Econ&oacute;mica</h3><span class="dim-badge">VALOR Y SUSTENTO</span></div>
        <p>Produce bienes y servicios, dinamiza el mercado regional y asegura ingresos sostenibles para la reproducci&oacute;n digna de la familia.</p>
        <div class="dim-local"><b>En nuestra comunidad:</b> comercio (22% del empleo urbano), servicios universitarios y salud, acopio agr&iacute;cola caucano y digitalizaci&oacute;n de pymes locales.</div>
      </div>
      <div class="dim-card jur">
        <div class="dim-head"><h3>4. Dimensi&oacute;n Jur&iacute;dica</h3><span class="dim-badge">DERECHO Y LEY</span></div>
        <p>Conjunto de principios constitucionales, leyes laborales (CST) y convenios de la OIT que equilibran la asimetr&iacute;a entre empleador y trabajador.</p>
        <div class="dim-local"><b>En nuestra comunidad:</b> exigencia de contrato escrito, afiliaci&oacute;n al Sistema de Seguridad Social Integral y protecci&oacute;n contra despido injustificado o acoso (Ley 1010/2006).</div>
      </div>
    </div>

    <div class="mec-strip">
      <h3>Mecanismos de protecci&oacute;n para el ejercicio de la ciudadan&iacute;a laboral (R&uacute;brica IE-GA11-210201501-AA1-EV01)</h3>
      <div class="mec-items">
        <div class="mec-item"><b>Derecho de Petici&oacute;n</b><span>Art. 23 C.P. y Ley 1755/2015: solicitar certificaciones, liquidaci&oacute;n o pagos de n&oacute;mina en 15 d&iacute;as h&aacute;biles.</span></div>
        <div class="mec-item"><b>Acci&oacute;n de Tutela</b><span>Art. 86 C.P.: protecci&oacute;n inmediata (10 d&iacute;as) ante vulneraci&oacute;n del m&iacute;nimo vital, fuero materno o salud.</span></div>
        <div class="mec-item"><b>Contrato Realidad</b><span>Art. 53 C.P. y Art. 23 CST: si hay subordinaci&oacute;n, horario y salario, prima la realidad sobre una OPS civil.</span></div>
        <div class="mec-item"><b>Inspecci&oacute;n MinTrabajo</b><span>Queja administrativa, conciliaci&oacute;n laboral y demanda ordinaria para exigir prestaciones y seguridad social.</span></div>
      </div>
    </div>
    <div class="foot">Fuente: Encuentro formativo SENA &laquo;Dimensiones del trabajo&raquo;, Constituci&oacute;n Pol&iacute;tica de Colombia (Arts. 23, 25, 39, 53, 86), CST y Convenios OIT.</div>
    """
    return _render('figura_3_dimensiones_mecanismos_proteccion', cuerpo, alto=1150)


def main():
    print('=== GENERANDO FIGURAS GA11-210201501-AA1-EV01 ===')
    figura_mapa_conceptual()
    figura_linea_tiempo()
    figura_dimensiones_proteccion()
    print('=== FIGURAS COMPLETADAS ===')


if __name__ == '__main__':
    main()
