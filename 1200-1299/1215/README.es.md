# 1215. El proyectil más pequeño que aún da en el blanco

[Timus 1215](https://acm.timus.ru/problem.aspx?space=1&num=1215) · dificultad 302 · geometry

Problema original de Anton Botov y Anatoly Uglov, del USU Open Collegiate Programming Contest, octubre de 2002, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un proyectil cae en un punto dado y deja un cráter redondo tan ancho
como él. El blanco es un polígono convexo de 3 a 100 vértices en sentido
antihorario, con todas las coordenadas enteras en `[−2000, 2000]`. Hay
que hallar el menor diámetro del proyectil cuyo cráter toca el blanco,
con tres decimales.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El punto de impacto y `N`, y luego los `N` vértices.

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

El cráter toca el blanco exactamente cuando su radio es al menos la
distancia del impacto al polígono, así que la respuesta es el doble de
esa distancia. Si el punto está dentro o en el borde, la distancia es 0;
como los vértices van en sentido antihorario, eso ocurre cuando el punto
está a la izquierda de cada arista o sobre ella, lo que deciden con
exactitud productos vectoriales enteros. Si no, el punto más cercano del
polígono está en su borde, así que la distancia es la menor distancia a
una arista como segmento: al pie de la perpendicular si cae dentro del
segmento y, si no, al extremo más cercano. `O(N)`.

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

La caché de fuentes exactos aplica los [criterios compartidos](../../RATING_CRITERIA.md). Cumplen C++ sencillo, CPython sencillo y ambos Rust; Java rápido está cubierto por `1215_geometry_optimized.java`, no por su base. Ambos Java tardan 0.109 s, pero el sencillo con 2004 KB también exige memoria y falla; el optimizado con 972 KB cumple solo por tiempo. Las bases significativas quedan didácticas sin estrella; no hacen falta copias idénticas. CPython usa referencia de compilador exacto, Rust el grupo del mismo lenguaje. Bajo 1024 KB no se compara memoria.

Go no tiene rivales en ninguna versión ni puesto numérico establecido. Su fuente optimizado tiene comparación asistida por modelo guardada y ligada a enunciado/fuentes, con adjudicación manual de excepciones del lote, no prueba individual independiente. Estas notas y el ejemplo propio no cambian bytes candidato/referencia ni vínculo Task/Input/Output/Checking. La marca previa de Go optimizado se conserva neutralmente; una tabla vacía no prueba fallo numérico.

`1215_geometry_optimized.java`. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a `1215_geometry.java`: tiempo 0.109 s → 0.109 s; memoria 2004 KB → 972 KB.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes comprueban si el punto está dentro con productos
  vectoriales enteros exactos e imprimen tres decimales; Java formatea
  con `Locale.US`.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1215_geometry.cpp](1215_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 220 KB | 11283661 |
| [1215_geometry.go](1215_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1084 KB | 11283662 |
| [1215_geometry.java](1215_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 2004 KB | 11283664 |
| [1215_geometry.py](1215_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.078 s | 568 KB | 11283663 |
| [1215_geometry.rs](1215_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 268 KB | 11283665 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1215_geometry_optimized.go](1215_geometry_optimized.go) \* | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 284 KB | 11311224 |
| [1215_geometry_optimized.rs](1215_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.015 s | 172 KB | 11311176 |
| [1215_geometry_optimized.java](1215_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 972 KB | 11324786 |

\* Go optimizado conserva su marca histórica mientras el puesto numérico sea desconocido. Su revisión cualitativa ligada a enunciado/fuentes se explica arriba; faltar rivales no prueba incumplimiento.
