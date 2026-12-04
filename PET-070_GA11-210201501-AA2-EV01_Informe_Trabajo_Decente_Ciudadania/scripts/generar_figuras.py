#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE FIGURAS DEL INFORME SOBRE TRABAJO DECENTE Y CIUDADANÍA LABORAL
# Evidencia: GA11-210201501-AA2-EV01
# Figuras:
#   1. Trabajo decente, trabajo digno y ciudadanía laboral (OIT / Giraldo-Zuluaga).
#   2. Contrato de trabajo, prestaciones sociales y solución de conflictos (CST).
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
.top-dual { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 14px; }
.box-dark {
  background: #0f172a; color: #fff; border: 2.5px solid #16a34a;
  border-radius: 13px; padding: 14px 16px;
}
.box-dark.green { background: #14532d; border-color: #22c55e; }
.box-dark .lbl {
  font-size: 12px; text-transform: uppercase; letter-spacing: 1px;
  color: #86efac; font-weight: 700; margin-bottom: 4px;
}
.box-dark h2 { font-size: 20px; margin-bottom: 6px; }
.box-dark p  { font-size: 13.8px; color: #e2e8f0; line-height: 1.36; }

.pilares {
  border: 2.5px solid #cbd5e1; border-radius: 13px; background: #f8fafc;
  padding: 13px 16px; margin-bottom: 14px;
}
.pilares h3 { font-size: 17.5px; color: #14532d; margin-bottom: 10px; }
.pil-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.pil {
  background: #ffffff; border: 1.8px solid #bbf7d0; border-top: 5px solid #16a34a;
  border-radius: 9px; padding: 9px 11px;
}
.pil b { display: block; font-size: 14px; color: #0f172a; margin-bottom: 4px; }
.pil span { font-size: 12.8px; color: #334155; line-height: 1.32; display: block; }

.ciud-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.ciud-card {
  border: 2.5px solid #2563eb; background: #eff6ff; border-radius: 12px;
  padding: 13px 15px;
}
.ciud-card.col { border-color: #7c3aed; background: #f5f3ff; }
.ciud-card h3 { font-size: 17.5px; color: #0f172a; margin-bottom: 6px; }
.ciud-card p  { font-size: 13.5px; color: #1e293b; line-height: 1.36; }

/* ---------- Figura 2 ---------- */
.cst-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 14px; }
.cst-elem {
  border: 2.5px solid #16a34a; background: #f0fdf4; border-radius: 12px;
  padding: 12px 14px;
}
.cst-elem .num {
  display: inline-block; background: #16a34a; color: #fff; font-size: 11.5px;
  font-weight: 800; padding: 2px 9px; border-radius: 999px; margin-bottom: 6px;
}
.cst-elem h3 { font-size: 17px; color: #0f172a; margin-bottom: 5px; }
.cst-elem p  { font-size: 13.4px; color: #334155; line-height: 1.35; }

.reglas-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 14px; }
.regla-box {
  border: 2px solid #cbd5e1; background: #f8fafc; border-radius: 12px;
  padding: 12px 15px;
}
.regla-box h3 { font-size: 16.8px; color: #14532d; margin-bottom: 6px; }
.regla-box ul { padding-left: 18px; font-size: 13.3px; color: #1e293b; line-height: 1.38; }
.regla-box li { margin-bottom: 4px; }

.conf-strip {
  background: #0f172a; color: #fff; border: 2.5px solid #22c55e;
  border-radius: 12px; padding: 13px 16px;
}
.conf-strip h3 { font-size: 17px; color: #86efac; margin-bottom: 8px; }
.conf-cols { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.conf-step {
  background: rgba(255, 255, 255, .08); border: 1px solid rgba(255, 255, 255, .2);
  border-radius: 8px; padding: 8px 10px;
}
.conf-step b { display: block; font-size: 13.2px; color: #ffffff; margin-bottom: 3px; }
.conf-step span { font-size: 12.4px; color: #cbd5e1; line-height: 1.3; display: block; }
"""


def _render(nombre, cuerpo, alto=1250):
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


def figura_trabajo_decente():
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 1 &bull; MARCO CONCEPTUAL OIT Y CIUDADAN&Iacute;A LABORAL</span>
      <h1>Trabajo decente, trabajo digno y derechos en el trabajo</h1>
      <p>Convergencia entre los est&aacute;ndares internacionales de la OIT, la Constituci&oacute;n de 1991 y la ciudadan&iacute;a laboral activa</p>
    </div>

    <div class="top-dual">
      <div class="box-dark">
        <div class="lbl">Est&aacute;ndar Internacional &bull; OIT</div>
        <h2>TRABAJO DECENTE</h2>
        <p>Ocupaci&oacute;n productiva con ingreso justo, seguridad en el lugar de trabajo, protecci&oacute;n social para la familia, desarrollo personal e igualdad de trato y participaci&oacute;n.</p>
      </div>
      <div class="box-dark green">
        <div class="lbl">Mandato Constitucional &bull; Arts. 1 y 25 C.P.</div>
        <h2>TRABAJO DIGNO</h2>
        <p>Supera el criterio m&iacute;nimo de empleo: sit&uacute;a la <b>dignidad humana</b> en el centro, prohibiendo tratar la labor humana como mercanc&iacute;a y exigiendo autonom&iacute;a y justicia social.</p>
      </div>
    </div>

    <div class="pilares">
      <h3>Cuatro Pilares Estrat&eacute;gicos del Trabajo Decente (OIT)</h3>
      <div class="pil-grid">
        <div class="pil"><b>1. Empleo Productivo</b><span>Oportunidades estables y remuneraci&oacute;n vital suficiente para el sustento familiar.</span></div>
        <div class="pil"><b>2. Derechos Laborales</b><span>Cumplimiento de normas nacionales, libertad sindical y no discriminaci&oacute;n.</span></div>
        <div class="pil"><b>3. Protecci&oacute;n Social</b><span>Cobertura integral en salud (EPS), pensiones (AFP), riesgos (ARL) y bienestar.</span></div>
        <div class="pil"><b>4. Di&aacute;logo Social</b><span>Concertaci&oacute;n tripartita entre Estado, empleadores y organizaciones sindicales.</span></div>
      </div>
    </div>

    <div class="ciud-grid">
      <div class="ciud-card">
        <h3>Derechos Individuales (Relaci&oacute;n Bilateral)</h3>
        <p>Protegen directamente a cada trabajador: salario m&iacute;nimo vital y m&oacute;vil, jornada m&aacute;xima, descansos y vacaciones, prima, cesant&iacute;as, protecci&oacute;n contra acoso (Ley 1010/2006) y contrato realidad.</p>
      </div>
      <div class="ciud-card col">
        <h3>Derechos Colectivos (Poder Asociativo)</h3>
        <p>Equilibran la asimetr&iacute;a frente al empleador mediante organizaci&oacute;n sindical (Art. 39 C.P.), negociaci&oacute;n de convenciones colectivas (Art. 55) y derecho de huelga (Art. 56; Convenios 87 y 98 OIT).</p>
      </div>
    </div>

    <div class="foot">Fuente: Elaboraci&oacute;n propia con base en OIT (1998/2022), Giraldo-Zuluaga (2015), Constituci&oacute;n Pol&iacute;tica de Colombia y Componente Formativo SENA.</div>
    """
    return _render('figura_1_trabajo_decente_ciudadania', cuerpo, alto=1200)


def figura_contrato_conflictos():
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 2 &bull; DERECHO LABORAL INDIVIDUAL Y CONFLICTOS</span>
      <h1>Contrato de trabajo, prestaciones y rutas de soluci&oacute;n (CST)</h1>
      <p>S&iacute;ntesis normativa para exigir obligaciones econ&oacute;micas, sociales y resolver conflictos de manera pac&iacute;fica y legal</p>
    </div>

    <div class="cst-row">
      <div class="cst-elem">
        <span class="num">ELEMENTO 1 &bull; ART. 23 CST</span>
        <h3>Actividad Personal</h3>
        <p>El trabajador realiza la labor por s&iacute; mismo, de manera directa y no delegable en un tercero sin autorizaci&oacute;n.</p>
      </div>
      <div class="cst-elem">
        <span class="num">ELEMENTO 2 &bull; ART. 23 CST</span>
        <h3>Continuada Subordinaci&oacute;n</h3>
        <p>Facultad del empleador para impartir &oacute;rdenes sobre modo, tiempo o cantidad de trabajo y aplicar reglamentos.</p>
      </div>
      <div class="cst-elem">
        <span class="num">ELEMENTO 3 &bull; ART. 23 CST</span>
        <h3>Salario (Retribuci&oacute;n)</h3>
        <p>Compensaci&oacute;n econ&oacute;mica peri&oacute;dica por el servicio. Si concurren los 3 elementos, existe contrato realidad (verbal o escrito).</p>
      </div>
    </div>

    <div class="reglas-grid">
      <div class="regla-box">
        <h3>Garant&iacute;as Econ&oacute;micas y Reglas Protectoras</h3>
        <ul>
          <li><b>Salario en especie (Art. 129 CST):</b> prohibido el 100% en mercanc&iacute;as; tope m&aacute;ximo del <b>30%</b> si devenga 1 SMMLV (50% en salarios superiores).</li>
          <li><b>L&iacute;mite al <i>ius variandi</i>:</b> el jefe no puede desmejorar salario, categor&iacute;a ni dignidad tras firmar el contrato.</li>
          <li><b>Prestaciones sociales:</b> prima (1 mes/a&ntilde;o), cesant&iacute;as (1 mes/a&ntilde;o), intereses (12%), dotaci&oacute;n y auxilio de transporte.</li>
          <li><b>Descansos y seguridad social:</b> 15 d&iacute;as h&aacute;biles de vacaciones, EPS, AFP, ARL y Caja de Compensaci&oacute;n.</li>
        </ul>
      </div>
      <div class="regla-box">
        <h3>Evaluaci&oacute;n de Mecanismos de Protecci&oacute;n</h3>
        <ul>
          <li><b>Derecho de Petici&oacute;n (Art. 23 C.P.):</b> eficaz para obtener pruebas, desprendibles y liquidaci&oacute;n en 15 d&iacute;as h&aacute;biles.</li>
          <li><b>Conciliaci&oacute;n en MinTrabajo:</b> v&iacute;a r&aacute;pida y gratuita para recuperar acreencias sin litigar a&ntilde;os.</li>
          <li><b>Acci&oacute;n de Tutela (Art. 86 C.P.):</b> resoluci&oacute;n en 10 d&iacute;as para proteger m&iacute;nimo vital, salud o fuero materno.</li>
          <li><b>Proceso Ordinario Laboral:</b> necesario para declarar contrato realidad sobre OPS y condenar a indemnizaci&oacute;n moratoria (Art. 65 CST).</li>
        </ul>
      </div>
    </div>

    <div class="conf-strip">
      <h3>Estrategia Escalonada de Soluci&oacute;n de Conflictos y Negociaci&oacute;n</h3>
      <div class="conf-cols">
        <div class="conf-step"><b>1. Documentaci&oacute;n</b><span>Reunir pruebas de subordinaci&oacute;n, turnos, desprendibles y testigos.</span></div>
        <div class="conf-step"><b>2. Di&aacute;logo Directo</b><span>Solicitud escrita respetuosa o pliego colectivo de peticiones (Art. 432 CST).</span></div>
        <div class="conf-step"><b>3. Mediaci&oacute;n</b><span>Comit&eacute; de Convivencia, arreglo directo o audiencia ante Inspector de Trabajo.</span></div>
        <div class="conf-step"><b>4. V&iacute;a Judicial</b><span>Tutela inmediata (derechos fundamentales) o demanda ordinaria laboral.</span></div>
      </div>
    </div>

    <div class="foot">Fuente: C&oacute;digo Sustantivo del Trabajo de Colombia (Arts. 23, 24, 37, 65, 129, 186, 230, 249, 306, 432), Cartilla Derecho Laboral Individual CEIPA y C.P. 1991.</div>
    """
    return _render('figura_2_contrato_prestaciones_conflictos', cuerpo, alto=1200)


def main():
    print('=== GENERANDO FIGURAS GA11-210201501-AA2-EV01 ===')
    figura_trabajo_decente()
    figura_contrato_conflictos()
    print('=== FIGURAS COMPLETADAS ===')


if __name__ == '__main__':
    main()
