# Descripciones de los cuatro planos

Así describí cada plano antes de que Claude lo construyera. Úsalas como plantilla: empieza con `/finn-x-blender-mcp`, pide la ruta solo Blender y di dónde guardarlo.

Las escenas terminadas están en `planos/`. Ábrelas en Blender para ver cómo están hechas.

---

## Globo con Europa (8 s) · `planos/globo/`
```
/finn-x-blender-mcp Ruta solo Blender, sin generadores de pago.
Plano vertical 1080x1920 de 8 segundos. Fondo verde azulado oscuro. Una Tierra estilizada:
océano oscuro, continentes gris claro con fronteras finas y un halo de atmósfera suave en
el borde iluminado. La Tierra gira despacio hasta dejar Europa de frente, inclinada como en
un globo de mesa. Europa (sin Rusia) se rellena de dorado. De su centro sale
una línea fina hacia arriba que termina en un punto y la etiqueta "EUROPA", con
"50° N · 14° E" debajo, en letra pequeña.
Usa el mapa de datos/ne_110m_admin_0_countries.geojson. Guárdalo en planos/globo/.
```
Notas: las texturas del mapa se crean con `scripts/rasterizar.py`. Las primeras versiones tenían la Tierra inclinada al revés y la etiqueta fuera del encuadre. Se corrigió sobre el fotograma de prueba.

## Contador a 0 € (3 s) · `planos/contador/`
```
/finn-x-blender-mcp Ruta solo Blender, sin generadores de pago.
Plano vertical 1080x1920 de 3 segundos. Fondo azul oscuro con haces de luz suaves. Una
tarjeta de cristal oscuro con borde azul brillante. Arriba, el título "Coste en IA de
vídeo". En el centro, números grandes que caen rodando desde 999 € y se paran en "0 €"
hacia la mitad del plano; el 0 € se pone verde y brilla un poco. Debajo, una línea fina y
el texto "Renderizado en tu propio PC".
Guárdalo en planos/contador/.
```

## Huella (3 s) · `planos/huella/`
```
/finn-x-blender-mcp Ruta solo Blender, sin generadores de pago.
Plano vertical 1080x1920 de 3 segundos. Un panel tipo móvil, oscuro, con una pantalla azul.
Una huella dactilar de líneas blancas se dibuja y una barra de luz cian la recorre de arriba
abajo. Debajo, "Escaneando..." y "Verificando tu identidad". Aparecen tres etiquetas
pequeñas unidas por líneas: "Identidad · Coincidencia 99,8 %", "Sesión cifrada · AES-256
activo" y "Acceso concedido · Nivel 4 de acceso". De fondo, puntos desenfocados y algunos
símbolos de código.
Guárdalo en planos/huella/.
```

## Código de 6 cifras (3 s) · `planos/codigo-6-cifras/`
```
/finn-x-blender-mcp Ruta solo Blender, sin generadores de pago.
Plano vertical 1080x1920 de 3 segundos. Una tarjeta de cristal oscuro con un candado 3D
arriba. Título "Código de 6 cifras" y debajo "Introduce el código de verificación que te
hemos enviado por SMS". Seis casillas que se rellenan una a una con 6 3 1 4 8 2, con un
cursor que avanza. De fondo, columnas de ceros y unos y
símbolos de código flotando.
Guárdalo en planos/codigo-6-cifras/.
```
