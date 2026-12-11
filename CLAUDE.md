# Animaciones 3D con Claude + Blender

Proyecto para crear planos y Shorts animados en 3D con Blender, controlado por Claude a través del conector Blender MCP. Todo en local y sin servicios de pago por vídeo. Responde en español.

## Qué hay aquí
- `.claude/skills/blender-en-casa/SKILL.md`: el método para construir los planos. Se invoca con `/blender-en-casa`.
- (Opcional) `.claude/skills/finn-x-blender-mcp/SKILL.md`: el kit de @finnardley, si el usuario lo ha descargado de su web (ver README). Se invoca con `/finn-x-blender-mcp`.
- `planos/<nombre>/`: una carpeta por plano, con el `.blend`, los fotogramas y el MP4.
- `scripts/` y `short/`: transcripción de la voz y montaje del Short con ffmpeg.

## Reglas
- **Ruta solo Blender.** No usar generadores de vídeo, imagen, 3D o voz de pago, aunque el kit los ofrezca. Tampoco los servicios externos del conector (Poly Haven, Sketchfab, generadores).
- **Primero el plan, luego la escena.** Describir el plano en texto y esperar a que el usuario lo apruebe antes de construirlo.
- **Un fotograma de prueba antes del vídeo**, en vertical 1080x1920 con EEVEE. Renderizar el plano completo solo cuando el fotograma esté aprobado. El 4K se deja para planos ya aprobados.
- **Renderizar con la GPU dedicada** (OptiX o CUDA en NVIDIA, HIP en AMD), nunca con la gráfica integrada.
- **Guardar siempre en `planos/<nombre>/`**, nunca en Descargas.
- **Renders largos desde la terminal** (`blender -b archivo.blend -o //frames/frame_#### -F PNG -a`), no a través del conector.
- **Los planos salen sin sonido.** El montaje (planos, voz, subtítulos y música) se hace con ffmpeg, en un script (`short/montar.py`).
- **Originalidad:** nada de logos, marcas, skins ni personajes de otros.
- **Modo seguro:** el conector corre con `BLENDER_MCP_SAFE_MODE=1`. Si algo no se puede hacer dentro de Blender por esa razón (leer archivos, descargar datos), hacerlo desde la terminal y explicarlo, sin desactivar el modo seguro.
