"""Monta un Short: corta tu voz en frases, encadena los planos, añade el gancho y subtítulos palabra a palabra.

Es el script del Short «0 €». Para el tuyo, cambia lo que está en MAYÚSCULAS arriba:
VOZ, TRANSCRIPCION, FRASES, CORREGIR, los textos del gancho y del final, y la lista CLIPS.

Uso (desde esta carpeta):  python montar.py
Necesita: ffmpeg, tu grabación (VOZ), su transcripción (scripts/transcribir.py)
y los fotogramas renderizados de cada plano en ../planos/<plano>/frames/.
Salida: short.mp4 (1080x1920, 30 fps, voz a -14 LUFS, sin música).
"""
import json, subprocess
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PLANOS = AQUI.parent / "planos"
TMP = AQUI / "tmp"; TMP.mkdir(exist_ok=True)
FPS = 30
GAP = 0.06          # pausa entre frases (más pequeña = más ágil)
VOZ = "voz.m4a"                     # tu grabación, de un tirón y con pausas
TRANSCRIPCION = "transcripcion.json"  # sale de scripts/transcribir.py
PALABRAS_POR_TROZO = 2
TAM = {"hook": 118, "sub": 92, "cta": 124}   # tamaño de letra

# --- 1. Frases de la voz (segundos en la grabación) y corrección de palabras ---
FRASES = [  # (inicio, fin) de cada frase en tu grabación, en segundos: míralos en la transcripción
    (0.80, 3.28),    # Esta animación me ha costado 0 euros
    (4.36, 6.60),    # Ni un euro en generadores de vídeo con IA
    (7.15, 11.40),   # La hace Claude manejando Blender, un programa gratis en mi propio PC
    (12.18, 16.84),  # Yo le describo el plano, me enseña un fotograma y lo renderiza en un minuto
    (17.28, 19.44),  # Solo con una gráfica gaming normal
    (19.82, 22.10),  # ¿Quieres el método? Comenta «3D»
]
CORREGIR = {"ella": "IA", "nia": "IA", "cloud": "Claude", "blender": "Blender", "3d": "3D", "pc": "PC",
            "video": "vídeo", "cero": "0", "euros": "€"}

def corregir(w):
    nucleo = w.strip(",.;:¿?¡!")
    return w.replace(nucleo, CORREGIR.get(nucleo.lower(), nucleo))

def run(cmd):
    print(" ".join(str(c) for c in cmd)[:200])
    subprocess.run([str(c) for c in cmd], check=True)

# --- 2. Línea de tiempo de la voz ---
t = 0.0
coloc = []  # (inicio_en_short, inicio_en_voz, fin_en_voz)
for a, b in FRASES:
    coloc.append((t, a, b))
    t += (b - a) + GAP
voz_fin = coloc[-1][0] + (coloc[-1][2] - coloc[-1][1])

# --- 3. Planos: (archivo de entrada, desde, hasta, fps_origen) en orden ---
def seq(plano, carpeta="frames"):
    return PLANOS / plano / carpeta / "frame_%04d.png"
# Cada plano empieza con su frase; el globo final cubre las dos últimas frases.
c = [x[0] for x in coloc]
corte_codigo = c[4]
TOTAL = round(voz_fin + 0.35, 2)
CLIPS = [
    (seq("globo"), 0.40, 0.40 + c[1]),                              # gancho
    (seq("contador"), 0.0, c[2] - c[1]),                            # 0 €
    (seq("huella", "frames_lento"), 0.0, c[3] - c[2]),              # render a cámara lenta: ver README
    (seq("codigo-6-cifras", "frames_lento"), 0.0, c[4] - c[3]),     # render a cámara lenta: ver README
    (seq("globo"), 8.0 - (TOTAL - c[4]), 8.0),                      # final con EUROPA
]

partes = []
for i, (src, a, b) in enumerate(CLIPS):
    out = TMP / f"parte{i}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-framerate", FPS, "-i", src, "-ss", f"{a:.3f}", "-to", f"{b:.3f}",
         "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-r", FPS, out])
    partes.append(out)
lista = TMP / "lista.txt"
lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
video = TMP / "video.mp4"
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", video])

# --- 4. Audio: recortes colocados, limpieza y volumen de redes ---
filtros, mezcla = [], []
for i, (ini, a, b) in enumerate(coloc):
    ms = int(ini * 1000)
    filtros.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.05:.3f}:d=0.05,adelay={ms}|{ms}[f{i}]")
    mezcla.append(f"[f{i}]")
filtros.append("".join(mezcla) + f"amix=inputs={len(coloc)}:normalize=0,apad,atrim=0:{TOTAL},"
               "highpass=f=80,afftdn=nf=-30,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,"
               "loudnorm=I=-13:TP=-1.5:LRA=7,alimiter=limit=0.89[voz]")
audio = TMP / "voz.wav"
run(["ffmpeg", "-v", "error", "-y", "-i", AQUI / VOZ, "-filter_complex", ";".join(filtros), "-map", "[voz]",
     "-ar", "48000", audio])

# --- 5. Subtítulos ASS: gancho fijo, subtítulos por palabra y llamada final ---
pal = json.loads((AQUI / TRANSCRIPCION).read_text(encoding="utf-8"))
palabras = [w for s in pal for w in s["words"]]

def ts(x):
    h, r = divmod(max(x, 0), 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"

ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       f"Style: Hook,Segoe UI Black,{TAM['hook']},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,7,3,8,70,70,140,1",
       f"Style: SubTop,Segoe UI Black,{TAM['sub']},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,6,2,8,40,40,170,1",
       f"Style: SubLow,Segoe UI Black,{TAM['sub']},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,6,2,2,40,40,330,1",
       f"Style: CTA,Segoe UI Black,{TAM['cta']},&H0000D7FF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,8,3,2,40,40,330,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
AMAR = r"{\c&H0000D7FF&}"; BLANCO = r"{\c&H00FFFFFF&}"

# Gancho: la frase entera desde el primer fotograma
ass.append(f"Dialogue: 1,{ts(0)},{ts(coloc[1][0])},Hook,,0,0,0,,{{\\fad(0,120)}}Esta animación\\Nme ha costado\\N{AMAR}{{\\fs{int(TAM['hook']*1.45)}}}0 €")

def palabras_de(a, b):
    return [w for w in palabras if w["start"] >= a - 0.25 and w["end"] <= b + 0.25]

for k, (ini, a, b) in enumerate(coloc[1:5], start=1):
    ws = [dict(w) for w in palabras_de(a, b)]
    if ws: ws[0]["word"] = ws[0]["word"][:1].upper() + ws[0]["word"][1:]   # mayúscula al empezar frase
    estilo = "SubLow" if ini >= corte_codigo - 0.01 else "SubTop"
    trozos = [ws[i:i + PALABRAS_POR_TROZO] for i in range(0, len(ws), PALABRAS_POR_TROZO)]
    for n, tr in enumerate(trozos):
        for j, w in enumerate(tr):
            ini_w = ini + max(w["start"], a) - a
            if j + 1 < len(tr):
                fin_w = ini + min(tr[j + 1]["start"], b) - a
            elif n + 1 < len(trozos):   # hasta que empieza el trozo siguiente: nunca dos a la vez
                fin_w = ini + min(trozos[n + 1][0]["start"], b) - a
            else:
                fin_w = ini + min(tr[-1]["end"], b) - a + 0.12
            txt = " ".join((AMAR if m == j else BLANCO) + corregir(x["word"]) for m, x in enumerate(tr))
            ass.append(f"Dialogue: 0,{ts(ini_w)},{ts(fin_w)},{estilo},,0,0,0,,{txt}")
# Llamada final: la pregunta encima, «Comenta 3D» debajo
ini6 = coloc[5][0]
_c = [w for w in palabras_de(coloc[5][1], coloc[5][2]) if w["word"].lower().startswith("comenta")]
cta_ini = ini6 + (_c[0]["start"] - coloc[5][1]) if _c else ini6 + 0.7
ass.append(f"Dialogue: 0,{ts(ini6)},{ts(TOTAL)},SubLow,,0,0,0,,{{\\pos(540,1430)}}¿Quieres el método?")
ass.append(f"Dialogue: 1,{ts(cta_ini)},{ts(TOTAL)},CTA,,0,0,0,,{{\\fad(120,0)\\pos(540,1570)}}Comenta «3D»")
(AQUI / "subtitulos.ass").write_text("\n".join(ass) + "\n", encoding="utf-8-sig")

# --- 6. Unir todo ---
run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", audio,
     "-vf", "subtitles=subtitulos.ass",
     "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-r", FPS,
     "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", AQUI / "short.mp4"])
print("TOTAL", TOTAL, "voz_fin", round(voz_fin, 2), "cortes", [round(c[0], 2) for c in coloc])
