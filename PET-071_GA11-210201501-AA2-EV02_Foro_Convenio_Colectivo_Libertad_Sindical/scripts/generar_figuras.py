#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE FIGURAS DEL FORO: CONVENIO COLECTIVO Y LIBERTAD SINDICAL
# Evidencia: GA11-210201501-AA2-EV02
# Figuras:
#   1. Libertad sindical, clasificación de sindicatos (Art. 356 CST) y barreras.
#   2. Convenio colectivo de trabajo, conflictos laborales y rutas de solución.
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
.head h1 { font-size: 31px; line-height: 1.15; letter-spacing: -.3px; }
.head p  { font-size: 17px; color: #475569; margin-top: 5px; line-height: 1.3; }
.tag {
  display: inline-block; background: #16a34a; color: #fff;
  font-size: 14.5px; font-weight: 700; letter-spacing: 1.2px;
  padding: 4px 13px; border-radius: 999px; margin-bottom: 9px;
}
.foot {
  margin-top: 16px; font-size: 13.5px; color: #64748b;
  border-top: 2px solid #e2e8f0; padding-top: 9px; line-height: 1.35;
}

/* ---------- Figura 1 ---------- */
.hero-dark {
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
  color: #fff; border: 3px solid #16a34a; border-radius: 13px;
  padding: 14px 18px; margin-bottom: 14px;
}
.hero-dark .lbl {
  font-size: 12px; color: #86efac; font-weight: 700;
  letter-spacing: 1px; text-transform: uppercase; margin-bottom: 4px;
}
.hero-dark h2 { font-size: 20px; margin-bottom: 5px; }
.hero-dark p  { font-size: 13.8px; color: #e2e8f0; line-height: 1.35; }

.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 11px; margin-bottom: 14px; }
.tipo-card {
  border: 2px solid #16a34a; background: #f0fdf4; border-radius: 11px;
  padding: 11px 12px;
}
.tipo-card .b {
  display: inline-block; background: #14532d; color: #fff; font-size: 11px;
  font-weight: 800; padding: 2px 8px; border-radius: 999px; margin-bottom: 5px;
}
.tipo-card h3 { font-size: 15.8px; color: #0f172a; margin-bottom: 5px; line-height: 1.18; }
.tipo-card p  { font-size: 12.8px; color: #334155; line-height: 1.33; }

.bar-box {
  border: 2.5px solid #dc2626; background: #fef2f2; border-radius: 12px;
  padding: 13px 16px;
}
.bar-box h3 { font-size: 17px; color: #991b1b; margin-bottom: 9px; }
.bar-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 9px; }
.bar-item {
  background: #ffffff; border: 1.5px solid #fecaca; border-radius: 8px;
  padding: 8px 9px;
}
.bar-item b { display: block; font-size: 12.8px; color: #991b1b; margin-bottom: 3px; }
.bar-item span { display: block; font-size: 12px; color: #334155; line-height: 1.28; }

/* ---------- Figura 2 ---------- */
.conv-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 14px; }
.conv-card {
  border: 2.5px solid #2563eb; background: #eff6ff; border-radius: 12px;
  padding: 13px 15px;
}
.conv-card.alt { border-color: #16a34a; background: #f0fdf4; }
.conv-card h3 { font-size: 17.5px; color: #0f172a; margin-bottom: 7px; }
.conv-card ul { padding-left: 18px; font-size: 13.4px; color: #1e293b; line-height: 1.38; }
.conv-card li { margin-bottom: 4px; }

.ruta-box {
  border: 2.5px solid #cbd5e1; background: #f8fafc; border-radius: 12px;
  padding: 13px 16px; margin-bottom: 14px;
}
.ruta-box h3 { font-size: 17.5px; color: #14532d; margin-bottom: 10px; }
.ruta-steps { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.r-step {
  background: #ffffff; border: 1.8px solid #cbd5e1; border-top: 5px solid #0f172a;
  border-radius: 9px; padding: 9px 11px;
}
.r-step.g { border-top-color: #16a34a; }
.r-step b { display: block; font-size: 13.5px; color: #0f172a; margin-bottom: 4px; }
.r-step span { display: block; font-size: 12.6px; color: #334155; line-height: 1.32; }

.norma-strip {
  background: #0f172a; color: #ffffff; border-radius: 12px;
  padding: 12px 16px; border: 2px solid #22c55e;
}
.norma-strip h3 { font-size: 16px; color: #86efac; margin-bottom: 5px; }
.norma-strip p  { font-size: 13.3px; color: #e2e8f0; line-height: 1.36; }
"""


def _render(nombre, cuerpo, alto=1200):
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


def figura_libertad_sindical():
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 1 &bull; LIBERTAD SINDICAL Y ORGANIZACI&Oacute;N</span>
      <h1>Libertad sindical, tipos de sindicatos y barreras actuales</h1>
      <p>Garant&iacute;a constitucional (Art. 39 C.P. / Convenio 87 OIT), clasificaci&oacute;n legal en Colombia (Art. 356 CST) y retos frente a la precarizaci&oacute;n</p>
    </div>

    <div class="hero-dark">
      <div class="lbl">Definici&oacute;n y Marco de Protecci&oacute;n &bull; Bloque de Constitucionalidad (Art. 93 C.P.)</div>
      <h2>LIBERTAD SINDICAL: DERECHO HUMANO FUNDAMENTAL</h2>
      <p>Facultad de todo trabajador para constituir organizaciones sindicales sin autorizaci&oacute;n previa, afiliarse o retirarse libremente, redactar sus estatutos, negociar convenciones colectivas y ejercer la huelga sin injerencia ni represalias (Convenios 87, 98, 151 y 154 OIT; Arts. 38, 39, 55 y 56 C.P.; Art. 200 C. Penal).</p>
    </div>

    <div class="grid4">
      <div class="tipo-card">
        <span class="b">ART. 356 CST</span>
        <h3>1. De Empresa</h3>
        <p>Agrupa trabajadores de varias profesiones u oficios que laboran en una misma compa&ntilde;&iacute;a o instituci&oacute;n.</p>
      </div>
      <div class="tipo-card">
        <span class="b">ART. 356 CST</span>
        <h3>2. De Industria o Rama</h3>
        <p>Re&uacute;ne trabajadores de diversas empresas dedicadas a una misma actividad econ&oacute;mica (ej. comercio, TI, alimentos).</p>
      </div>
      <div class="tipo-card">
        <span class="b">ART. 356 CST</span>
        <h3>3. Gremiales</h3>
        <p>Agrupa personas de una misma profesi&oacute;n, oficio o especialidad aunque trabajen en empresas distintas.</p>
      </div>
      <div class="tipo-card">
        <span class="b">ART. 356 CST</span>
        <h3>4. De Oficios Varios</h3>
        <p>Re&uacute;ne oficios dis&iacute;miles en municipios donde no hay al menos 25 trabajadores de una misma actividad.</p>
      </div>
    </div>

    <div class="bar-box">
      <h3>Factores que debilitan la sindicalizaci&oacute;n en Colombia y Popay&aacute;n</h3>
      <div class="bar-grid">
        <div class="bar-item"><b>Tercerizaci&oacute;n</b><span>Fragmenta la plantilla en contratistas distintos y diluye al empleador real.</span></div>
        <div class="bar-item"><b>Trabajo a destajo</b><span>Alarga jornadas por unidad producida y dificulta reuniones sindicales.</span></div>
        <div class="bar-item"><b>OPS / Servicios</b><span>Niega la calidad de trabajador subordinado y excluye la negociaci&oacute;n.</span></div>
        <div class="bar-item"><b>Desempleo</b><span>Presiona al silencio por miedo a perder el ingreso en un mercado estrecho.</span></div>
        <div class="bar-item"><b>T&eacute;rmino fijo</b><span>Genera temor a la no renovaci&oacute;n del contrato ante cualquier afiliaci&oacute;n.</span></div>
      </div>
    </div>

    <div class="foot">Fuente: Constituci&oacute;n Pol&iacute;tica de Colombia (Arts. 39, 55, 56, 93), C&oacute;digo Sustantivo del Trabajo (Arts. 353&ndash;374), Convenios 87 y 98 OIT y Componente Formativo SENA.</div>
    """
    return _render('figura_1_libertad_sindical_clasificacion', cuerpo, alto=1200)


def figura_convenio_conflictos():
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 2 &bull; CONVENIO COLECTIVO Y CONFLICTOS</span>
      <h1>Convenio colectivo, conflictos y rutas de negociaci&oacute;n</h1>
      <p>Estructura de la convenci&oacute;n colectiva (Art. 467 CST), tipos de conflicto laboral y etapas legales de concertaci&oacute;n</p>
    </div>

    <div class="conv-cols">
      <div class="conv-card alt">
        <h3>Elementos del Convenio Colectivo</h3>
        <ul>
          <li><b>Sujetos legitimados:</b> uno o varios sindicatos/federaciones y uno o varios empleadores o asociaciones patronales.</li>
          <li><b>Contenido normativo:</b> escalas salariales, jornada, recargos, auxilios, bienestar y seguridad ocupacional.</li>
          <li><b>Contenido obligacional:</b> permisos y fueros sindicales, comit&eacute;s paritarios y mecanismos de seguimiento.</li>
          <li><b>Formalidad y dep&oacute;sito:</b> escrito por triplicado y dep&oacute;sito ante el Ministerio del Trabajo en los 15 d&iacute;as siguientes (Art. 469 CST).</li>
        </ul>
      </div>
      <div class="conv-card">
        <h3>Naturaleza del Conflicto de Trabajo</h3>
        <ul>
          <li><b>Conflicto jur&iacute;dico (de derecho):</b> discute la interpretaci&oacute;n o incumplimiento de una norma o contrato vigente (resuelve el juez laboral).</li>
          <li><b>Conflicto econ&oacute;mico (de intereses):</b> busca crear o mejorar condiciones mediante un pliego de peticiones (resuelve la negociaci&oacute;n colectiva).</li>
          <li><b>Funci&oacute;n de la huelga (Art. 56 C.P.):</b> suspensi&oacute;n pac&iacute;fica y temporal tras agotar el arreglo directo; no busca apoderarse de la empresa sino equilibrar la mesa.</li>
        </ul>
      </div>
    </div>

    <div class="ruta-box">
      <h3>Etapas Legales de Negociaci&oacute;n Colectiva y Soluci&oacute;n de Conflictos (CST)</h3>
      <div class="ruta-steps">
        <div class="r-step g"><b>1. Pliego de Peticiones</b><span>Aprobado en asamblea sindical y presentado al empleador (Art. 432 CST); activa el fuero circunstancial.</span></div>
        <div class="r-step g"><b>2. Arreglo Directo</b><span>Conversaciones en mesa durante 20 d&iacute;as calendario (prorrogables 20 d&iacute;as m&aacute;s, Art. 434 CST).</span></div>
        <div class="r-step"><b>3. Decisi&oacute;n Colectiva</b><span>Si no hay acuerdo total, los trabajadores votan en asamblea entre huelga legal o tribunal de arbitramento.</span></div>
        <div class="r-step"><b>4. Convenci&oacute;n o Laudo</b><span>Se firma convenci&oacute;n colectiva o se expide laudo arbitral obligatorio con efectos sobre contratos vigentes.</span></div>
      </div>
    </div>

    <div class="norma-strip">
      <h3>Importancia de la OIT y de la Organizaci&oacute;n Sindical para la Democracia</h3>
      <p>La OIT fija est&aacute;ndares internacionales vinculantes y supervisa su cumplimiento tripartito; los sindicatos democratizan la empresa, reducen la desigualdad salarial, fortalecen la ciudadan&iacute;a deliberante y consolidan la paz social.</p>
    </div>

    <div class="foot">Fuente: C&oacute;digo Sustantivo del Trabajo (Arts. 432&ndash;484), Convenios 98 y 154 OIT, Constituci&oacute;n Pol&iacute;tica de Colombia y Gu&iacute;a de Aprendizaje 11.</div>
    """
    return _render('figura_2_convenio_colectivo_conflictos', cuerpo, alto=1200)


def main():
    print('=== GENERANDO FIGURAS GA11-210201501-AA2-EV02 ===')
    figura_libertad_sindical()
    figura_convenio_conflictos()
    print('=== FIGURAS COMPLETADAS ===')


if __name__ == '__main__':
    main()
