#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE FIGURAS TÉCNICAS DEL DOCUMENTO DE AJUSTES AL PROCESO
# Evidencia: GA11-220501098-AA3-EV01
# Los gráficos se construyen con el diagnóstico del proceso documentado en
# GA11-220501098-AA1-EV04 y los resultados medidos en GA11-220501098-AA2-EV01.
# Formato horizontal con tipografía calibrada para insertarse a 16.2 cm de ancho.
# ==============================================================================

import os
import subprocess

from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
FIG_DIR = os.path.join(BASE_DIR, 'assets', 'figuras')

CHROME = 'google-chrome'
WIDTH = 1040

CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1040px;
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #ffffff; color: #0f172a;
  padding: 30px 34px 22px 34px;
}
.head { border-left: 11px solid #16a34a; padding-left: 16px; margin-bottom: 18px; }
.head h1 { font-size: 34px; line-height: 1.14; letter-spacing: -.3px; }
.head p  { font-size: 20px; color: #475569; margin-top: 5px; line-height: 1.28; }
.tag {
  display: inline-block; background: #16a34a; color: #fff;
  font-size: 16px; font-weight: 700; letter-spacing: 1.2px;
  padding: 4px 13px; border-radius: 999px; margin-bottom: 10px;
}
.foot { margin-top: 14px; font-size: 14px; color: #64748b;
        border-top: 2px solid #e2e8f0; padding-top: 9px; line-height: 1.3; }

/* ---------- Figura 1: secuencias en dos columnas ---------- */
.dos { display: flex; gap: 18px; align-items: flex-start; }
.bloque {
  flex: 1; border: 3px solid #e2e8f0; border-radius: 14px;
  padding: 14px 15px; background: #f8fafc;
}
.bloque.tobe { background: #f0fdf4; border-color: #16a34a; }
.bloque h2 { font-size: 21px; margin-bottom: 2px; line-height: 1.2; }
.bloque .sub { font-size: 14.5px; color: #64748b; margin-bottom: 10px; line-height: 1.25; }
.step {
  display: flex; align-items: center; gap: 9px;
  font-size: 16.5px; font-weight: 600; color: #334155;
  background: #fff; border: 2px solid #cbd5e1; border-radius: 7px;
  padding: 5px 9px; margin-bottom: 5px; line-height: 1.18;
}
.step .num {
  flex: 0 0 24px; height: 24px; border-radius: 50%;
  background: #94a3b8; color: #fff; font-size: 14px; font-weight: 800;
  display: flex; align-items: center; justify-content: center;
}
.tobe .step { border-color: #86efac; }
.tobe .step .num { background: #16a34a; }
.gate {
  font-size: 14.5px; font-weight: 700; color: #15803d;
  background: #dcfce7; border-left: 5px solid #16a34a;
  border-radius: 4px; padding: 4px 9px; margin: 0 0 6px 33px; line-height: 1.2;
}
.alerta {
  font-size: 15px; font-weight: 700; color: #b91c1c; line-height: 1.28;
  background: #fef2f2; border: 2px solid #fecaca; border-radius: 8px;
  padding: 9px 11px; margin-top: 4px;
}
.mini {
  margin-top: 7px; border: 2px dashed #cbd5e1; border-radius: 8px;
  background: #fff; padding: 8px 10px;
}
.mini b { display: block; font-size: 14.5px; color: #0f172a; margin-bottom: 5px; }
.mini .fila {
  display: flex; justify-content: space-between;
  font-size: 14.5px; color: #334155; padding: 1px 0;
}
.mini .fila span:last-child { font-weight: 800; color: #b91c1c; }
.logro {
  font-size: 15px; font-weight: 700; color: #15803d; line-height: 1.28;
  background: #dcfce7; border: 2px solid #86efac; border-radius: 8px;
  padding: 9px 11px; margin-top: 3px;
}

/* ---------- Figura 2: pipeline horizontal ---------- */
.pipe { display: flex; gap: 9px; align-items: stretch; }
.etapa {
  flex: 1; border: 3px solid #e2e8f0; border-radius: 11px;
  background: #f8fafc; padding: 14px 13px;
}
.etapa .id {
  display: inline-flex; align-items: center; justify-content: center;
  width: 52px; height: 38px; border-radius: 7px;
  background: #0f172a; color: #fff; font-size: 19px; font-weight: 800;
  margin-bottom: 7px;
}
.etapa .t { font-size: 18px; font-weight: 700; line-height: 1.2; min-height: 54px; }
.etapa .tool {
  display: block; font-family: 'DejaVu Sans Mono', monospace; font-size: 14px;
  color: #b91c1c; background: #fff; border: 2px solid #e2e8f0;
  border-radius: 5px; padding: 2px 6px; margin: 7px 0 6px 0;
}
.etapa .umbral { font-size: 16px; font-weight: 800; color: #15803d; line-height: 1.3; }
.gatebar {
  display: flex; gap: 18px; align-items: center; margin-top: 16px;
  background: #0f172a; color: #fff; border-radius: 11px; padding: 16px 20px;
}
.gatebar .big { font-size: 38px; font-weight: 800; white-space: nowrap; }
.gatebar .txt { font-size: 17px; color: #cbd5e1; line-height: 1.38; }

/* ---------- Figura 3: tablero de indicadores ---------- */
.dos-col { display: flex; gap: 26px; align-items: flex-start; }
.dos-col .col { flex: 1; }
.metric { margin-bottom: 12px; }
.metric .mname {
  font-size: 16.5px; font-weight: 700; color: #0f172a;
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 4px; line-height: 1.18; gap: 8px;
}
.metric .mname .val { font-size: 16px; color: #15803d; font-weight: 800; white-space: nowrap; }
.mrow { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
.mrow .tagv { flex: 0 0 46px; font-size: 13.5px; font-weight: 800; color: #64748b; }
.mtrack {
  flex: 1; height: 24px; background: #e2e8f0; border-radius: 6px;
  overflow: hidden; display: flex; align-items: center;
}
.mfill {
  height: 100%; display: flex; align-items: center; justify-content: flex-end;
  padding-right: 9px; font-size: 14px; font-weight: 800; color: #fff;
  white-space: nowrap; min-width: 68px;
}
.mfill.before { background: #94a3b8; }
.mfill.after  { background: #16a34a; }
.kpi { display: flex; gap: 12px; margin-top: 6px; }
.kpi div {
  flex: 1; border-radius: 10px; padding: 11px 13px;
  background: #0f172a; color: #fff;
}
.kpi .n { font-size: 28px; font-weight: 800; line-height: 1.1; }
.kpi .t { font-size: 13px; color: #cbd5e1; margin-top: 3px; line-height: 1.25; }
"""


def _render(nombre, cuerpo_html):
    """Renderiza la figura y recorta el espacio en blanco inferior sobrante."""
    alto = 4000
    html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>{cuerpo_html}</body></html>"""
    tmp_html = os.path.join(FIG_DIR, f'_{nombre}.html')
    with open(tmp_html, 'w', encoding='utf-8') as f:
        f.write(html)
    out_png = os.path.join(FIG_DIR, f'{nombre}.png')
    subprocess.run([
        CHROME, '--headless', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
        '--force-device-scale-factor=2',
        f'--window-size={WIDTH},{alto}',
        f'--screenshot={out_png}',
        f'file://{tmp_html}'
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
        print(f'  [OK] {os.path.basename(out_png)} {ancho}x{objetivo} '
              f'(ratio {ancho / objetivo:.2f})')
    return out_png


def figura_secuencia():
    pasos_v1 = [
        'Levantamiento de requisitos',
        'Análisis y modelado de datos',
        'Diseño de arquitectura',
        'Construcción de módulos',
        'Pruebas al final del ciclo',
        'Despliegue manual',
        'Documentación de cierre',
    ]
    v1 = ''.join(
        f'<div class="step"><span class="num">{n}</span>{t}</div>'
        for n, t in enumerate(pasos_v1, 1)
    )
    v1 += ('<div class="alerta">Sin puertas de control: el 62,5% de los defectos '
           'se detectaban con el código ya construido</div>')
    v1 += ('<div class="mini"><b>Defectos detectados por fase en v1.0</b>'
           '<div class="fila"><span>Revisión de diseño</span><span>0</span></div>'
           '<div class="fila"><span>Construcción</span><span>5</span></div>'
           '<div class="fila"><span>Pruebas terminales</span><span>10</span></div>'
           '<div class="fila"><span>Producción</span><span>3</span></div></div>')

    pasos_v2 = [
        ('Descubrimiento y especificación por ejemplos', 'G1 &bull; Escenarios Gherkin aprobados'),
        ('Análisis y diseño revisado por pares', 'G2 &bull; Modelo validado y ADR registrado'),
        ('Construcción guiada por pruebas', 'G3 &bull; Prueba en rojo antes del código'),
        ('Verificación continua por cuadrantes', 'G4 &bull; Pipeline en verde y cobertura &ge; 85%'),
        ('Despliegue automatizado y humo', 'G5 &bull; Smoke test de 12 puntos aprobado'),
        ('Retrospectiva y bitácora en sesión', 'G6 &bull; Lección registrada el mismo día'),
    ]
    v2 = ''
    for n, (titulo, puerta) in enumerate(pasos_v2, 1):
        v2 += f'<div class="step"><span class="num">{n}</span>{titulo}</div>'
        v2 += f'<div class="gate">{puerta}</div>'
    v2 += ('<div class="logro">Seis puertas de calidad: 14 defectos detectados '
           'antes de escribir el código</div>')

    cuerpo = f"""
    <div class="head">
      <span class="tag">FIGURA 1 &bull; SECUENCIA DE EJECUCIÓN</span>
      <h1>Reordenamiento del proceso de desarrollo</h1>
      <p>De la secuencia lineal 1.0 a la secuencia iterativa con puertas de calidad 2.0</p>
    </div>
    <div class="dos">
      <div class="bloque">
        <h2>Proceso v1.0 &mdash; lineal y reactivo</h2>
        <div class="sub">7 fases secuenciales &bull; verificación en bloque terminal</div>
        {v1}
      </div>
      <div class="bloque tobe">
        <h2>Proceso v2.0 &mdash; iterativo y preventivo</h2>
        <div class="sub">6 fases con 6 puertas de calidad intercaladas</div>
        {v2}
      </div>
    </div>
    <div class="foot">Fuente: diagnósticos H-01 a H-08 &bull; bitácoras GA11-220501098-AA1-EV04 &bull; solicitudes RCC-01 a RCC-08</div>
    """
    return _render('figura_1_secuencia_proceso', cuerpo)


def figura_pipeline():
    etapas = [
        ('E1', 'Análisis estático y formato', 'ESLint + Prettier', '0 errores<br>bloqueantes'),
        ('E2', 'Pruebas unitarias e integración', 'Node Test Runner', '100% de pruebas<br>en verde'),
        ('E3', 'Cobertura de código', 'c8', 'Global &ge; 85%<br>Módulo &ge; 80%'),
        ('E4', 'Construcción de la imagen', 'Docker multi-stage', '&le; 200 MB<br>usuario no root'),
        ('E5', 'Despliegue y humo', 'Compose + smoke.sh', '12 de 12 puntos<br>si falla, revierte'),
    ]
    bloque = ''.join(f"""
        <div class="etapa">
          <span class="id">{eid}</span>
          <div class="t">{titulo}</div>
          <span class="tool">{tool}</span>
          <div class="umbral">{umbral}</div>
        </div>""" for eid, titulo, tool, umbral in etapas)

    cuerpo = f"""
    <div class="head">
      <span class="tag">FIGURA 2 &bull; AUTOMATIZACIÓN</span>
      <h1>Pipeline de integración continua con puertas de calidad</h1>
      <p>Cinco etapas encadenadas que se ejecutan en cada integración y bloquean el avance si no se cumple el umbral</p>
    </div>
    <div class="pipe">{bloque}</div>
    <div class="gatebar">
      <div class="big">4 min 20 s</div>
      <div class="txt">Duración del pipeline automatizado, frente a los 8 minutos de verificación manual previa.<br>
      Cualquier etapa en rojo detiene la integración y notifica al responsable del cambio.</div>
    </div>
    <div class="foot">Fuente: aplicación de RCC-04 y RCC-05 &bull; umbrales verificados en GA11-220501098-AA2-EV01</div>
    """
    return _render('figura_2_pipeline_calidad', cuerpo)


def figura_indicadores():
    izquierda = [
        ('Eficacia de remoción de defectos (DRE)', 62.5, 100, 100, '%'),
        ('Cobertura de pruebas', 41.0, 87.4, 100, '%'),
        ('Defectos escapados a producción', 3, 0, 3, ''),
        ('Retrabajo por requisitos ambiguos', 45, 18, 45, '%'),
    ]
    derecha = [
        ('Lead time por historia', 6.5, 3.2, 6.5, ' d'),
        ('Despliegues por semana', 1, 5, 5, ''),
        ('Tiempo de integración', 8.0, 4.3, 8.0, ' min'),
        ('Defectos hallados en diseño', 0, 14, 14, ''),
    ]

    def fmt(valor, sufijo):
        return f'{valor:g}'.replace('.', ',') + sufijo

    def columna(items):
        html = ''
        for nombre, v1, v2, techo, suf in items:
            w1 = 0 if v1 == 0 else max(7, v1 / techo * 100)
            w2 = 0 if v2 == 0 else max(7, v2 / techo * 100)
            delta = f'{v2 - v1:+g}'.replace('.', ',')
            html += f"""
            <div class="metric">
              <div class="mname"><span>{nombre}</span><span class="val">{delta}</span></div>
              <div class="mrow"><span class="tagv">v1.0</span>
                <div class="mtrack"><div class="mfill before" style="width:{w1:.1f}%">{fmt(v1, suf)}</div></div></div>
              <div class="mrow"><span class="tagv">v2.0</span>
                <div class="mtrack"><div class="mfill after" style="width:{w2:.1f}%">{fmt(v2, suf)}</div></div></div>
            </div>"""
        return html

    cuerpo = f"""
    <div class="head">
      <span class="tag">FIGURA 3 &bull; COMPORTAMIENTO DEL PROCESO</span>
      <h1>Indicadores antes y después del ajuste</h1>
      <p>Ocho indicadores del proceso de desarrollo comparados entre la versión 1.0 y la versión 2.0</p>
    </div>
    <div class="dos-col">
      <div class="col">{columna(izquierda)}</div>
      <div class="col">{columna(derecha)}</div>
    </div>
    <div class="kpi">
      <div><div class="n">100%</div><div class="t">Eficacia de remoción de defectos (desde 62,5%)</div></div>
      <div><div class="n">87,4%</div><div class="t">Cobertura de pruebas (desde 41,0%)</div></div>
      <div><div class="n">0</div><div class="t">Defectos escapados a producción (antes 3)</div></div>
      <div><div class="n">&minus;50,8%</div><div class="t">Lead time por historia (6,5 d &rarr; 3,2 d)</div></div>
    </div>
    <div class="foot">Fuente: GA11-220501098-AA2-EV01 (mediciones) &bull; bitácoras AA1-EV04 &bull; umbrales RCC-04 y RCC-05</div>
    """
    return _render('figura_3_tablero_indicadores_proceso', cuerpo)


def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    print('=== GENERANDO FIGURAS DE AJUSTES AL PROCESO ===')
    figura_secuencia()
    figura_pipeline()
    figura_indicadores()
    print('=== FIGURAS COMPLETADAS ===')


if __name__ == '__main__':
    main()
