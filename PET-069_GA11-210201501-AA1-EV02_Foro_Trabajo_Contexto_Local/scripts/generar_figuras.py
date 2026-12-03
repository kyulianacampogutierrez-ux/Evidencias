#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE FIGURAS DEL FORO: CARACTERÍSTICAS DEL TRABAJO EN CONTEXTO LOCAL
# Evidencia: GA11-210201501-AA1-EV02
# Figuras:
#   1. Storyboard del sociodrama: caso de precarización, tercerización y
#      deslaboralización en Popayán, Cauca, con alternativas de solución.
#   2. Arquitectura del texto argumentativo y articulación con la OIT / C.P.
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

/* ---------- Figura 1: Storyboard Sociodrama ---------- */
.sb-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.sb-card {
  border: 2.5px solid #cbd5e1; border-radius: 13px; background: #f8fafc;
  padding: 14px 16px; display: flex; flex-direction: column; gap: 8px;
}
.sb-card.s1 { border-color: #dc2626; background: #fef2f2; }
.sb-card.s2 { border-color: #d97706; background: #fffbeb; }
.sb-card.s3 { border-color: #2563eb; background: #eff6ff; }
.sb-card.s4 { border-color: #16a34a; background: #f0fdf4; }

.sb-top { display: flex; justify-content: space-between; align-items: center; }
.sb-badge {
  font-size: 12px; font-weight: 800; color: #fff; padding: 3px 10px;
  border-radius: 999px; letter-spacing: .7px;
}
.s1 .sb-badge { background: #dc2626; }
.s2 .sb-badge { background: #d97706; }
.s3 .sb-badge { background: #2563eb; }
.s4 .sb-badge { background: #16a34a; }
.sb-time { font-size: 12.5px; font-weight: 700; color: #475569; }
.sb-card h3 { font-size: 18.5px; color: #0f172a; line-height: 1.18; }
.sb-card p { font-size: 13.8px; color: #334155; line-height: 1.35; }
.sb-quote {
  background: #ffffff; border-left: 4px solid #0f172a; border-radius: 6px;
  padding: 8px 10px; font-size: 13.2px; color: #1e293b; font-style: italic;
  line-height: 1.33;
}
.sb-norma {
  background: #ffffff; border: 1.5px solid #e2e8f0; border-radius: 7px;
  padding: 7px 10px; font-size: 12.8px; color: #0f172a; line-height: 1.32;
}
.sb-norma b { color: #14532d; }

/* ---------- Figura 2: Arquitectura Texto Argumentativo ---------- */
.ta-tesis {
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
  color: #ffffff; border: 3px solid #16a34a; border-radius: 13px;
  padding: 15px 18px; margin-bottom: 14px;
}
.ta-tesis .lbl {
  font-size: 12px; letter-spacing: 1.1px; text-transform: uppercase;
  color: #86efac; font-weight: 700; margin-bottom: 4px;
}
.ta-tesis h2 { font-size: 20px; margin-bottom: 5px; line-height: 1.22; }
.ta-tesis p { font-size: 14.2px; color: #e2e8f0; line-height: 1.35; }

.ta-args { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 14px; }
.ta-arg {
  border: 2px solid #cbd5e1; border-radius: 11px; background: #f8fafc;
  padding: 12px 13px;
}
.ta-arg .num {
  display: inline-block; background: #14532d; color: #fff; font-size: 11.5px;
  font-weight: 800; padding: 2px 9px; border-radius: 999px; margin-bottom: 6px;
}
.ta-arg h3 { font-size: 16.5px; color: #0f172a; margin-bottom: 5px; line-height: 1.2; }
.ta-arg p { font-size: 13.4px; color: #334155; line-height: 1.35; }

.ta-contra {
  display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 14px;
}
.ta-box {
  border: 2px solid #f59e0b; background: #fffbeb; border-radius: 11px;
  padding: 12px 14px;
}
.ta-box.ref { border-color: #16a34a; background: #f0fdf4; }
.ta-box h4 { font-size: 15px; color: #0f172a; margin-bottom: 5px; }
.ta-box p  { font-size: 13.4px; color: #334155; line-height: 1.35; }

.ta-concl {
  background: #14532d; color: #ffffff; border-radius: 11px; padding: 13px 18px;
}
.ta-concl h3 { font-size: 16.5px; color: #bbf7d0; margin-bottom: 4px; }
.ta-concl p  { font-size: 13.8px; color: #ecfdf5; line-height: 1.36; }
"""


def _render(nombre, cuerpo, alto=1350):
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


def figura_sociodrama():
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 1 &bull; STORYBOARD DEL SOCIODRAMA</span>
      <h1>&laquo;El turno invisible en la Ciudad Blanca&raquo; (Popay&aacute;n, Cauca)</h1>
      <p>Representaci&oacute;n de un caso real de comercio gastron&oacute;mico y domicilios con precarizaci&oacute;n, tercerizaci&oacute;n y deslaboralizaci&oacute;n</p>
    </div>
    <div class="sb-grid">
      <div class="sb-card s1">
        <div class="sb-top"><span class="sb-badge">ESCENA 1 &bull; PRECARIZACI&Oacute;N</span><span class="sb-time">00:00 &ndash; 00:55</span></div>
        <h3>El turno verbal de 11 horas en cocina y caja</h3>
        <p><b>Contexto:</b> Valeria (22 a&ntilde;os, estudiante nocturna en Popay&aacute;n) trabaja en un restaurante comercial atendiendo pedidos sin contrato escrito, ganando $35.000 por turno sin EPS ni ARL.</p>
        <div class="sb-quote">&laquo;Si faltas hoy por fiebre no te pago el d&iacute;a y ma&ntilde;ana llamo a otra muchacha; aqu&iacute; todos estamos por necesidad.&raquo;</div>
        <div class="sb-norma"><b>Derecho vulnerado:</b> Art. 25 y Art. 53 C.P. (salario m&iacute;nimo vital, jornada m&aacute;xima, descanso y seguridad social integral).</div>
      </div>

      <div class="sb-card s2">
        <div class="sb-top"><span class="sb-badge">ESCENA 2 &bull; TERCERIZACI&Oacute;N</span><span class="sb-time">00:55 &ndash; 01:45</span></div>
        <h3>La cadena de intermediarios sin responsable</h3>
        <p><b>Contexto:</b> Don Mateo (aseo y log&iacute;stica) es vinculado por una empresa temporal externa para tareas permanentes del local, con salario menor al de planta y pagos retrasados.</p>
        <div class="sb-quote">&laquo;El restaurante dice que le reclame a la temporal, y la temporal dice que el restaurante no le ha girado.&raquo;</div>
        <div class="sb-norma"><b>Derecho vulnerado:</b> Arts. 34 y 35 CST (responsabilidad solidaria del beneficiario frente a intermediarios ilegales).</div>
      </div>

      <div class="sb-card s3">
        <div class="sb-top"><span class="sb-badge">ESCENA 3 &bull; DESLABORALIZACI&Oacute;N</span><span class="sb-time">01:45 &ndash; 02:40</span></div>
        <h3>El repartidor &laquo;socio aut&oacute;nomo&raquo; y la OPS encubierta</h3>
        <p><b>Contexto:</b> Camilo reparte domicilios en moto bajo horario impuesto y sanciones algor&iacute;tmicas, mientras Karen (soporte TI) recibe una OPS pese a cumplir horario y jefe directo.</p>
        <div class="sb-quote">&laquo;T&uacute; no eres empleado, eres colaborador independiente; asume tu gasolina, tu SOAT y tus aportes.&raquo;</div>
        <div class="sb-norma"><b>Derecho vulnerado:</b> Principio de primac&iacute;a de la realidad sobre las formas (Art. 53 C.P. y Art. 23 CST).</div>
      </div>

      <div class="sb-card s4">
        <div class="sb-top"><span class="sb-badge">ESCENA 4 &bull; CIUDADAN&Iacute;A ACTIVA</span><span class="sb-time">02:40 &ndash; 03:40</span></div>
        <h3>Alternativas de soluci&oacute;n y mecanismos de defensa</h3>
        <p><b>Acci&oacute;n colectiva:</b> El grupo se asesora en la Direcci&oacute;n Territorial Cauca del MinTrabajo, radica derecho de petici&oacute;n y formaliza su propuesta de trabajo decente.</p>
        <div class="sb-quote">&laquo;La formalizaci&oacute;n y el di&aacute;logo social no quiebran al comercio local: reducen la rotaci&oacute;n y protegen la dignidad humana.&raquo;</div>
        <div class="sb-norma"><b>Mecanismos aplicados:</b> Contrato Realidad, Derecho de Petici&oacute;n (Art. 23), Tutela (Art. 86) y asociaci&oacute;n sindical (Art. 39).</div>
      </div>
    </div>
    <div class="foot">Fuente: Guion grupal del sociodrama &laquo;El turno invisible en la Ciudad Blanca&raquo; &bull; Evidencia GA11-210201501-AA1-EV02 &bull; SENA CTPI Popay&aacute;n.</div>
    """
    return _render('figura_1_sociodrama_caso_popayan', cuerpo, alto=1200)


def figura_texto_argumentativo():
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 2 &bull; ESTRUCTURA DEL TEXTO ARGUMENTATIVO</span>
      <h1>&iquest;Contribuye el trabajo en Popay&aacute;n a la dignidad humana?</h1>
      <p>Mapa l&oacute;gico de tesis, argumentos normativos y emp&iacute;ricos, refutaci&oacute;n y s&iacute;ntesis (Anexo Construcci&oacute;n Texto Argumentativo)</p>
    </div>

    <div class="ta-tesis">
      <div class="lbl">Tesis Central del Grupo</div>
      <h2>El trabajo en Popay&aacute;n contribuye parcialmente a la dignidad humana, pero su potencial emancipador se ve fracturado por la informalidad, la tercerizaci&oacute;n y la deslaboralizaci&oacute;n.</h2>
      <p>Mientras el empleo formal institucional y el talento tecnol&oacute;gico fortalecen proyectos de vida, las formas precarias del comercio y las plataformas reproducen vulnerabilidad econ&oacute;mica y desprotecci&oacute;n jur&iacute;dica.</p>
    </div>

    <div class="ta-args">
      <div class="ta-arg">
        <span class="num">ARGUMENTO 1 &bull; NORMATIVO</span>
        <h3>Brecha entre Constituci&oacute;n y pr&aacute;ctica local</h3>
        <p>El Art. 25 C.P. y los 4 pilares de Trabajo Decente de la OIT exigen ingreso justo, seguridad social y di&aacute;logo social; sin embargo, los acuerdos verbales sin EPS/ARL en el comercio local niegan este mandato.</p>
      </div>
      <div class="ta-arg">
        <span class="num">ARGUMENTO 2 &bull; EMP&Iacute;RICO (DANE)</span>
        <h3>Dualidad del mercado laboral payan&eacute;s</h3>
        <p>Con ~22% de ocupaci&oacute;n en comercio/reparaci&oacute;n y alta proporci&oacute;n de micronegocios familiares (EMICRON), la ausencia de contratos estables golpea especialmente a mujeres y j&oacute;venes que inician su vida laboral.</p>
      </div>
      <div class="ta-arg">
        <span class="num">ARGUMENTO 3 &bull; MOVILIDAD TI</span>
        <h3>Oportunidad ADSO y alerta ante la OPS</h3>
        <p>La formaci&oacute;n tecnol&oacute;gica SENA impulsa movilidad social en Popay&aacute;n, siempre que se evite encubrir la subordinaci&oacute;n de desarrolladores y soportes bajo contratos civiles de prestaci&oacute;n de servicios.</p>
      </div>
    </div>

    <div class="ta-contra">
      <div class="ta-box">
        <h4>Contraargumento frecuente en el entorno</h4>
        <p>&laquo;En ciudades peque&ntilde;as como Popay&aacute;n es preferible cualquier trabajo informal sin prestaciones antes que el desempleo, porque formalizar encarece los negocios.&raquo;</p>
      </div>
      <div class="ta-box ref">
        <h4>Refutaci&oacute;n fundamentada</h4>
        <p>La precariedad no es soluci&oacute;n al desempleo: traslada al sistema p&uacute;blico de salud y a las familias el costo de accidentes y vejez sin pensi&oacute;n, mientras destruye productividad y consumo local.</p>
      </div>
    </div>

    <div class="ta-concl">
      <h3>Conclusi&oacute;n propositiva</h3>
      <p>Solo mediante ciudadan&iacute;a laboral activa, educaci&oacute;n en derechos (Derecho de Petici&oacute;n, Tutela, Contrato Realidad), asociatividad sindical y apoyo estatal a la formalizaci&oacute;n de pymes en Popay&aacute;n, el trabajo volver&aacute; a ser garant&iacute;a plena de dignidad humana.</p>
    </div>
    <div class="foot">Fuente: Elaboraci&oacute;n grupal conforme al anexo &laquo;Construcci&oacute;n-Texto-argumentativo&raquo; &bull; Videos OIT y SENA &laquo;Derecho al trabajo digno&raquo; &bull; Gu&iacute;a 11.</div>
    """
    return _render('figura_2_arquitectura_texto_argumentativo', cuerpo, alto=1200)


def main():
    print('=== GENERANDO FIGURAS GA11-210201501-AA1-EV02 ===')
    figura_sociodrama()
    figura_texto_argumentativo()
    print('=== FIGURAS COMPLETADAS ===')


if __name__ == '__main__':
    main()
