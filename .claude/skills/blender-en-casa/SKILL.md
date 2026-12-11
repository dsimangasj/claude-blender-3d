---
name: blender-en-casa
description: Crea planos 3D cortos para Shorts y Reels (tarjetas tipo interfaz, contadores, mapas y globos, iconos animados) en Blender a través del conector Blender MCP, solo con Blender y en el PC del usuario. Úsala cuando el usuario escriba /blender-en-casa o pida construir, probar o renderizar un plano 3D en Blender. No la uses para editar vídeo grabado ni para generar imágenes o vídeo con servicios de pago.
---

# Blender en casa: planos 3D para Shorts con Claude + Blender

Método de IA en casa (@iaencasa1007). Todo sale de Blender, en el PC del usuario, sin generadores de pago. Responde en español y explica cada paso sin dar nada por sabido.

## 1. Antes de tocar Blender: el plan
1. Lee la descripción del usuario y completa lo que falte con preguntas cortas, solo si cambian el resultado: formato (por defecto, vertical 1080x1920), duración (por defecto, 3 s a 30 fps), textos exactos, colores.
2. Escribe el plan en una lista breve:
   - **Qué se ve:** objetos, fondo y textos exactos.
   - **Qué se mueve y cuándo**, en fotogramas (p. ej., «del 1 al 20 entra la tarjeta; en el 56 el número se para en 0 €»).
   - **Cámara**, luces y estilo.
   - **Carpeta:** `planos/<nombre>/`.
3. **Espera a que el usuario apruebe el plan** antes de construir.

## 2. Comprobar la conexión
- Llama a `get_addon_status` y `get_scene_info`. Si no responde, pide al usuario que abra Blender y pulse conectar en la pestaña BlenderMCP (tecla N).
- Empieza con una escena vacía: borra el cubo, la luz y la cámara de inicio solo si es un archivo nuevo. Nunca borres el trabajo de otro archivo sin preguntar.
- Guarda pronto con `bpy.ops.wm.save_as_mainfile(filepath=...)` dentro de `planos/<nombre>/`. Si la carpeta no existe, créala antes desde la terminal.

## 3. Modo seguro: qué no funciona dentro de Blender
El conector corre con `BLENDER_MCP_SAFE_MODE=1`. Dentro del código que mandas a Blender **no** uses:
- `open`, `os`, `subprocess`, el módulo `time`, `bpy_extras`, `__import__`, `dir()` ni atributos con doble guion bajo;
- `setattr` con nombres calculados;
- `bpy.context.preferences` (la gráfica se elige a mano en Preferencias);
- lambdas o funciones guardadas en variables y llamadas después: define funciones con `def`.

Sí funcionan: `bpy.data.fonts.load`, `bpy.data.images.load`, `save_mainfile`, `save_as_mainfile` y `bpy.ops.render.render(write_still=True)`.

Si necesitas datos de fuera (un mapa, una imagen), **descárgalos o créalos desde la terminal** (con permiso del usuario si hay que descargar) y cárgalos en Blender como imagen. Nunca desactives el modo seguro para ir más rápido.

## 4. Construir la escena
**Escena y render de prueba**
- Motor: EEVEE (`scene.render.engine = 'BLENDER_EEVEE'`; si falla, lee el mensaje de error, que lista los nombres válidos).
- 1080x1920, 30 fps y 90 fotogramas para 3 s.
- Gestión de color «AgX» o «Filmic», con exposición neutra.

**Estilo que funciona en pantalla de móvil**
- **Fondo:** oscuro con un degradado suave o haces de luz. Nunca negro puro: aplana todo.
- **Un solo objeto protagonista**, grande y centrado. Lo pequeño no se lee en un móvil.
- **Tarjetas tipo interfaz:**
  - un bloque con esquinas redondeadas (modificador Bevel) y material oscuro, poco rugoso y algo metálico;
  - el borde, una copia un poco mayor detrás con material de emisión (azul o cian, intensidad 2-5) para el brillo.
- **Textos:** objetos de texto con una fuente cargada con `bpy.data.fonts.load`, extrusión mínima y material de emisión blanco suave. Los grandes, en negrita; los secundarios, a un tercio de tamaño y más apagados.
- **Iluminación:** una luz de área grande y suave desde arriba en diagonal y una de contorno detrás, de color frío. Pocas luces y bien puestas.
- **Acabado** (compositor de Blender 5):
  - el árbol está en `scene.compositing_node_group`, con salida `NodeGroupOutput`;
  - nodo Glare con `inputs["Type"].default_value = "Bloom"`, suave;
  - viñeta: EllipseMask → Blur → Mix en modo MULTIPLY, factor ~0,35.
- **Profundidad:** puntos desenfocados de fondo (pequeñas esferas de emisión lejos de la cámara, con desenfoque de cámara). Si salen como discos duros, baja su brillo o súbelo al desenfoque.

**Animación**
- Fotogramas clave con curvas suaves (Bezier) y entradas con un pequeño rebote (escala 0 → 1,05 → 1).
- **Contadores:** un texto por cifra y que caigan como un rodillo, o cambia el texto en fotogramas clave con un manejador por fotograma solo si no hay otra forma. El número final se queda quieto al menos 1 s.
- **Mapas y globos:**
  - crea las texturas (tierra, fronteras, zona resaltada) en la terminal a partir de un GeoJSON de dominio público;
  - envuélvelas en una esfera con coordenadas UV de esfera;
  - para inclinar la Tierra y que la zona quede de frente, comprueba el signo del giro en el fotograma de prueba;
  - si una etiqueta usa ganchos (hooks), vincúlalos en un fotograma donde el objeto tenga escala normal, no a escala 0.
- **Ritmo de Short:** algo debe moverse en los primeros 0,5 s, y el momento clave del plano debe caer antes de la mitad.

## 5. El fotograma de prueba (obligatorio)
1. Elige el fotograma más representativo (el momento clave).
2. Renderízalo con `bpy.ops.render.render(write_still=True)` en `planos/<nombre>/stills/prueba_f<NNN>_v<N>.png`.
3. Míralo con `look` o abre la imagen. Comprueba:
   - que nada importante se sale del encuadre;
   - que los textos se leen a tamaño de móvil;
   - que no hay superficies rosas (texturas perdidas);
   - el contraste.
4. Enséñaselo al usuario y **espera su aprobación**. Corrige sobre ese fotograma hasta que la dé.

## 6. Render del plano
- Guarda el archivo y renderiza **desde la terminal**, en segundo plano:
  `blender -b planos/<nombre>/<nombre>.blend -o //frames/frame_#### -F PNG -a`
- Únelo en MP4:
  `ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 14 -movflags +faststart <nombre>.mp4`
- Revisa unos cuantos fotogramas del principio, el medio y el final antes de dar el plano por bueno.
- **Cámara lenta sin repetir fotogramas** (p. ej., 90 → 135 para alargar 3 s a 4,5 s):
  `blender -b archivo.blend --python-expr "import bpy;s=bpy.context.scene;s.render.frame_map_old=90;s.render.frame_map_new=135;s.frame_end=135" -o //frames_lento/frame_#### -F PNG -a`
  Ojo: es `scene.render.frame_map_old`, no `scene.frame_map_old`.

## 7. Reglas
- Solo Blender: nada de generadores de imagen, vídeo, 3D o voz de pago, ni los servicios externos del conector.
- Prueba siempre en 1080x1920. El 4K, solo para planos aprobados.
- Renderiza con la gráfica dedicada, nunca con la integrada.
- Los planos salen sin sonido. La voz, los subtítulos y la música se montan después con ffmpeg (`short/montar.py`).
- Nada de logos, marcas, personajes ni estilos reconocibles de otros. Todo propio.
- Al terminar, di qué archivos has creado y dónde.
