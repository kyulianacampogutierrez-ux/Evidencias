#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE FIGURAS DEL INFORME DE VERIFICACIÓN DEL PRODUCTO AJUSTADO
# Evidencia: GA11-220501098-AA3-EV02
# Las figuras se construyen con los valores medidos que alimentan las tablas del
# informe, de modo que ningún gráfico puede contradecir su tabla de origen.
# Formato vertical de 1040 px con tipografía calibrada para insertarse a 16.2 cm.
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
.head p  { font-size: 19px; color: #475569; margin-top: 5px; line-height: 1.28; }
.tag {
  display: inline-block; background: #16a34a; color: #fff;
  font-size: 16px; font-weight: 700; letter-spacing: 1.2px;
  padding: 4px 13px; border-radius: 999px; margin-bottom: 10px;
}
.foot { margin-top: 15px; font-size: 14px; color: #64748b;
        border-top: 2px solid #e2e8f0; padding-top: 9px; line-height: 1.3; }

/* ---------- Figura 1: proceso de evaluación en fases ---------- */
.fase {
  display: flex; gap: 12px; align-items: stretch;
  border: 3px solid #e2e8f0; border-radius: 12px;
  background: #f8fafc; padding: 12px 14px; margin-bottom: 9px;
}
.fase .badge {
  flex: 0 0 74px; display: flex; flex-direction: column;
  align-items: center; justify-content: center;
  background: #0f172a; color: #fff; border-radius: 9px; padding: 6px 4px;
}
.fase .badge b { font-size: 22px; line-height: 1; }
.fase .badge span { font-size: 11px; letter-spacing: .6px; margin-top: 4px; color: #cbd5e1; }
.fase .cuerpo { flex: 1; }
.fase .titulo { font-size: 19px; font-weight: 800; line-height: 1.2; margin-bottom: 4px; }
.fase .tareas { font-size: 15.5px; color: #334155; line-height: 1.3; }
.fase .puerta {
  flex: 0 0 252px; align-self: center;
  background: #dcfce7; border-left: 6px solid #16a34a; border-radius: 7px;
  padding: 8px 10px; font-size: 14.5px; line-height: 1.28; color: #14532d;
}
.fase .puerta b { display: block; font-size: 13px; letter-spacing: .7px; color: #15803d; }

/* ---------- Figura 2: mapa de calidad ---------- */
.calidad .fila { margin-bottom: 11px; }
.calidad .nombre {
  display: flex; justify-content: space-between; align-items: baseline;
  font-size: 17px; font-weight: 700; margin-bottom: 4px; gap: 10px;
}
.calidad .nombre .peso { font-size: 14px; color: #64748b; font-weight: 700; white-space: nowrap; }
.calidad .barra { display: flex; height: 27px; background: #e2e8f0; border-radius: 7px; overflow: hidden; }
.calidad .relleno {
  display: flex; align-items: center; justify-content: flex-end;
  padding-right: 10px; font-size: 15px; font-weight: 800; color: #fff;
}
.n1 { background: #16a34a; }
.n2 { background: #65a30d; }
.n3 { background: #d97706; }
.calidad .meta {
  font-size: 15px; color: #475569; display: flex; gap: 8px; align-items: baseline;
  margin-top: 3px; line-height: 1.25;
}
.calidad .sub { flex: 1; }
.nivel {
  display: inline-block; font-size: 13px; font-weight: 800; letter-spacing: .6px;
  padding: 2px 8px; border-radius: 999px; white-space: nowrap;
}
.nivel.n1 { background: #dcfce7; color: #15803d; }
.nivel.n2 { background: #ecfccb; color: #4d7c0f; }
.nivel.n3 { background: #fef3c7; color: #b45309; }
.indice {
  display: flex; gap: 16px; align-items: center; margin-top: 16px;
  background: #0f172a; color: #fff; border-radius: 12px; padding: 16px 20px;
}
.indice .big { font-size: 44px; font-weight: 800; line-height: 1; white-space: nowrap; }
.indice .big span { font-size: 22px; color: #94a3b8; }
.indice .txt { font-size: 17px; color: #cbd5e1; line-height: 1.35; }

/* ---------- Figura 3: panel de acciones ---------- */
.tres { display: flex; gap: 12px; align-items: stretch; }
.tipo {
  flex: 1; border: 3px solid #e2e8f0; border-radius: 12px;
  background: #f8fafc; padding: 14px 14px;
}
.tipo .cab { display: flex; align-items: center; gap: 9px; margin-bottom: 9px; }
.tipo .num {
  flex: 0 0 46px; height: 46px; border-radius: 10px;
  display: flex; align-items: center; justify-content: center;
  font-size: 23px; font-weight: 800; color: #fff;
}
.tipo .cab b { font-size: 17px; line-height: 1.15; display: block; }
.tipo .cab span { font-size: 13.5px; color: #64748b; line-height: 1.2; display: block; margin-top: 2px; }
.tipo.correctiva .num { background: #b91c1c; }
.tipo.preventiva .num { background: #0369a1; }
.tipo.mejora .num { background: #15803d; }
.tipo ul { list-style: none; }
.tipo li {
  font-size: 14.5px; color: #334155; line-height: 1.3; padding: 4px 0 4px 15px;
  position: relative;
}
.tipo li::before {
  content: ''; position: absolute; left: 0; top: 11px;
  width: 7px; height: 7px; border-radius: 50%; background: #94a3b8;
}
.tipo .estado {
  margin-top: 9px; font-size: 14px; font-weight: 800; text-align: center;
  border-radius: 7px; padding: 6px 8px; line-height: 1.25;
}
.correctiva .estado { background: #fee2e2; color: #b91c1c; }
.preventiva .estado { background: #e0f2fe; color: #0369a1; }
.mejora .estado { background: #dcfce7; color: #15803d; }
.kpi { display: flex; gap: 12px; margin-top: 15px; }
.kpi div {
  flex: 1; border-radius: 10px; padding: 12px 13px;
  background: #0f172a; color: #fff;
}
.kpi .n { font-size: 30px; font-weight: 800; line-height: 1.1; }
.kpi .t { font-size: 13.5px; color: #cbd5e1; margin-top: 3px; line-height: 1.25; }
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


def figura_proceso():
    fases = [
        ('EV1', 'PLANIFICAR', 'Modelo de calidad, métricas y umbrales',
         'Definir las 8 características y las 31 subcaracterísticas &bull; formular 24 métricas '
         'con fórmula y unidad &bull; congelar la versión 2.0 &bull; elaborar el plan de verificación',
         'V1', 'Plan aprobado con umbrales congelados y versión etiquetada'),
        ('EV2', 'PREPARAR', 'Entorno espejo y datos de prueba',
         'Montar el entorno en contenedores &bull; cargar el guion de datos con inventario controlado '
         '&bull; calibrar cada instrumento &bull; probar la repetibilidad de las 24 métricas',
         'V2', 'Dos ejecuciones consecutivas con el mismo resultado'),
        ('EV3', 'EJECUTAR', 'Cinco baterías de medición',
         'Ejecutar pruebas funcionales y de cobertura &bull; inyectar carga y concurrencia &bull; '
         'medir latencia del monitor KDS &bull; analizar seguridad y recuperación',
         'V3', 'Las 24 métricas con valor obtenido, sin dato faltante'),
        ('EV4', 'ANALIZAR', 'Puntajes, índice y revisión por pares',
         'Normalizar los valores a escala 0 a 100 &bull; calcular el puntaje por característica &bull; '
         'calcular el índice global &bull; contrastar contra umbrales y revisar por pares',
         'V4', 'Revisión por pares firmada y fórmulas verificadas'),
        ('EV5', 'ACTUAR', 'Acciones derivadas y cierre',
         'Analizar la causa raíz de cada brecha &bull; formular acciones correctivas, preventivas y '
         'de mejora &bull; asignar responsable y plazo &bull; socializar y cerrar el informe',
         'V5', 'Cada acción con responsable, plazo e indicador de cierre'),
    ]
    cuerpo_fases = ''
    for eid, verbo, subtitulo, tareas, puerta, criterio in fases:
        cuerpo_fases += f"""
        <div class="fase">
          <div class="badge"><b>{eid}</b><span>{verbo}</span></div>
          <div class="cuerpo">
            <div class="titulo">{subtitulo}</div>
            <div class="tareas">{tareas}</div>
          </div>
          <div class="puerta"><b>PUERTA {puerta}</b>{criterio}</div>
        </div>"""

    cuerpo = f"""
    <div class="head">
      <span class="tag">FIGURA 1 &bull; PROCESO DE EVALUACIÓN</span>
      <h1>Verificación del producto ajustado en cinco fases</h1>
      <p>Cada fase cierra con una puerta de control verificable: ninguna avanza sin el producto de trabajo de la anterior</p>
    </div>
    {cuerpo_fases}
    <div class="foot">Fuente: ISO/IEC 29119 e ISO/IEC 29110 aplicados al producto versión 2.0 &bull; bitácora BPD-01 a BPD-10</div>
    """
    return _render('figura_1_proceso_evaluacion', cuerpo)


def figura_calidad():
    caracteristicas = [
        ('Adecuación funcional', 15, 100.0, 'N1',
         '3 de 3 subcaracterísticas &bull; 68 de 68 casos aprobados &bull; 100% de facturas exactas'),
        ('Eficiencia de desempeño', 20, 96.4, 'N1',
         '3 de 3 subcaracterísticas &bull; P95 de 68,5 ms &bull; 154,2 RPS &bull; CPU 21%'),
        ('Compatibilidad', 8, 100.0, 'N1',
         '2 de 2 subcaracterísticas &bull; 4 clientes sobre una API &bull; 3 servicios integrados'),
        ('Usabilidad', 12, 92.0, 'N2',
         '6 de 6 subcaracterísticas &bull; SUS de 84 puntos &bull; comanda en 9,2 s &bull; 92% WCAG AA'),
        ('Fiabilidad', 15, 98.2, 'N1',
         '4 de 4 subcaracterísticas &bull; uptime 99,9% &bull; recuperación en 4,7 s &bull; 0 descuadres'),
        ('Seguridad', 15, 100.0, 'N1',
         '5 de 5 subcaracterísticas &bull; 0 vectores explotados &bull; bloqueo al tercer intento'),
        ('Mantenibilidad', 10, 91.4, 'N2',
         '5 de 5 subcaracterísticas &bull; cobertura 87,4% &bull; complejidad 4,2 &bull; deuda 3,1%'),
        ('Portabilidad', 5, 95.0, 'N1',
         '3 de 3 subcaracterísticas &bull; imagen de 142 MB &bull; despliegue en 4 min 20 s'),
    ]
    filas = ''
    for nombre, peso, puntaje, nivel, detalle in caracteristicas:
        clase = 'n1' if nivel == 'N1' else 'n2' if nivel == 'N2' else 'n3'
        etiqueta = 'EXCELENTE' if nivel == 'N1' else 'SATISFACTORIO' if nivel == 'N2' else 'ACEPTABLE'
        valor = f'{puntaje:.1f}'.replace('.', ',')
        filas += f"""
        <div class="fila">
          <div class="nombre"><span>{nombre}</span><span class="peso">peso {peso}% &bull; {valor} puntos</span></div>
          <div class="barra"><div class="relleno {clase}" style="width:{puntaje:.1f}%">{valor}</div></div>
          <div class="meta"><span class="sub">{detalle}</span>
            <span class="nivel {clase}">{nivel} &bull; {etiqueta}</span></div>
        </div>"""

    cuerpo = f"""
    <div class="head">
      <span class="tag">FIGURA 2 &bull; MAPA DE CALIDAD</span>
      <h1>Ocho características del producto ajustado</h1>
      <p>Modelo ISO/IEC 25010 con 31 subcaracterísticas verificadas y 24 métricas aplicadas sobre la versión 2.0</p>
    </div>
    <div class="calidad">{filas}</div>
    <div class="indice">
      <div class="big">96,9<span> / 100</span></div>
      <div class="txt">Índice global de calidad del producto ajustado, calculado con la ponderación declarada.
      Umbral de aceptación: 90 puntos. Ninguna característica en nivel deficiente: veredicto apto para entrega.</div>
    </div>
    <div class="foot">Fuente: verificación del producto versión 2.0 &bull; métricas M-01 a M-24 &bull; revisión por pares BPD-08</div>
    """
    return _render('figura_2_mapa_calidad', cuerpo)


def figura_acciones():
    correctivas = [
        'COR-01 &bull; redimensionar el pool de conexiones a 20 con cierre ordenado',
        'COR-02 &bull; elevar la cobertura de pruebas del 41,0% al 87,4%',
        'COR-03 &bull; imagen sin root y sin cabecera identificadora',
        'COR-04 &bull; retroceso exponencial en el monitor de cocina',
        'COR-05 &bull; bloqueo de PIN al tercer intento fallido',
    ]
    preventivas = [
        'PRE-01 &bull; umbral de cobertura como puerta de integración',
        'PRE-02 &bull; prueba transaccional en cada integración',
        'PRE-03 &bull; gancho de análisis estático previo al commit',
        'PRE-04 &bull; lista de 12 puntos en cambios de contrato',
        'PRE-05 &bull; secretos aislados y revisión de archivos versionados',
    ]
    mejoras = [
        'MEJ-01 &bull; despliegue en un comando con humo automático',
        'MEJ-02 &bull; medición semanal de desempeño con tendencia',
        'MEJ-03 &bull; usabilidad ampliada a diez usuarios',
        'MEJ-04 &bull; escenarios fiscales de descuento y pago mixto',
    ]

    def lista(items):
        return ''.join(f'<li>{x}</li>' for x in items)

    cuerpo = f"""
    <div class="head">
      <span class="tag">FIGURA 3 &bull; ACCIONES DERIVADAS</span>
      <h1>Plan de acciones de la verificación</h1>
      <p>Catorce acciones con responsable, plazo e indicador de cierre, derivadas de los resultados medidos</p>
    </div>
    <div class="tres">
      <div class="tipo correctiva">
        <div class="cab"><div class="num">5</div>
          <div><b>Correctivas</b><span>eliminan la causa de una no conformidad real</span></div></div>
        <ul>{lista(correctivas)}</ul>
        <div class="estado">5 de 5 cerradas con eficacia verificada</div>
      </div>
      <div class="tipo preventiva">
        <div class="cab"><div class="num">5</div>
          <div><b>Preventivas</b><span>eliminan la causa potencial de una falla futura</span></div></div>
        <ul>{lista(preventivas)}</ul>
        <div class="estado">5 de 5 cerradas con control activo</div>
      </div>
      <div class="tipo mejora">
        <div class="cab"><div class="num">4</div>
          <div><b>De mejoramiento</b><span>elevan el desempeño de algo que ya cumple</span></div></div>
        <ul>{lista(mejoras)}</ul>
        <div class="estado">2 en ejecución &bull; 2 programadas</div>
      </div>
    </div>
    <div class="kpi">
      <div><div class="n">14</div><div class="t">Acciones formuladas con responsable, plazo e indicador de cierre</div></div>
      <div><div class="n">10</div><div class="t">Acciones cerradas con eficacia verificada por medición repetida</div></div>
      <div><div class="n">0</div><div class="t">Acciones vencidas sin cierre ni acciones sin responsable asignado</div></div>
      <div><div class="n">96,9</div><div class="t">Índice global de calidad que respalda el veredicto del producto</div></div>
    </div>
    <div class="foot">Fuente: resultados de la verificación &bull; análisis de causa raíz ISO 9001 &bull; registro de acciones BPD-09</div>
    """
    return _render('figura_3_panel_acciones', cuerpo)


def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    print('=== GENERANDO FIGURAS DE LA VERIFICACIÓN DEL PRODUCTO ===')
    figura_proceso()
    figura_calidad()
    figura_acciones()
    print('=== FIGURAS COMPLETADAS ===')


if __name__ == '__main__':
    main()
