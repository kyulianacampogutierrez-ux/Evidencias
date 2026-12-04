#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE GRÁFICO SOBRE LA NEGOCIACIÓN COLECTIVA (.JPG)
# Evidencia: GA11-210201501-AA2-EV03
# Salidas en JPG de alta calidad (95%):
#   - GA11-210201501-AA2-EV03_Grafico_Negociacion_Colectiva.jpg (1 hoja completa)
#   - Hoja_1_Tipos_y_Caracteristicas_Negociacion.jpg (hoja 1 de 2)
#   - Hoja_2_Finalidad_OIT_y_Estrategia.jpg (hoja 2 de 2)
# ==============================================================================

import os
import subprocess
from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
GRAF_DIR = os.path.join(BASE_DIR, 'assets', 'graficos')
os.makedirs(GRAF_DIR, exist_ok=True)

CHROME = 'google-chrome'
WIDTH = 1200

CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1200px;
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #ffffff;
  color: #0f172a;
  padding: 32px 38px 26px 38px;
}
.head {
  display: flex; justify-content: space-between; align-items: flex-end;
  border-left: 12px solid #16a34a; padding-left: 18px; margin-bottom: 20px;
}
.head-left { max-width: 820px; }
.tag {
  display: inline-block; background: #16a34a; color: #fff;
  font-size: 14px; font-weight: 800; letter-spacing: 1.1px;
  padding: 4px 14px; border-radius: 999px; margin-bottom: 8px;
}
.head h1 { font-size: 35px; line-height: 1.12; color: #0f172a; }
.head p  { font-size: 17px; color: #475569; margin-top: 5px; line-height: 1.3; }
.head-meta {
  text-align: right; font-size: 13.5px; color: #334155;
  background: #f0fdf4; border: 1.5px solid #bbf7d0; border-radius: 10px;
  padding: 9px 13px; line-height: 1.38;
}
.head-meta b { color: #14532d; }

.sec {
  border: 2.5px solid #cbd5e1; border-radius: 14px; background: #f8fafc;
  padding: 15px 18px; margin-bottom: 15px;
}
.sec.dark {
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
  border-color: #16a34a; color: #ffffff;
}
.sec.green { background: #f0fdf4; border-color: #16a34a; }
.sec.blue  { background: #eff6ff; border-color: #2563eb; }
.sec.amber { background: #fffbeb; border-color: #d97706; }

.sec-title {
  display: flex; justify-content: space-between; align-items: center;
  margin-bottom: 11px;
}
.sec-title h2 { font-size: 21px; color: #0f172a; }
.sec.dark .sec-title h2 { color: #ffffff; }
.sec-pill {
  font-size: 12px; font-weight: 800; letter-spacing: .8px;
  padding: 3px 11px; border-radius: 999px; color: #fff; background: #16a34a;
}
.sec.blue .sec-pill  { background: #2563eb; }
.sec.amber .sec-pill { background: #d97706; }

.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 13px; }
.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 11px; }
.grid5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; }

.card {
  background: #ffffff; border: 1.8px solid #e2e8f0; border-radius: 10px;
  padding: 11px 13px;
}
.card.border-red   { border-top: 5px solid #dc2626; }
.card.border-green { border-top: 5px solid #16a34a; }
.card.border-blue  { border-top: 5px solid #2563eb; }
.card.border-amber { border-top: 5px solid #d97706; }
.card.border-dark  { border-top: 5px solid #0f172a; }

.card h3 { font-size: 16px; color: #0f172a; margin-bottom: 5px; line-height: 1.2; }
.card p  { font-size: 13.5px; color: #334155; line-height: 1.35; }
.card .ex {
  margin-top: 6px; padding-top: 5px; border-top: 1px dashed #cbd5e1;
  font-size: 12.6px; color: #14532d; line-height: 1.3;
}

.dark-card {
  background: rgba(255, 255, 255, .08); border: 1.5px solid rgba(255, 255, 255, .22);
  border-radius: 10px; padding: 11px 13px;
}
.dark-card h3 { font-size: 16px; color: #86efac; margin-bottom: 4px; }
.dark-card p  { font-size: 13.4px; color: #e2e8f0; line-height: 1.35; }

.subbar {
  margin-top: 11px; background: #ffffff; border: 1.8px solid #cbd5e1;
  border-radius: 10px; padding: 9px 13px;
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px;
}
.subbar-item b { display: block; font-size: 13px; color: #14532d; margin-bottom: 2px; }
.subbar-item span { display: block; font-size: 12.3px; color: #334155; line-height: 1.28; }

.foot {
  margin-top: 8px; font-size: 13px; color: #64748b;
  border-top: 2px solid #e2e8f0; padding-top: 9px;
  display: flex; justify-content: space-between;
}
"""

BLOQUE_TIPOS = """
<div class="sec blue">
  <div class="sec-title">
    <h2>1. &iquest;Qu&eacute; tipos de negociaci&oacute;n existen?</h2>
    <span class="sec-pill">ENFOQUES Y MODALIDADES LEGALES</span>
  </div>
  <div class="grid2">
    <div class="card border-red">
      <h3>Negociaci&oacute;n Distributiva (Posicional / Suma Cero)</h3>
      <p>Se centra en repartir un recurso limitado (ej. incremento salarial fijo). Lo que gana una parte lo cede la otra mediante posturas r&iacute;gidas y pulso de fuerzas.</p>
      <div class="ex"><b>Ejemplo:</b> discusi&oacute;n exclusiva sobre porcentaje de aumento anual sin abordar beneficios integrales.</div>
    </div>
    <div class="card border-green">
      <h3>Negociaci&oacute;n Integrativa (Colaborativa / Ganar-Ganar)</h3>
      <p>Explora los intereses comunes de trabajadores y empresa para ampliar el beneficio mutuo: bienestar, capacitaci&oacute;n, seguridad ocupacional y productividad compartida.</p>
      <div class="ex"><b>Ejemplo:</b> acordar horario flexible, formaci&oacute;n SENA y bonos ligados a metas de calidad.</div>
    </div>
  </div>
  <div class="subbar">
    <div class="subbar-item"><b>Convenci&oacute;n Colectiva</b><span>Art. 467 CST: entre sindicato(s) y empleador(es) en el sector privado.</span></div>
    <div class="subbar-item"><b>Pacto Colectivo</b><span>Art. 481 CST: con trabajadores no sindicalizados (prohibido para discriminar).</span></div>
    <div class="subbar-item"><b>Acuerdo Sector P&uacute;blico</b><span>Decreto 160/2014 y Convenio 151 OIT: pliego de solicitudes de empleados p&uacute;blicos.</span></div>
    <div class="subbar-item"><b>Contrato Sindical</b><span>Art. 482 CST: el sindicato asume directamente la prestaci&oacute;n de un servicio u obra.</span></div>
  </div>
</div>
"""

BLOQUE_CARACTERISTICAS = """
<div class="sec">
  <div class="sec-title">
    <h2>2. &iquest;Cu&aacute;les son las caracter&iacute;sticas de la negociaci&oacute;n colectiva?</h2>
    <span class="sec-pill">RASGOS ESENCIALES</span>
  </div>
  <div class="grid5">
    <div class="card border-green">
      <h3>Voluntariedad y Buena Fe</h3>
      <p>Las partes dialogan libremente sin imposici&oacute;n arbitraria, con informaci&oacute;n veraz y &aacute;nimo real de acuerdo.</p>
    </div>
    <div class="card border-blue">
      <h3>Bilateralidad Representativa</h3>
      <p>Requiere contrapartes leg&iacute;timas: organizaci&oacute;n sindical (o coalici&oacute;n) y empleador o asociaci&oacute;n patronal.</p>
    </div>
    <div class="card border-amber">
      <h3>Proceso Reglado por Etapas</h3>
      <p>Sigue fases claras: pliego de peticiones, arreglo directo (20+20 d&iacute;as), mediaci&oacute;n o decisi&oacute;n colectiva.</p>
    </div>
    <div class="card border-dark">
      <h3>Fuerza Vinculante</h3>
      <p>Obliga a las partes y rige los contratos vigentes tras su dep&oacute;sito ante MinTrabajo en 15 d&iacute;as (Art. 469 CST).</p>
    </div>
    <div class="card border-green">
      <h3>Progresividad Protectora</h3>
      <p>Mejora los pisos m&iacute;nimos del CST y la Constituci&oacute;n; nunca puede pactarse por debajo de derechos irrenunciables.</p>
    </div>
  </div>
</div>
"""

BLOQUE_FINALIDAD = """
<div class="sec green">
  <div class="sec-title">
    <h2>3. &iquest;Cu&aacute;l es la finalidad de la negociaci&oacute;n colectiva?</h2>
    <span class="sec-pill">PROP&Oacute;SITO SOCIAL Y JUR&Iacute;DICO</span>
  </div>
  <div class="grid4">
    <div class="card border-green">
      <h3>Regular Condiciones Dignas</h3>
      <p>Fijar salarios justos, jornadas razonables, primas extralegales, bienestar familiar y entornos seguros (SST).</p>
    </div>
    <div class="card border-blue">
      <h3>Equilibrar el Poder Laboral</h3>
      <p>Compensar la subordinaci&oacute;n individual dando voz colectiva y capacidad de concertaci&oacute;n a los trabajadores.</p>
    </div>
    <div class="card border-amber">
      <h3>Garantizar la Paz Laboral</h3>
      <p>Prevenir y resolver conflictos de intereses mediante el di&aacute;logo pac&iacute;fico antes de llegar a paros o litigios.</p>
    </div>
    <div class="card border-dark">
      <h3>Sostenibilidad y Productividad</h3>
      <p>Reducir la rotaci&oacute;n de personal, fortalecer el clima organizacional y alinear el bienestar con la eficiencia.</p>
    </div>
  </div>
</div>
"""

BLOQUE_OIT = """
<div class="sec dark">
  <div class="sec-title">
    <h2>4. &iquest;Qu&eacute; promueve la OIT con respecto a la negociaci&oacute;n colectiva?</h2>
    <span class="sec-pill">CONVENIOS 98, 151 Y 154 OIT</span>
  </div>
  <div class="grid3">
    <div class="dark-card">
      <h3>Convenio 98 (1949) &bull; Libertad y Est&iacute;mulo</h3>
      <p>Proh&iacute;be toda discriminaci&oacute;n o injerencia antisindical (Arts. 1&ndash;2) y obliga a los Estados a estimular la negociaci&oacute;n voluntaria de contratos colectivos (Art. 4).</p>
    </div>
    <div class="dark-card">
      <h3>Convenio 154 (1981) &bull; Fomento en Todo Nivel</h3>
      <p>Exige promover la negociaci&oacute;n en todas las ramas econ&oacute;micas (empresa, sector, regi&oacute;n), garantizando acceso a informaci&oacute;n y mecanismos &aacute;giles de soluci&oacute;n de conflictos.</p>
    </div>
    <div class="dark-card">
      <h3>Di&aacute;logo Social y Trabajo Decente</h3>
      <p>Consagra la negociaci&oacute;n colectiva como derecho humano fundamental (Declaraci&oacute;n OIT 1998/2022) y motor del tripartismo entre Estado, empleadores y sindicatos.</p>
    </div>
  </div>
</div>
"""

BLOQUE_RUTA = """
<div class="sec amber">
  <div class="sec-title">
    <h2>5. Estrategia de Negociaci&oacute;n y Mecanismos de Protecci&oacute;n en Colombia (IE-GA11-210201501-AA2-EV03)</h2>
    <span class="sec-pill">APLICACI&Oacute;N PR&Aacute;CTICA</span>
  </div>
  <div class="grid4">
    <div class="card border-amber">
      <h3>Paso 1: Diagn&oacute;stico y Pliego</h3>
      <p>Asamblea aprueba pliego de peticiones (Art. 432 CST); su presentaci&oacute;n activa el fuero circunstancial contra despidos.</p>
    </div>
    <div class="card border-blue">
      <h3>Paso 2: Arreglo Directo</h3>
      <p>Mesa bipartita de negociaci&oacute;n integrativa durante 20 d&iacute;as calendario (prorrogables 20 m&aacute;s, Art. 434 CST).</p>
    </div>
    <div class="card border-green">
      <h3>Paso 3: Acuerdo y Dep&oacute;sito</h3>
      <p>Firma de Convenci&oacute;n Colectiva y dep&oacute;sito en MinTrabajo (15 d&iacute;as). Si no hay acuerdo: huelga pac&iacute;fica o arbitramento.</p>
    </div>
    <div class="card border-dark">
      <h3>Paso 4: Protecci&oacute;n Ciudadana</h3>
      <p>Ante negativa patronal o represalias: querella ante MinTrabajo, Tutela por libertad sindical y queja ante OIT.</p>
    </div>
  </div>
</div>
"""


def _render_jpg(nombre, titulo_tag, subtitulo, bloques, alto=2100):
    cuerpo = f"""
    <div class="head">
      <div class="head-left">
        <span class="tag">{titulo_tag}</span>
        <h1>La Negociaci&oacute;n Colectiva en el Mundo del Trabajo</h1>
        <p>{subtitulo}</p>
      </div>
      <div class="head-meta">
        <b>Karen Yuliana Campo</b><br>
        ADSO &bull; Ficha 3186681<br>
        SENA CTPI Popay&aacute;n, Cauca
      </div>
    </div>
    {bloques}
    <div class="foot">
      <span>Fuente: Constituci&oacute;n Pol&iacute;tica de Colombia (Arts. 39, 55, 56), CST (Arts. 432&ndash;484), Decreto 160/2014, Convenios 98, 151 y 154 OIT, Componente Formativo SENA.</span>
      <span>GA11-210201501-AA2-EV03</span>
    </div>
    """
    html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
    <style>{CSS}</style></head><body>{cuerpo}</body></html>"""
    tmp_html = os.path.join(GRAF_DIR, f'_{nombre}.html')
    tmp_png = os.path.join(GRAF_DIR, f'_{nombre}.png')
    out_jpg = os.path.join(GRAF_DIR, f'{nombre}.jpg')
    with open(tmp_html, 'w', encoding='utf-8') as f:
        f.write(html)
    subprocess.run([
        CHROME, '--headless', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
        '--force-device-scale-factor=2',
        f'--window-size={WIDTH},{alto}',
        f'--screenshot={tmp_png}',
        f'file://{tmp_html}',
    ], check=True, capture_output=True)
    os.remove(tmp_html)

    with Image.open(tmp_png) as im:
        im = im.convert('RGB')
        ancho, altura = im.size
        pixeles = im.load()
        ultima = 0
        for y in range(altura - 1, -1, -1):
            if any(sum(pixeles[x, y]) < 720 for x in range(0, ancho, 6)):
                ultima = y
                break
        objetivo = min(altura, ultima + 36)
        im_rec = im.crop((0, 0, ancho, objetivo))
        im_rec.save(out_jpg, 'JPEG', quality=95, optimize=True)
    os.remove(tmp_png)
    print(f'  [OK] {os.path.basename(out_jpg)} {ancho}x{objetivo} ({os.path.getsize(out_jpg) / 1024:.1f} KB)')
    return out_jpg


def main():
    print('=== GENERANDO GRÁFICOS .JPG GA11-210201501-AA2-EV03 ===')
    _render_jpg(
        'GA11-210201501-AA2-EV03_Grafico_Negociacion_Colectiva',
        'EVIDENCIA GA11-210201501-AA2-EV03 &bull; GR&Aacute;FICO SÍNTESIS (1 HOJA)',
        'Tipos de negociaci&oacute;n, caracter&iacute;sticas, finalidad, promoci&oacute;n OIT y estrategia normativa en Colombia',
        BLOQUE_TIPOS + BLOQUE_CARACTERISTICAS + BLOQUE_FINALIDAD + BLOQUE_OIT + BLOQUE_RUTA,
        alto=2600,
    )
    _render_jpg(
        'Hoja_1_Tipos_y_Caracteristicas_Negociacion',
        'HOJA 1 DE 2 &bull; GA11-210201501-AA2-EV03',
        'Tipos de negociaci&oacute;n colectiva y caracter&iacute;sticas esenciales en el marco legal colombiano',
        BLOQUE_TIPOS + BLOQUE_CARACTERISTICAS,
        alto=1500,
    )
    _render_jpg(
        'Hoja_2_Finalidad_OIT_y_Estrategia',
        'HOJA 2 DE 2 &bull; GA11-210201501-AA2-EV03',
        'Finalidad de la negociaci&oacute;n colectiva, est&aacute;ndares de la OIT y estrategia de soluci&oacute;n de conflictos',
        BLOQUE_FINALIDAD + BLOQUE_OIT + BLOQUE_RUTA,
        alto=1600,
    )
    print('=== GRÁFICOS COMPLETADOS ===')


if __name__ == '__main__':
    main()
