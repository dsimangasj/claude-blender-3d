# Animaciones 3D con Claude + Blender, en tu propio PC

Así hago los planos 3D de mis Shorts: **Claude maneja Blender por mí.** Yo describo el plano con palabras, Claude lo construye, me enseña un fotograma para que lo apruebe y lo renderiza en mi ordenador. Sin generadores de vídeo de pago.

En este repositorio está todo lo mío para que lo puedas usar tal cual: la configuración del conector, las cuatro escenas del Short «0 €», los scripts para transcribir la voz y montar el vídeo, y las descripciones de los planos.

Hecho por **IA en casa** (@iaencasa1007 en TikTok y YouTube).

> **Lo que cuesta dinero, para que nadie se lleve sorpresas:** Blender, el conector y este repositorio son gratis, y el render se hace en tu PC. Lo que sí se paga es la suscripción a Claude: Claude Code necesita un plan de pago (Pro o superior).

---

## Qué hay aquí

| Carpeta o archivo | Qué es |
|---|---|
| `.mcp.json` | La conexión entre Claude Code y Blender, con versión fija, sin telemetría y en modo seguro. |
| `.claude/skills/blender-en-casa/` | La skill `/blender-en-casa`: el método para que Claude construya los planos. |
| `CLAUDE.md` | Las reglas de trabajo que Claude lee al abrir la carpeta: solo Blender, fotograma de prueba antes del vídeo, dónde guardar, etc. |
| `planos/` | Las cuatro escenas de Blender: `globo`, `contador`, `huella` y `codigo-6-cifras`. |
| `ejemplos/descripciones-de-planos.md` | Cómo describí cada plano. Sirve de plantilla para los tuyos. |
| `scripts/transcribir.py` | Transcribe tu voz palabra a palabra con Whisper, en local y gratis. |
| `scripts/rasterizar.py` | Crea las texturas del globo (tierra, fronteras y Europa) a partir del mapa de `datos/`. |
| `short/montar.py` | Monta el Short: corta tu voz en frases, une los planos a su ritmo y pone los subtítulos palabra a palabra. |
| `datos/` | Mapa de países de Natural Earth (dominio público). |

**Lo que no está aquí:** el kit de animación de @finnardley, que es suyo y lo reparte él, gratis. No te hace falta: el repositorio trae su propia skill (paso 4).

---

## Qué necesitas
- Un PC con una tarjeta gráfica decente. Yo uso una NVIDIA RTX 5070 de 12 GB; una gráfica gaming normal de las últimas generaciones sirve.
- [Blender](https://www.blender.org) 5.0 o posterior (gratis).
- [Claude Code](https://claude.com/claude-code), con un plan de pago de Claude.
- [uv](https://docs.astral.sh/uv/), que arranca el conector.
- Para montar el Short: [ffmpeg](https://ffmpeg.org) y Python 3.

---

## Paso 1. Instala Blender y elige la gráfica buena
1. Instala Blender desde blender.org.
2. **Edit → Preferences → System**. En **Cycles Render Devices**, elige **OptiX** y marca tu NVIDIA (con AMD, **HIP**).
3. Si tu portátil tiene dos gráficas: en Windows, **Configuración → Sistema → Pantalla → Gráficos**, añade Blender y elige **Alto rendimiento**.

## Paso 2. Instala el conector en Blender
El conector deja a Claude manejar Blender. Es de código abierto: [github.com/ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp).

> **Aviso:** el conector deja a Claude **ejecutar código dentro de Blender**. Lee su código antes de instalarlo (o pídele a Claude que lo revise contigo) y usa el modo seguro de este repositorio.

1. Descarga **addon.py** de ese repositorio.
2. En Blender: **Edit → Preferences → Add-ons**, flecha de arriba a la derecha → **Install from Disk** → elige `addon.py` y actívalo.
3. En la vista 3D, pulsa **N**, abre la pestaña **BlenderMCP** y pulsa el botón de conectar.
4. Deja desactivados los servicios externos (Poly Haven, Sketchfab, generadores 3D…) y **no actives las conexiones remotas**. El conector solo escucha en tu propio PC (puerto 9876).

## Paso 3. Conecta Claude Code con Blender
1. Instala uv. En Windows, en PowerShell:
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```
2. Descarga este repositorio (botón **Code → Download ZIP**, o `git clone`) y descomprímelo.
3. Abre Claude Code **en esa carpeta**, con Blender abierto y el conector conectado. Claude Code lee `.mcp.json` y te pedirá permiso para activar el servidor `blender`: acéptalo.
   ```json
   {
     "mcpServers": {
       "blender": {
         "command": "uvx",
         "args": ["mcp-for-blender==2.5.2"],
         "env": { "DISABLE_TELEMETRY": "true", "BLENDER_MCP_SAFE_MODE": "1" }
       }
     }
   }
   ```
   - `mcp-for-blender==2.5.2`: versión fija, para que no se actualice sola sin que la revises.
   - `DISABLE_TELEMETRY`: no envía datos de uso.
   - `BLENDER_MCP_SAFE_MODE`: el código que Claude ejecuta en Blender no puede tocar archivos ni programas de fuera.
4. Pídele: «Comprueba que estás conectado a Blender». Si te dice tu versión de Blender, ya está.

## Paso 4. La skill: lo que le enseña a Claude a hacer planos
Una skill es un archivo de instrucciones que Claude sigue cuando la llamas con `/`. Este repositorio trae una propia, en español: **`/blender-en-casa`** (en `.claude/skills/blender-en-casa/SKILL.md`). Recoge el método con el que hice estos planos:
- planificar el plano antes de construirlo;
- el estilo que se lee bien en un móvil (tarjetas, textos, luces, brillo);
- contadores, mapas y globos;
- el fotograma de prueba;
- el render y la cámara lenta.

No tienes que instalar nada: al abrir Claude Code en la carpeta, escribe `/` y comprueba que aparece **`/blender-en-casa`**.

> **Para ser exactos:** los cuatro planos de este repositorio los hice con el kit de **@finnardley** (en inglés, gratis y con muchos más estilos: Ricks Clips, Roblox, Minecraft, infografías…). `/blender-en-casa` resume, con mis palabras, lo que aprendí haciéndolos. Para planos como estos te sirve; si quieres más estilos, su kit se consigue en **https://finnardley.com**: allí pegas el enlace de su post (**https://x.com/finnardley/status/2129838905730228280**) y lo desbloqueas siguiéndole en X. Se guarda como `.claude/skills/finn-x-blender-mcp/SKILL.md` y se llama con `/finn-x-blender-mcp`, de la misma forma que el paso 5.

## Paso 5. Describe el plano y aprueba un fotograma
Así es como lo uso yo, y como lo indica el `CLAUDE.md` de este repositorio.

**1. Llama a la skill y describe el plano.** Empieza el mensaje con `/blender-en-casa` y describe el plano en español, sin prisa. Cuanto más concreto, mejor: formato, duración, qué se ve, qué se mueve y cuándo, colores y textos exactos. Por ejemplo:

```
/blender-en-casa Plano vertical 1080x1920 de 3 segundos. Una tarjeta de cristal oscuro
con borde azul brillante y el título "Coste en IA de vídeo". Los números caen rodando
desde 999 € y se paran en "0 €", que se pone verde. Debajo, "Renderizado en tu propio PC".
Guárdalo en planos/contador/.
```

En `ejemplos/descripciones-de-planos.md` tienes las descripciones de los cuatro planos de este repositorio.

**2. Lee el plan que te propone.** Claude te escribe qué se ve, qué se mueve y en qué fotograma, y dónde lo guardará. Apruébalo o cámbialo antes de que empiece a construir.

**3. Todo sale de Blender.** Ni la skill ni el `CLAUDE.md` usan generadores de vídeo, imagen o voz de pago. Si usas el kit de Finn, que también ofrece esas rutas, pide siempre «ruta solo Blender, sin generadores de pago».

**4. Aprueba un fotograma de prueba.** Claude construye la escena y renderiza **un solo fotograma** en vertical con EEVEE, el motor rápido. Corrige sobre él («el texto más arriba», «el borde menos brillante», «la Tierra más inclinada») hasta que te guste. Así no tiras renders enteros.

**5. Renderiza el plano.** Con el fotograma aprobado, pide el render completo. Tiempos reales en una RTX 5070:
- Un plano de 3 s (90 fotogramas): 1-2 minutos.
- El globo de 8 s (240 fotogramas): unos 3 minutos y medio.

Los renders largos van mejor desde la terminal, sin pasar por el conector:
```powershell
& "C:\Program Files\Blender Foundation\Blender 5.0\blender.exe" -b planos\contador\contador.blend -o //frames/frame_#### -F PNG -a
ffmpeg -framerate 30 -i planos\contador\frames\frame_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 14 contador.mp4
```

**6. Si un plano se queda corto para tu frase, ralentízalo de verdad** (sin repetir fotogramas). Por ejemplo, para pasar 90 fotogramas a 135:
```powershell
& "C:\Program Files\Blender Foundation\Blender 5.0\blender.exe" -b planos\huella\huella.blend --python-expr "import bpy;s=bpy.context.scene;s.render.frame_map_old=90;s.render.frame_map_new=135;s.frame_end=135" -o //frames_lento/frame_#### -F PNG -a
```

## Paso 6. Monta el Short con tu voz
Los planos salen sin sonido. Graba la voz con el móvil, **de un tirón y dejando pausas entre frases**, y guárdala como `short/voz.m4a`.

1. Transcríbela (en local, gratis):
   ```powershell
   pip install faster-whisper numpy
   ffmpeg -i short\voz.m4a -ac 1 -ar 16000 short\voz16k.wav
   python scripts\transcribir.py short\voz16k.wav short\transcripcion.json
   ```
2. Abre `short/montar.py` y ajusta lo de arriba:
   - **`FRASES`**: dónde empieza y acaba cada frase en tu grabación (lo ves en la transcripción).
   - **`CORREGIR`**: palabras que Whisper entiende mal (a mí «Claude» me lo escribía «cloud»).
   - **`CLIPS`**: qué plano va con cada frase.
   - El texto del gancho y la llamada final.
   - **`GAP`**, **`TAM`** y **`PALABRAS_POR_TROZO`**: ritmo, tamaño de letra y palabras por subtítulo.
3. Ejecuta `python montar.py` dentro de `short/`. Sale `short.mp4`, en 1080x1920, con la voz limpia y al volumen de redes (-14 LUFS).

> **Fuentes:** las escenas y los subtítulos usan **Segoe UI**, que viene con Windows. En Mac o Linux, Blender pone su fuente por defecto: cámbiala en cada texto, o pídele a Claude que lo haga.

---

## Lo que no te cuentan
- **No es magia.** Al principio hay que corregir: a mí me tocó arreglar la inclinación del globo, un texto que se salía del encuadre y el recorte de Europa.
- **Describir bien es la habilidad.** Cuanto más concreto seas, menos vueltas.
- **Fotograma de prueba siempre.** Es lo que más tiempo ahorra.
- **Nada de logos, marcas ni personajes de otros.** Haz cosas tuyas.

## Créditos
- Los planos de ejemplo se hicieron con el kit de animación de **@finnardley** (https://finnardley.com, post: https://x.com/finnardley/status/2129838905730228280). No está incluido; `/blender-en-casa` es una skill propia.
- Conector: [blender-mcp](https://github.com/ahujasid/blender-mcp) / `mcp-for-blender`.
- Mapa: [Natural Earth](https://www.naturalearthdata.com), dominio público.
- Transcripción: [faster-whisper](https://github.com/SYSTRAN/faster-whisper).

## Licencia
El código y las escenas de este repositorio son MIT (ver `LICENSE`). El kit de @finnardley no forma parte de este repositorio y tiene sus propias condiciones.
