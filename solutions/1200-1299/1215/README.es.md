# 1215. El proyectil más pequeño que aún da en el blanco

[Timus 1215](https://acm.timus.ru/problem.aspx?space=1&num=1215) · dificultad 302 · geometry

Problema original de Anton Botov y Anatoly Uglov, del USU Open Collegiate Programming Contest, octubre de 2002, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados un punto y un polígono convexo, hallar el menor diámetro de un disco cerrado con centro en ese punto que interseque el polígono, incluida su frontera. Los 3 a 100 vértices se dan en sentido antihorario. Todas las coordenadas son enteras en [−2000, 2000]. Redondear el diámetro a tres decimales.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea da las dos coordenadas del impacto y N. Las N líneas siguientes dan las dos coordenadas de cada vértice, uno por línea en sentido antihorario.

## Salida

El menor diámetro con tres decimales.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 7 4
0 0
4 0
4 3
0 3
```

Salida:

```
10.000
```

## Solución

El disco toca el blanco exactamente cuando su radio es al menos la
distancia del impacto al polígono, así que la respuesta es el doble de
esa distancia. Si el punto está dentro o en el borde, la distancia es 0;
como los vértices van en sentido antihorario, eso ocurre cuando el punto
está a la izquierda de cada arista o sobre ella, lo que deciden con
exactitud productos vectoriales enteros. Si no, el punto más cercano del
polígono está en su borde, así que la distancia es la menor distancia a
una arista como segmento: al pie de la perpendicular si cae dentro del
segmento y, si no, al extremo más cercano. `O(N)`.

Para el redondeo exacto en las versiones básicas y Java optimizado, sea d la distancia al segmento. Minimizamos ⌊4000² d²⌋ sobre todos los segmentos. La raíz cuadrada entera del resultado da ⌊4000 d_min⌋, pues tomar la parte entera conmuta con el mínimo y no altera la parte entera de la raíz. Así contamos medias milésimas del diámetro. Sumamos uno y dividimos entre dos con división entera para redondear a milésimas. En la prueba 10 el diámetro es 6400.002499999999999237… y se debe imprimir 6400.002.

Para una proyección interior d² = P/Q, con P igual al cuadrado del producto cruzado y Q al cuadrado de la longitud del lado. Con enteros de ancho fijo escalamos el cociente y el resto por separado para evitar formar 4000² P. Q, d² y el valor absoluto del producto cruzado no superan 32 000 000. El cuadrado del producto y ambos términos escalados caben en 64 bits con signo. Python usa isqrt. En las otras versiones básicas y Java optimizado basta una búsqueda binaria por debajo de 2²⁵, pues incluso la diagonal del dominio multiplicada por 4000 es menor.

Todas las versiones hacen `O(N)` trabajo geométrico y `O(I)` procesamiento de bytes para entrada de longitud I. C++/Go/Java sencillos retienen dos arrays de coordenadas: espacio auxiliar `O(N)` más búferes. Python sencillo guarda toda la entrada separada, vértices y lista explícita de aristas; Rust sencillo, String de entrada, vector de enteros y vértices: ambos `O(I + N)` espacio. Java optimizado cambia el lector pero mantiene arrays, `O(N + B)` con búfer acotado B. Go/Rust optimizados solo retienen vértices primero/anterior, mejor fracción de distancia cuadrada y búferes fijos: `O(1)` espacio bajo los límites. La raíz corregida y redondeo finales usan enteros acotados, no precisión arbitraria.

Detalles a tener en cuenta:

- un punto en el borde cuenta como impacto con diámetro `0.000`;
- las distancias a las rectas completas de las aristas son demasiado
  pequeñas cuando el punto más cercano es un vértice;
- la respuesta es un diámetro, el doble de la distancia.

Las respuestas se compararon con una solución escrita aparte en 300
blancos aleatorios con disparos fuera, dentro y en los vértices.

## Soluciones optimizadas

Go y Rust procesan las aristas al leer los vértices y conservan solo el primero y el anterior. Los productos cruzados enteros determinan el lado de cada arista y los escalares eligen el extremo más cercano o la proyección interior. Conservan las distancias al cuadrado como fracciones y las comparan por multiplicación cruzada con valores intermedios de 128 bits. Tras hallar el mínimo, corrigen la raíz con comprobaciones enteras y comparan exactamente con el umbral de media unidad para redondear el diámetro a tres decimales. Ambas versiones usan búferes fijos de bytes y espacio auxiliar constante. Go transfiere sus búferes directamente mediante los descriptores estándar.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes comprueban si el punto está dentro con productos
  vectoriales enteros exactos e imprimen tres decimales; Java formatea
  con `Locale.US`.

La versión rápida de Java sustituye Scanner por un búfer fijo de bytes y evita el procesamiento de expresiones regulares y configuración regional al leer. Conserva las coordenadas en arreglos. Java optimizado imprime ambas partes directamente y usa un dígito inicial temporal para conservar los ceros de la fracción sin un formateador regional.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1215_geometry.cpp](1215_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 184 KB | 11344023 |
| [1215_geometry.go](1215_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1068 KB | 11344024 |
| [1215_geometry.java](1215_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.125 s | 1840 KB | 11344027 |
| [1215_geometry.py](1215_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.078 s | 656 KB | 11344025 |
| [1215_geometry.rs](1215_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.062 s | 224 KB | 11344026 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1215_geometry_optimized.go](1215_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 284 KB | 11311224 |
| [1215_geometry_optimized.rs](1215_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.015 s | 172 KB | 11311176 |
| [1215_geometry_optimized.java](1215_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.093 s | 448 KB | 11344028 |
