# 1944. Un mapa ASCII con prioridad para los puntos

[Timus 1944](https://acm.timus.ru/problem.aspx?space=1&num=1944) · dificultad 238 · implementation

Problema de Andrey Demidov para el concurso individual abierto de programación de la Universidad Federal de los Urales de 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dibujar puntos enteros distintos en una cuadrícula cartesiana: x crece
a la derecha e y hacia arriba, una celda por coordenada. Usar * para
puntos, + para origen, - para eje x, | para eje y y . como fondo.
Un punto tapa ejes y origen; incluso pueden ocultarse todos los ejes.
Dibujar el rectángulo mínimo que contiene puntos y origen.
Límites: 1 segundo, 64 MB.

## Entrada

n con 1≤n≤250, seguido de n pares enteros distintos (x,y), −100≤x,y≤100.
No hay dos puntos coincidentes.

## Salida

Filas desde U=max(0,max y) bajando hasta D=min(0,min y), inclusive.
Columnas desde L=min(0,min x) hasta R=max(0,max x). Hay H=U−D+1 filas
de W=R−L+1 símbolos. Imprimir solo el dibujo.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

```
6
-3 2
2 2
0 1
-1 0
3 -1
-2 -1
```

```
*..|.*.
...*...
--*+---
.*.|..*
```

## Solución

Iniciar los cuatro límites en cero y ampliarlos con los puntos.
(x,y) se transforma en row=U−y, column=x−L, biyección a índices
0..H−1 y 0..W−1 con la orientación requerida.

Rellenar una matriz H×W de puntos. Poner | en columna −L de cada fila.
Rellenar fila U de -, después cambiar su columna −L por +. Finalmente
sobrescribir con * cada punto de entrada. Emitir filas en orden de índice.

El relleno representa el fondo; las dos pasadas marcan exactamente x=0
e y=0. Su intersección se sustituye por + y la última pasada da prioridad
a los puntos, que se mapean a celdas distintas. Los límites iniciados
en cero incluyen el origen aunque todos los puntos estén en un cuadrante;
ningún rectángulo menor contiene todas las coordenadas necesarias.
Así quedan probados forma, símbolos y orientación, incluso con una fila
o una columna.

Tiempo y espacio O(n+WH), incluyendo puntos y salida. W,H≤201 y la
salida máxima ocupa H(W+1)≤40602 bytes ASCII con saltos, menos de 64 KiB.
Los índices y límites caben en enteros ordinarios con signo.

Incluir cero en ambos rangos. Al crecer la fila disminuye y; no confundir
desplazamientos de fila/columna. El origen solo es + si no hay punto;
un punto sobre un eje sigue siendo *. No añadir etiquetas, espacios,
marcos o márgenes.

## Soluciones optimizadas

Rust ordena en el orden de dibujo. C++ recorre las coordenadas empaquetadas ordenadas desde el final, con y decreciente y luego x decreciente, antes de imprimir la fila de izquierda a derecha. C++ los coloca en una fila reutilizable. Rust avanza por los puntos mientras recorre las celdas y comprueba los puntos antes que el origen o los ejes. Tiempo O(n log n + WH). C++ usa O(n+W) espacio y Rust O(n) más un búfer fijo.

## Notas por lenguaje

Java usa cuatro long por fila para 201 filas (6432 bytes de máscaras) y superpone los puntos a los ejes. Guarda el dibujo completo para una escritura en O(n+WH) tiempo total. Python conserva la cuadrícula, escribe bytes y vacía el búfer antes de salir.

El análisis de la entrada de Python se mantiene. Tras vaciar ambos flujos, la versión optimizada llama a os._exit(0) para omitir la limpieza del intérprete. Tardó un intervalo menos y consumió más memoria. Una medición no demuestra una mejora reproducible.

Para una imagen de ancho W y altura H, Java recorre cuatro palabras por fila y borra un bit por cada una de las K celdas marcadas distintas (K ≤ n). Esto añade 4H + K pasos al recorrido de la cuadrícula. En estas mediciones C++ igualó el tiempo de la versión básica con menos memoria. Java y Rust redujeron tanto el tiempo como la memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1944_implementation.cpp](1944_implementation.cpp) | G++ 13.2 x64 | implementation | O(n+WH) | AC | 0.015 s | 472 KB | 11291904 |
| [1944_implementation.go](1944_implementation.go) | Go 1.14 x64 | implementation | O(n+WH) | AC | 0.031 s | 1420 KB | 11291906 |
| [1944_implementation.java](1944_implementation.java) | Java 1.8 | implementation | O(n+WH) | AC | 0.125 s | 844 KB | 11291912 |
| [1944_implementation.py](1944_implementation.py) | Python 3.12 x64 | implementation | O(n+WH) | AC | 0.093 s | 636 KB | 11291907 |
| [1944_implementation.rs](1944_implementation.rs) | Rust 1.75 x64 | implementation | O(n+WH) | AC | 0.031 s | 348 KB | 11291920 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1944_implementation_optimized.cpp](1944_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N log N+WH) | AC | 0.015 s | 124 KB | 11341972 |
| [1944_implementation_bitmask_optimized.java](1944_implementation_bitmask_optimized.java) | Java 1.8 | implementation, bitmask | O(N+WH+4H+K) time; fixed grid + O(WH) output | AC | 0.093 s | 456 KB | 11342154 |
| [1944_implementation_sorting_optimized.rs](1944_implementation_sorting_optimized.rs) | Rust 1.75 x64 | implementation, sorting | O(n log n+WH) time; O(n) space | AC | 0.015 s | 68 KB | 11325552 |
| [1944_implementation_parsing_optimized.py](1944_implementation_parsing_optimized.py) | Python 3.12 x64 | implementation, parsing | O(n+WH) | AC | 0.078 s | 904 KB | 11328765 |
