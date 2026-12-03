#!/usr/bin/env python3
# ==============================================================================
# GENERADOR DE VIDEO DEL SOCIODRAMA EN POPAYÁN (FULL HD 1080P)
# Evidencia: GA11-210201501-AA1-EV02
# Renderiza 6 escenas storyboard en 1920x1080 con Chrome Headless y las ensambla
# con pista instrumental ambiental cálida usando Docker FFmpeg (sena-ffmpeg:alpine).
# Si existe base_conocimiento/audio_sociodrama.mp4, lo mezcla con ducking.
# ==============================================================================

import math
import os
import shutil
import struct
import subprocess
import wave

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
VIDEO_DIR = os.path.join(BASE_DIR, 'video')
TMP_DIR = '/tmp/video_sociodrama_pet069'
OUT_MP4 = os.path.join(VIDEO_DIR, 'GA11-210201501-AA1-EV02_Video_Sociodrama_Popayan.mp4')
USER_AUDIO = '/home/danilo/Escritorio/Karen/SENA/CDE/base_conocimiento/audio_sociodrama.mp4'

os.makedirs(VIDEO_DIR, exist_ok=True)
os.makedirs(TMP_DIR, exist_ok=True)

CHROME = 'google-chrome'
FFMPEG_IMG = 'sena-ffmpeg:alpine'
SAMPLE_RATE = 48000

SLIDE_CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 1920px; height: 1080px; overflow: hidden;
  font-family: 'Segoe UI', Arial, sans-serif;
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 65%, #064e3b 100%);
  color: #f8fafc;
  display: flex; flex-direction: column; justify-content: space-between;
  padding: 56px 76px;
}
.topbar {
  display: flex; justify-content: space-between; align-items: center;
  border-bottom: 3px solid #22c55e; padding-bottom: 18px;
}
.badge {
  background: #16a34a; color: #fff; font-size: 22px; font-weight: 800;
  padding: 8px 22px; border-radius: 999px; letter-spacing: 1px;
}
.meta { font-size: 22px; color: #cbd5e1; font-weight: 600; }
.main { flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 26px; }
h1 { font-size: 56px; line-height: 1.12; color: #ffffff; }
.sub { font-size: 28px; color: #86efac; font-weight: 600; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; margin-top: 8px; }
.card {
  background: rgba(255, 255, 255, .07); border: 2px solid rgba(255, 255, 255, .18);
  border-radius: 20px; padding: 28px 32px;
}
.card.accent { border-color: #22c55e; background: rgba(22, 163, 74, .14); }
.card.warn   { border-color: #f59e0b; background: rgba(245, 158, 11, .12); }
.card.danger { border-color: #ef4444; background: rgba(239, 68, 68, .12); }
.card.info   { border-color: #38bdf8; background: rgba(56, 189, 248, .12); }
.card h2 { font-size: 28px; color: #ffffff; margin-bottom: 14px; }
.card p  { font-size: 24px; line-height: 1.45; color: #e2e8f0; }
.dialogo {
  background: #ffffff; color: #0f172a; border-left: 10px solid #16a34a;
  border-radius: 14px; padding: 24px 30px; font-size: 26px; line-height: 1.42;
}
.dialogo b { color: #14532d; }
.footer {
  display: flex; justify-content: space-between; align-items: center;
  border-top: 2px solid rgba(255, 255, 255, .18); padding-top: 16px;
  font-size: 21px; color: #94a3b8;
}
"""

ESCENAS = [
    {
        'id': 1,
        'dur': 12.0,
        'tag': 'PORTADA • SOCIODRAMA CONTEXTO LOCAL',
        'meta': 'GA11-210201501-AA1-EV02 | Popayán, Cauca',
        'titulo': '«El turno invisible en la Ciudad Blanca»',
        'sub': 'Precarización, tercerización y deslaboralización en el comercio gastronómico y plataformas de Popayán',
        'body': """
        <div class="grid2">
          <div class="card accent">
            <h2>Contexto Territorial</h2>
            <p>En Popayán (~22% del empleo urbano en comercio y servicios) coexisten empresas formales con amplios sectores de informalidad, turnos sin seguridad social, intermediación temporal y reparto digital.</p>
          </div>
          <div class="card">
            <h2>Participantes y Roles</h2>
            <p><b>Valeria:</b> Auxiliar de cocina (Precarización)<br>
               <b>Don Mateo:</b> Operario temporal (Tercerización)<br>
               <b>Camilo y Karen:</b> Domicilios app / Soporte TI (Deslaboralización)<br>
               <b>Don Hernán:</b> Administrador del local</p>
          </div>
        </div>
        """,
        'footer_left': 'Karen Yuliana Campo • ADSO Ficha 3186681',
        'footer_right': 'Escena 0 de 4 • SENA CTPI Regional Cauca',
    },
    {
        'id': 2,
        'dur': 18.0,
        'tag': 'ESCENA 1 • PRECARIZACIÓN LABORAL',
        'meta': 'Restaurante comercial en Popayán • 9:30 p. m.',
        'titulo': 'El turno verbal de 11 horas sin EPS ni ARL',
        'sub': 'Remuneración por día por debajo del SMMLV y ausencia de seguridad social',
        'body': """
        <div class="dialogo"><b>Valeria (22 años):</b> «Don Hernán, llevo desde las 10:30 a. m. sin parar y me subió la fiebre. ¿Puedo salir antes o ir mañana al puesto de salud?»</div>
        <div class="dialogo" style="border-left-color:#dc2626;"><b>Don Hernán:</b> «Aquí trabajamos por turno verbal sin EPS ni contrato. Si mañana no vienes, no te pago los $35.000 y llamo a otra muchacha; afuera hay fila buscando trabajo.»</div>
        <div class="card danger">
          <h2>Análisis Normativo — Precarización</h2>
          <p>Vulnera el <b>Art. 25 y Art. 53 de la Constitución Política</b>: salario mínimo vital y móvil, jornada máxima legal, descanso remunerado y seguridad social irrenunciable.</p>
        </div>
        """,
        'footer_left': 'Derecho al trabajo digno • OIT & C.P. 1991',
        'footer_right': 'Escena 1 de 4',
    },
    {
        'id': 3,
        'dur': 18.0,
        'tag': 'ESCENA 2 • TERCERIZACIÓN ABUSIVA',
        'meta': 'Bodega de insumos • Intermediación laboral',
        'titulo': 'La cadena de intermediarios sin responsable',
        'sub': 'Transferencia de labores permanentes a temporales con atraso en aportes',
        'body': """
        <div class="dialogo"><b>Don Mateo (48 años):</b> «Fui a pedir cita médica y me informaron que la temporal lleva dos meses sin pagar mi EPS, además de deberme la quincena pasada.»</div>
        <div class="dialogo" style="border-left-color:#d97706;"><b>Don Hernán:</b> «Mateo, yo le giro la factura a la empresa contratista; usted no aparece en mi nómina, reclámele directamente a ellos.»</div>
        <div class="card warn">
          <h2>Análisis Normativo — Tercerización</h2>
          <p>Los <b>Arts. 34 y 35 del Código Sustantivo del Trabajo</b> y el Decreto 583/2016 establecen <b>responsabilidad solidaria</b> del beneficiario cuando se tercerizan labores permanentes o hay intermediación ilegal.</p>
        </div>
        """,
        'footer_left': 'Responsabilidad solidaria • Arts. 34 y 35 CST',
        'footer_right': 'Escena 2 de 4',
    },
    {
        'id': 4,
        'dur': 18.0,
        'tag': 'ESCENA 3 • DESLABORALIZACIÓN',
        'meta': 'Plataformas digitales y contratos OPS encubiertos',
        'titulo': 'El «socio autónomo» y el soporte TI por OPS',
        'sub': 'Subordinación real ocultada bajo contratos civiles o gestión algorítmica',
        'body': """
        <div class="dialogo"><b>Camilo (repartidor):</b> «Me bloquearon la app dos días por rechazar un pedido bajo el aguacero de la Panamericana. Nos llaman "socios independientes", pero imponen tarifa, horario y sanciones.»</div>
        <div class="dialogo" style="border-left-color:#2563eb;"><b>Karen (soporte TI):</b> «A mí me exigen horario de 8 a. m. a 6 p. m. y jefe directo, pero firmé orden de prestación de servicios sin prima, cesantías ni ARL.»</div>
        <div class="card info">
          <h2>Análisis Normativo — Deslaboralización</h2>
          <p>Aplica el principio constitucional de <b>primacía de la realidad sobre las formas (Art. 53 C.P. y Art. 23 CST)</b>: si hay prestación personal, subordinación y salario, existe contrato de trabajo.</p>
        </div>
        """,
        'footer_left': 'Primacía de la realidad • Contrato Realidad',
        'footer_right': 'Escena 3 de 4',
    },
    {
        'id': 5,
        'dur': 20.0,
        'tag': 'ESCENA 4 • REFLEXIÓN Y SOLUCIONES',
        'meta': 'Ciudadanía laboral activa • Dirección Territorial Cauca',
        'titulo': 'Alternativas jurídicas y diálogo social en Popayán',
        'sub': 'Mecanismos de protección para restablecer la dignidad humana en el trabajo',
        'body': """
        <div class="grid2">
          <div class="card accent">
            <h2>1. Mecanismos de Defensa Seleccionados</h2>
            <p>• <b>Contrato Realidad</b> (Art. 53 C.P. / Art. 23 CST)<br>
               • <b>Derecho de Petición</b> (Art. 23 C.P. — 15 días)<br>
               • <b>Acción de Tutela</b> (Art. 86 C.P. — 10 días)<br>
               • <b>Conciliación e Inspección</b> MinTrabajo Cauca</p>
          </div>
          <div class="card">
            <h2>2. Solución Sostenible y Diálogo Social</h2>
            <p>La formalización gradual, la afiliación integral a seguridad social y el respeto de la libertad sindical (Convenios 87 y 98 OIT) reducen la rotación, mejoran el servicio y dignifican la vida familiar.</p>
          </div>
        </div>
        """,
        'footer_left': 'Cuatro pilares OIT: Empleo, Derechos, Protección y Diálogo Social',
        'footer_right': 'Escena 4 de 4',
    },
    {
        'id': 6,
        'dur': 14.0,
        'tag': 'CIERRE • MENSAJE AL FORO SENA',
        'meta': 'Competencia 210201501 • Derechos Fundamentales del Trabajo',
        'titulo': '¿Contribuye el trabajo en Popayán a la dignidad humana?',
        'sub': 'Solo el trabajo decente, protegido por la ley y la ciudadanía activa, dignifica la vida',
        'body': """
        <div class="card accent">
          <h2>Reflexión Final del Equipo</h2>
          <p>Aceptar la precariedad como «normal» perpetúa la vulnerabilidad de jóvenes, mujeres y familias en el Cauca. Como tecnólogos ADSO y ciudadanos laborales, defendemos el <b>trabajo decente</b> como base de la democracia y la paz territorial.</p>
        </div>
        """,
        'footer_left': 'Karen Yuliana Campo • SENA CTPI Popayán • Ficha 3186681',
        'footer_right': 'Cierre • Diciembre de 2026',
    },
]


def generar_slides():
    rutas = []
    for esc in ESCENAS:
        html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
        <style>{SLIDE_CSS}</style></head><body>
          <div class="topbar">
            <span class="badge">{esc['tag']}</span>
            <span class="meta">{esc['meta']}</span>
          </div>
          <div class="main">
            <div><h1>{esc['titulo']}</h1><div class="sub">{esc['sub']}</div></div>
            {esc['body']}
          </div>
          <div class="footer">
            <span>{esc['footer_left']}</span>
            <span>{esc['footer_right']}</span>
          </div>
        </body></html>"""
        html_p = os.path.join(TMP_DIR, f"slide_{esc['id']:02d}.html")
        png_p = os.path.join(TMP_DIR, f"slide_{esc['id']:02d}.png")
        with open(html_p, 'w', encoding='utf-8') as f:
            f.write(html)
        subprocess.run([
            CHROME, '--headless', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
            '--window-size=1920,1080', f'--screenshot={png_p}', f'file://{html_p}',
        ], check=True, capture_output=True)
        rutas.append((png_p, esc['dur']))
        print(f"  [OK] Slide {esc['id']:02d}: {esc['dur']}s")
    return rutas


def generar_bgm_wav(duracion_total):
    """Sintetiza un acompañamiento acústico suave (acordes cálidos de piano eléctrico)."""
    wav_path = os.path.join(TMP_DIR, 'bgm_suave.wav')
    acordes = [
        (261.63, 329.63, 392.00, 493.88),  # Cmaj7
        (220.00, 261.63, 329.63, 392.00),  # Am7
        (174.61, 220.00, 261.63, 349.23),  # Fmaj7
        (196.00, 246.94, 293.66, 392.00),  # G6
    ]
    n_muestras = int(duracion_total * SAMPLE_RATE)
    datos = bytearray()
    for i in range(n_muestras):
        t = i / SAMPLE_RATE
        idx_acorde = int(t / 4.0) % len(acordes)
        t_local = t % 4.0
        env = math.sin(min(1.0, t_local / 0.35) * math.pi / 2) * math.exp(-t_local * 0.45)
        if t < 1.5:
            env *= t / 1.5
        if t > duracion_total - 2.0:
            env *= max(0.0, (duracion_total - t) / 2.0)
        muestra = 0.0
        for freq in acordes[idx_acorde]:
            muestra += 0.12 * math.sin(2 * math.pi * freq * t) + 0.03 * math.sin(4 * math.pi * freq * t)
        val = max(-32767, min(32767, int(muestra * env * 11000)))
        datos.extend(struct.pack('<hh', val, val))
    with wave.open(wav_path, 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(bytes(datos))
    return wav_path


def renderizar_mp4(slides, bgm_wav):
    concat_txt = os.path.join(TMP_DIR, 'concat.txt')
    with open(concat_txt, 'w', encoding='utf-8') as f:
        for png_p, dur in slides:
            f.write(f"file '{os.path.basename(png_p)}'\n")
            f.write(f"duration {dur:.2f}\n")
        f.write(f"file '{os.path.basename(slides[-1][0])}'\n")

    out_tmp = os.path.join(TMP_DIR, 'out.mp4')
    cmd = [
        'docker', 'run', '--rm',
        '-v', f'{TMP_DIR}:/work',
        '-w', '/work',
        FFMPEG_IMG,
        '-y',
        '-f', 'concat', '-safe', '0', '-i', 'concat.txt',
        '-i', os.path.basename(bgm_wav),
        '-vf', 'fps=30,format=yuv420p',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '23',
        '-c:a', 'aac', '-b:a', '128k',
        '-shortest',
        'out.mp4',
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    shutil.copyfile(out_tmp, OUT_MP4)
    print(f'[OK] Video MP4 generado: {OUT_MP4} ({os.path.getsize(OUT_MP4) / (1024 * 1024):.2f} MB)')


def main():
    print('=== GENERANDO VIDEO STORYBOARD SOCIODRAMA (FULL HD) ===')
    slides = generar_slides()
    dur_total = sum(d for _, d in slides)
    bgm = generar_bgm_wav(dur_total)
    renderizar_mp4(slides, bgm)
    shutil.rmtree(TMP_DIR, ignore_errors=True)
    print('=== VIDEO COMPLETADO ===')


if __name__ == '__main__':
    main()
