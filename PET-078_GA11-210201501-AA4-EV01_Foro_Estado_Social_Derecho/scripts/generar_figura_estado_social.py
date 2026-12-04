#!/usr/bin/env python3
"""Generador de figura HD para GA11-210201501-AA4-EV01 (Estado Social de Derecho y Acción Pública)."""

from pathlib import Path
import subprocess
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)
OUT_PNG = ASSETS_DIR / "FIG_01_Estado_Social_Derecho_Accion_Publica.png"

WIDTH = 1200

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1200px;
  font-family: 'Segoe UI', 'Liberation Sans', Arial, sans-serif;
  background: #ffffff;
  color: #0f172a;
  padding: 20px 24px 18px 24px;
}
.banner {
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 62%, #14532d 100%);
  color: #ffffff;
  padding: 16px 22px;
  border-radius: 10px;
  border-bottom: 4px solid #39A900;
  text-align: center;
  margin-bottom: 14px;
}
.banner h1 {
  font-size: 20px;
  letter-spacing: 0.3px;
  margin-bottom: 5px;
}
.banner p {
  font-size: 13px;
  color: #bbf7d0;
}
.section-box {
  background: #f8fafc;
  border: 1.5px solid #cbd5e1;
  border-radius: 10px;
  padding: 14px 16px;
  margin-bottom: 14px;
}
.section-title {
  font-size: 13.5px;
  font-weight: 800;
  color: #14532d;
  text-transform: uppercase;
  letter-spacing: 0.3px;
  margin-bottom: 11px;
  padding-left: 10px;
  border-left: 4px solid #39A900;
}
.grid-3 {
  display: grid;
  grid-template-columns: 1fr 24px 1fr 24px 1fr;
  align-items: stretch;
}
.grid-4 {
  display: grid;
  grid-template-columns: 1fr 20px 1fr 20px 1fr 20px 1fr;
  align-items: stretch;
}
.arrow {
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  font-weight: 900;
  color: #475569;
}
.card {
  background: #ffffff;
  border-radius: 8px;
  overflow: hidden;
  border: 2px solid #cbd5e1;
  display: flex;
  flex-direction: column;
}
.card-head {
  padding: 8px 10px;
  color: #ffffff;
  font-size: 12.5px;
  font-weight: 800;
  text-align: center;
}
.card-body {
  padding: 10px 12px;
  font-size: 12px;
  line-height: 1.44;
  color: #1e293b;
}
.card-sub {
  font-weight: 700;
  color: #0f172a;
  margin-bottom: 6px;
  font-size: 12px;
}
ul {
  padding-left: 16px;
}
li {
  margin-bottom: 4px;
}
.blue { border-color: #1d4ed8; background: #eff6ff; }
.blue .card-head { background: #1d4ed8; }
.green { border-color: #16a34a; background: #f0fdf4; }
.green .card-head { background: #16a34a; }
.gold { border-color: #ca8a04; background: #fefce8; }
.gold .card-head { background: #ca8a04; }

.red { border-color: #dc2626; background: #fef2f2; }
.red .card-head { background: #dc2626; }
.orange { border-color: #ea580c; background: #fff7ed; }
.orange .card-head { background: #ea580c; }
.navy { border-color: #2563eb; background: #eff6ff; }
.navy .card-head { background: #2563eb; }
.emerald { border-color: #15803d; background: #f0fdf4; }
.emerald .card-head { background: #15803d; }

.foot {
  display: flex;
  justify-content: space-between;
  font-size: 11px;
  color: #475569;
  padding-top: 6px;
  border-top: 1px solid #cbd5e1;
}
</style>
</head>
<body>
  <div class="banner">
    <h1>ESTADO SOCIAL DE DERECHO Y RUTA DE ACCIÓN PÚBLICA EN COLOMBIA</h1>
    <p>Articulación entre dignidad humana, derechos laborales, derechos de los pueblos y protección de la naturaleza (Popayán, Cauca)</p>
  </div>

  <div class="section-box">
    <div class="section-title">A. Pilares conceptuales y constitucionales del Estado Social de Derecho (C.P. 1991)</div>
    <div class="grid-3">
      <div class="card blue">
        <div class="card-head">1. CONCEPTO DE ESTADO</div>
        <div class="card-body">
          <div class="card-sub">Elementos constitutivos esenciales:</div>
          <ul>
            <li><strong>Población:</strong> ciudadanía pluralista y pluriétnica (Arts. 1, 7 y 96).</li>
            <li><strong>Territorio:</strong> municipios (Popayán), departamentos y cabildos.</li>
            <li><strong>Poder y soberanía:</strong> Ramas del poder y órganos de control (Art. 3).</li>
            <li><strong>Orden jurídico:</strong> supremacía constitucional y convenios OIT (Art. 93).</li>
          </ul>
        </div>
      </div>
      <div class="arrow">&#10140;</div>
      <div class="card green">
        <div class="card-head">2. ESTADO SOCIAL (ART. 1 C.P.)</div>
        <div class="card-body">
          <div class="card-sub">Superación del Estado abstencionista:</div>
          <ul>
            <li><strong>Dignidad humana</strong> e igualdad material (Art. 13 C.P.).</li>
            <li><strong>Trabajo decente:</strong> salario vital, jornada y seguridad social.</li>
            <li><strong>Intervención económica</strong> y redistribución social (Art. 334).</li>
            <li><strong>Función social y ecológica</strong> de la propiedad (Art. 58).</li>
          </ul>
        </div>
      </div>
      <div class="arrow">&#10140;</div>
      <div class="card gold">
        <div class="card-head">3. PUEBLOS Y SOLIDARIDAD</div>
        <div class="card-body">
          <div class="card-sub">Derechos colectivos y 3.ª generación:</div>
          <ul>
            <li><strong>Autodeterminación</strong> y consulta comunitaria vinculante.</li>
            <li><strong>Desarrollo sostenible</strong> y protección del agua (Arts. 79-80).</li>
            <li><strong>Seguridad alimentaria</strong> y defensa del campesinado.</li>
            <li><strong>Ciencia, tecnología abierta y paz</strong> territorial sostenible.</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <div class="section-box">
    <div class="section-title">B. Caso práctico en Popayán (Cuenca Palacé) y ruta de Acción Pública</div>
    <div class="grid-4">
      <div class="card red">
        <div class="card-head">1. VULNERACIÓN MÚLTIPLE</div>
        <div class="card-body">
          <ul>
            <li>Vertimientos industriales sin planta en quebrada tributaria.</li>
            <li>Daño a acueducto veredal y cultivos de 45 familias.</li>
            <li>26 trabajadores en OPS de 11 h/día sin EPS ni ARL.</li>
            <li>Bloqueo de datos de sensores y amenazas sindicales.</li>
          </ul>
        </div>
      </div>
      <div class="arrow">&#10140;</div>
      <div class="card orange">
        <div class="card-head">2. INSTITUCIONES GARANTES</div>
        <div class="card-body">
          <ul>
            <li><strong>CRC (Cauca):</strong> inspección hídrica y medida preventiva.</li>
            <li><strong>MinTrabajo Cauca:</strong> inspección por OPS encubiertas.</li>
            <li><strong>Defensoría y Personería:</strong> defensa comunitaria y veeduría.</li>
            <li><strong>Sec. Salud y Procuraduría</strong> Ambiental y Agraria.</li>
          </ul>
        </div>
      </div>
      <div class="arrow">&#10140;</div>
      <div class="card navy">
        <div class="card-head">3. ACCIÓN PÚBLICA</div>
        <div class="card-body">
          <ul>
            <li><strong>Reclamación previa</strong> (Art. 144 CPACA, 15 días hábiles).</li>
            <li><strong>Acción Popular</strong> (Art. 88 C.P. y Ley 472 de 1998).</li>
            <li><strong>Medida cautelar urgente:</strong> cese de vertimiento y agua potable provisional.</li>
          </ul>
        </div>
      </div>
      <div class="arrow">&#10140;</div>
      <div class="card emerald">
        <div class="card-head">4. RESTABLECIMIENTO</div>
        <div class="card-body">
          <ul>
            <li>PTAR certificada por CRC y datos ambientales abiertos.</li>
            <li>Restauración de huertas y seguridad alimentaria.</li>
            <li>Contratos laborales reales con EPS, ARL y pensión.</li>
            <li>Comité judicial de verificación.</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <div class="foot">
    <span>Fuente: Constitución Política (Arts. 1, 13, 25, 53, 58, 79, 80, 88), Ley 472/1998, CPACA, Acuerdo de Escazú y Guía 11 SENA.</span>
    <span>SENA · CTPI Popayán (Ficha 3186681) · GA11-210201501-AA4-EV01</span>
  </div>
</body>
</html>
"""


def main():
    tmp_html = ASSETS_DIR / "_tmp_fig.html"
    tmp_html.write_text(HTML, encoding="utf-8")
    try:
        subprocess.run(
            [
                "google-chrome",
                "--headless",
                "--disable-gpu",
                "--no-sandbox",
                "--hide-scrollbars",
                "--force-device-scale-factor=2",
                f"--window-size={WIDTH},1400",
                f"--screenshot={OUT_PNG}",
                tmp_html.as_uri(),
            ],
            check=True,
            capture_output=True,
        )
    finally:
        tmp_html.unlink(missing_ok=True)

    with Image.open(OUT_PNG) as im:
        im = im.convert("RGB")
        w, h = im.size
        pix = im.load()
        last_row = 0
        for y in range(h - 1, -1, -1):
            if any(sum(pix[x, y]) < 740 for x in range(0, w, 6)):
                last_row = y
                break
        target_h = min(h, last_row + 28)
        im.crop((0, 0, w, target_h)).save(OUT_PNG)
        print(f"OK: {OUT_PNG} ({w}x{target_h})")


if __name__ == "__main__":
    main()
