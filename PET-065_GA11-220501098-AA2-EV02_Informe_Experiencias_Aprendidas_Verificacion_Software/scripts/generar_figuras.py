#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE FIGURAS TÉCNICAS DEL INFORME DE EXPERIENCIAS APRENDIDAS
# Evidencia: GA11-220501098-AA2-EV02
# Los gráficos se construyen con los datos medidos en GA11-220501098-AA2-EV01
# y documentados en la bitácora GA11-220501098-AA1-EV04.
# ==============================================================================

import os
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
FIG_DIR = os.path.join(BASE_DIR, 'assets', 'figuras')

CHROME = 'google-chrome'
WIDTH, HEIGHT = 1600, 720

CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1600px; height: 720px;
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #ffffff; color: #0f172a;
  padding: 44px 56px;
}
.head { border-left: 10px solid #16a34a; padding-left: 18px; margin-bottom: 26px; }
.head h1 { font-size: 34px; letter-spacing: .5px; }
.head p  { font-size: 17px; color: #475569; margin-top: 6px; }
.tag {
  display: inline-block; background: #16a34a; color: #fff;
  font-size: 14px; font-weight: 700; letter-spacing: 1px;
  padding: 5px 14px; border-radius: 999px; margin-bottom: 12px;
}
.grid { display: flex; gap: 26px; }
.card {
  flex: 1; border: 2px solid #e2e8f0; border-radius: 14px;
  padding: 22px 24px; background: #f8fafc;
}
.card h2 { font-size: 19px; color: #0f172a; margin-bottom: 4px; }
.card .unit { font-size: 13px; color: #64748b; margin-bottom: 16px; }
.bar-row { margin-bottom: 20px; }
.bar-row .lbl { font-size: 14px; font-weight: 600; color: #334155; margin-bottom: 7px; }
.track { height: 30px; background: #e2e8f0; border-radius: 6px; overflow: hidden; display: flex; align-items: center; }
.fill { height: 100%; display: flex; align-items: center; justify-content: flex-end;
        padding-right: 10px; font-size: 14px; font-weight: 700; color: #fff;
        white-space: nowrap; min-width: 104px; }
.fill.before { background: #94a3b8; }
.fill.after  { background: #16a34a; }
.delta { font-size: 13px; font-weight: 700; color: #15803d; margin-top: 5px; }
.delta.down { color: #b91c1c; }
.kpi { display: flex; gap: 26px; margin-top: 30px; }
.kpi div {
  flex: 1; border-radius: 12px; padding: 18px 22px;
  background: #0f172a; color: #fff;
}
.kpi .n { font-size: 40px; font-weight: 800; }
.kpi .t { font-size: 14px; color: #cbd5e1; margin-top: 4px; }
.foot { margin-top: 26px; font-size: 13px; color: #94a3b8; border-top: 1px solid #e2e8f0; padding-top: 12px; }
.codes { display: flex; gap: 18px; margin-top: 18px; }
.codes span { font-family: 'DejaVu Sans Mono', monospace; font-size: 13px;
              background: #0f172a; color: #a7f3d0; padding: 7px 12px; border-radius: 6px; }
"""


def _render(nombre, cuerpo_html):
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
        f'--window-size={WIDTH},{HEIGHT}',
        f'--screenshot={out_png}',
        f'file://{tmp_html}'
    ], check=True, capture_output=True)
    os.remove(tmp_html)
    print(f'[OK] Figura generada: {out_png} ({os.path.getsize(out_png) / 1024:.1f} KB)')
    return out_png


def figura_rendimiento():
    # Datos: LA-08 del informe y batuta de pruebas de AA2-EV01
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 1 &bull; LECCIÓN LA-08</span>
      <h1>Sintonización del pool de conexiones PostgreSQL</h1>
      <p>Antes (max: 5 por defecto) vs. Después (max: 20, idle 30 s, timeout 2 s) &mdash; carga Autocannon 100 conexiones</p>
    </div>
    <div class="grid">
      <div class="card">
        <h2>Throughput sostenido</h2>
        <div class="unit">Peticiones por segundo (RPS) &mdash; SLA exigido &ge; 100 RPS</div>
        <div class="bar-row">
          <div class="lbl">Configuración por defecto</div>
          <div class="track"><div class="fill before" style="width:21%">32 RPS</div></div>
        </div>
        <div class="bar-row">
          <div class="lbl">Pool sintonizado</div>
          <div class="track"><div class="fill after" style="width:100%">154.2 RPS</div></div>
        </div>
        <div class="delta">&#9650; 4.8 veces la capacidad inicial &mdash; SLA cumplido</div>
      </div>
      <div class="card">
        <h2>Tiempo de respuesta</h2>
        <div class="unit">Milisegundos &mdash; SLA exigido &le; 200 ms</div>
        <div class="bar-row">
          <div class="lbl">Latencia promedio inicial</div>
          <div class="track"><div class="fill before" style="width:100%">850 ms</div></div>
        </div>
        <div class="bar-row">
          <div class="lbl">Latencia promedio final</div>
          <div class="track"><div class="fill after" style="width:6%">48.6 ms</div></div>
        </div>
        <div class="delta">&#9660; 94.2% de reducción &mdash; P95 = 68.5 ms</div>
      </div>
    </div>
    <div class="kpi">
      <div><div class="n">0</div><div class="t">Errores HTTP 500 por agotamiento de sockets</div></div>
      <div><div class="n">100%</div><div class="t">Transacciones atómicas sin descuadre de stock</div></div>
      <div><div class="n">87.4%</div><div class="t">Cobertura de pruebas automatizadas</div></div>
    </div>
    <div class="codes">
      <span>max: 20</span><span>idleTimeoutMillis: 30000</span><span>connectionTimeoutMillis: 2000</span>
    </div>
    <div class="foot">Fuente: GA11-220501098-AA2-EV01 (batería de rendimiento) &bull; BIT-10 / ADR de infraestructura de datos</div>
    """
    return _render('figura_1_rendimiento_pool_conexiones', cuerpo)


def figura_contenedores():
    cuerpo = """
    <div class="head">
      <span class="tag">FIGURA 2 &bull; LECCIÓN LA-09</span>
      <h1>Contenedor multi-stage y resiliencia operativa</h1>
      <p>Dockerfile monolítico vs. multi-stage sobre node:20-alpine con usuario no root</p>
    </div>
    <div class="grid">
      <div class="card">
        <h2>Tamaño de la imagen</h2>
        <div class="unit">Megabytes (MB) transferidos y almacenados</div>
        <div class="bar-row">
          <div class="lbl">Imagen monolítica</div>
          <div class="track"><div class="fill before" style="width:100%">820 MB</div></div>
        </div>
        <div class="bar-row">
          <div class="lbl">Multi-stage Alpine</div>
          <div class="track"><div class="fill after" style="width:17%">142 MB</div></div>
        </div>
        <div class="delta">&#9660; 82.6% menos peso &mdash; sin compiladores en producción</div>
      </div>
      <div class="card">
        <h2>Tiempos de operación</h2>
        <div class="unit">Segundos (s) &mdash; arranque en frío y recuperación</div>
        <div class="bar-row">
          <div class="lbl">Arranque antes</div>
          <div class="track"><div class="fill before" style="width:100%">240 s</div></div>
        </div>
        <div class="bar-row">
          <div class="lbl">Arranque después</div>
          <div class="track"><div class="fill after" style="width:2%">3.8 s</div></div>
        </div>
        <div class="delta">&#9660; 98.4% más rápido &mdash; recuperación ante crash en 3.8 s</div>
      </div>
    </div>
    <div class="kpi">
      <div><div class="n">142 MB</div><div class="t">Imagen final publicada en el servidor de la pizzería</div></div>
      <div><div class="n">3.8 s</div><div class="t">Reinicio automático verificado con docker kill</div></div>
      <div><div class="n">0</div><div class="t">Herramientas de build presentes en runtime</div></div>
    </div>
    <div class="codes">
      <span>FROM node:20-alpine AS builder</span><span>npm prune --production</span><span>USER node</span>
    </div>
    <div class="foot">Fuente: GA11-220501098-AA2-EV01 (resiliencia y portabilidad) &bull; BIT-11 / ADR-08</div>
    """
    return _render('figura_2_contenedor_multistage', cuerpo)


def figura_kds():
    semaforo = """
    <div style="display:flex;gap:20px;margin-top:22px;">
      <div style="flex:1;background:#16a34a;color:#fff;border-radius:12px;padding:20px;">
        <div style="font-size:44px;font-weight:800;">0&ndash;9 min</div>
        <div style="font-size:16px;">Orden recibida &bull; #16a34a</div>
      </div>
      <div style="flex:1;background:#f59e0b;color:#231a00;border-radius:12px;padding:20px;">
        <div style="font-size:44px;font-weight:800;">10&ndash;17 min</div>
        <div style="font-size:16px;">En preparación avanzada &bull; #f59e0b</div>
      </div>
      <div style="flex:1;background:#dc2626;color:#fff;border-radius:12px;padding:20px;">
        <div style="font-size:44px;font-weight:800;">&ge; 18 min</div>
        <div style="font-size:16px;">Orden retrasada &bull; #dc2626</div>
      </div>
    </div>
    """
    cuerpo = f"""
    <div class="head">
      <span class="tag">FIGURA 3 &bull; LECCIÓN LA-10</span>
      <h1>Semáforo cromático del monitor KDS de cocina</h1>
      <p>Rediseño ergonómico a 24 pt de encabezado y 18 pt en ingredientes, legible a 2.5 metros</p>
    </div>
    {semaforo}
    <div class="kpi">
      <div><div class="n">78.4 ms</div><div class="t">Latencia de comanda POS &rarr; KDS (SLA &le; 100 ms)</div></div>
      <div><div class="n">&minus;80%</div><div class="t">Errores de personalización de pizzas</div></div>
      <div><div class="n">100%</div><div class="t">Aceptación del personal de cocina en la UAT</div></div>
    </div>
    <div class="codes">
      <span>tipografía 24 pt / 18 pt</span><span>atajo barra espaciadora</span><span>alerta sonora y visual</span>
    </div>
    <div class="foot">Fuente: GA11-220501098-AA2-EV01 (pruebas de aceptación UAT) &bull; BIT-06 / BIT-12</div>
    """
    return _render('figura_3_semaforo_kds', cuerpo)


def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    print('=== GENERANDO FIGURAS TÉCNICAS ===')
    figura_rendimiento()
    figura_contenedores()
    figura_kds()
    print('=== FIGURAS COMPLETADAS ===')


if __name__ == '__main__':
    main()
