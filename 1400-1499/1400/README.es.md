# 1400. Caracteres del móvil

[Timus 1400](https://acm.timus.ru/problem.aspx?space=1&num=1400) · dificultad 549 · graphs

Problema original de Vladimir Yakovlev, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

N ≤ 256 caracteres adicionales de un teléfono están en una tabla de M
columnas, llenada por filas, con la última fila quizá más corta. El
cursor se mueve a la izquierda, a la derecha, arriba y abajo; izquierda
y derecha pasan además a la fila anterior o siguiente y de un extremo de
la tabla al otro, mientras que arriba desde la primera fila o abajo
hacia una casilla inexistente lo dejan donde está. Hay que elegir la
casilla inicial con el menor número medio de pulsaciones para llegar a
un carácter, e imprimir esa media y las pulsaciones de cada carácter.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Enteros N,M con 1 ≤ N ≤ 256 y 1 ≤ M ≤ min(N,20).

## Salida

«Mean = X» con dos cifras decimales y luego los N números de
pulsaciones, M por línea. Se acepta cualquier mejor casilla inicial.

## Comprobación

El verificador semántico exige `Mean = X`, X como mínimo total de distancias dividido por N y formateado desde binary64 con dos decimales. Comprueba después N distancias enteras, M por fila salvo la última corta. Deben coincidir exactamente con un vector de caminos mínimos desde un inicio óptimo; acepta otros inicios óptimos, sin exigir el vector concreto del ejemplo.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 4
```

Salida:

```
Mean = 1.17
0 1 2 2
1 1
```

## Solución

Se numeran las casillas 0 … N − 1 por filas. Entonces izquierda y
derecha son i − 1 e i + 1 módulo N, arriba es i − M si esa casilla
existe y abajo i + M si existe; si no, el cursor se queda. Una búsqueda
en anchura desde cada casilla inicial da todas sus distancias, y gana el
inicio de menor suma. `O(N²)`.

Detalles a tener en cuenta:

- con un solo carácter la respuesta es Mean = 0.00 y un 0 (prueba 02);
- una media como 13/8 = 1,625 es un empate exacto en la segunda cifra;
  las soluciones imprimen lo mismo que printf de C, 1.62, así que Java
  redondea el valor exacto del double con BigDecimal en lugar de
  String.format (prueba 07);
- según el foro hay pruebas fuera de los límites del enunciado, como 46
  columnas, así que nada depende de esos límites (prueba 06).

Las pruebas se juzgan con un verificador que exige la menor media y unas
distancias que salgan de alguna casilla inicial con esa media.

## Soluciones optimizadas

Go reutiliza una fila de distancias de256 bytes, cola256 y tabla de vecinos256×4 bytes. Las horizontales contienen el ciclo N; distancias≤floor(N/2)≤128,255 indica no visto e índices≤255 caben en un byte. Reflejar v↦N−1−v conserva horizontales y verticales válidas, emparejando inicios con igual suma. Probar ceil(N/2) inicios, recordar el mejor y repetir BFS para su fila. La media conserva división binary64 y formato de dos decimales de la base, incluidos empates. Tiempo O(N²), espacio de trabajo O(N) acotado con N≤256, sin nuevos arreglos por inicio, fmt ni uniones de cadenas. Se conserva Go sencillo; C++/Java/Python reutilizan originales válidos; Rust usa su fuente optimizada separada.

Se reutilizan bases C++/Java/Python, no la base Rust. Rust tiene un rival exacto con límite temporal 0.046 s y memoria excluida bajo 1024 KB: rápido #11328701, 0.031 s / 264 KB, cumple; base #11286020, 0.062 s / 324 KB, incumple tiempo. Java tiene diez rivales exactos: tercera referencia da 0.12535 s / 5280.80 KB, ambas cumplidas por 0.125 s / 4384 KB. Python tiene cinco rivales CPython exactos y tercera referencia temporal 0.52095 s, cumplida por 0.125 s / 516 KB. C++ cumple tiempo 1/29. Un rival Go da 0.046 s / 6053.60 KB; base cumple ambas, rápida de 916 KB compara sólo tiempo. Los [criterios comunes](../../RATING_CRITERIA.md) excluyen memoria sólo estrictamente bajo 1024 KB; exactamente 1024 KB requiere ambas. Se excluyen rivales bajo 0.015 s y sólo nuestro tiempo usa suelo. Se conservan fuentes sencillas y medidas Accepted emparejadas.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1400_graphs_optimized.rs`. La reflexión v → n−1−v conserva las aristas horizontales cíclicas y las verticales válidas. Basta ejecutar BFS desde la mitad de las celdas. Se reutilizan distancia y cola y se suma al descubrir; el primer mínimo sigue siendo un inicio óptimo válido.

Accepted #11328701 (Rust 1.75 x64): **0.031 s / 264 KB**. Comparación archivada: `1400_graphs.rs` (Rust 1.75 x64) — 0.062 s / 324 KB (#11286020).

## Notas por lenguaje

Java lee con Scanner y redondea el valor exacto de la media binary64 mediante BigDecimal y HALF_EVEN, acorde con el resultado de dos decimales estilo printf. Rust rápido aún usa Strings de entrada/salida estándar; reutiliza distancia/cola BFS y sólo examina representantes de inicios reflejados. Go compacto guarda vértices/distancias en bytes bajo el máximo de 256 celdas.

Caso06 (N=100,M=46) es cobertura suplementaria explícita de robustez fuera del límite impreso M≤20. No cambia la promesa de entrada legal; las demás pruebas siguen los límites impresos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1400_graphs.cpp](1400_graphs.cpp) | G++ 13.2 x64 | graphs | O(N^2) | AC | 0.015 s | 216 KB | 11286012 |
| [1400_graphs.go](1400_graphs.go) | Go 1.14 x64 | graphs | O(N^2) | AC | 0.031 s | 2780 KB | 11286015 |
| [1400_graphs.java](1400_graphs.java) | Java 1.8 | graphs | O(N^2) | AC | 0.125 s | 4384 KB | 11286018 |
| [1400_graphs.py](1400_graphs.py) | Python 3.12 x64 | graphs | O(N^2) | AC | 0.125 s | 516 KB | 11286016 |
| [1400_graphs.rs](1400_graphs.rs) | Rust 1.75 x64 | graphs | O(N^2) | AC | 0.062 s | 324 KB | 11286020 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1400_graphs_optimized.go](1400_graphs_optimized.go) | Go 1.14 x64 | graphs | O(N²) | AC | 0.031 s | 916 KB | 11315773 |
| [1400_graphs_optimized.rs](1400_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(n²) time; O(n) space | AC | 0.031 s | 264 KB | 11328701 |
