# 1155. Vaciar de partículas las esquinas de un cubo por pares

[Timus 1155](https://acm.timus.ru/problem.aspx?space=1&num=1155) · dificultad 171 · constructive

Problema original del campeonato de programación por equipos de los Urales, Perm, abril de 2001, ronda en inglés.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Ocho cámaras, de `A` a `H`, están en las esquinas de un cubo (`A B C D`
alrededor de una cara, `E F G H` encima en el mismo orden), cada una con
0 a 100 partículas. Una operación crea o destruye dos partículas en dos
cámaras vecinas, una en cada una. Imprime como mucho 1000 operaciones
que vacíen todas las cámaras, o `IMPOSSIBLE`.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Una línea con ocho enteros de 0 a 100, de `A` a `H` en orden.

## Salida

Una operación por línea: las dos cámaras y `+` o `-`; o `IMPOSSIBLE`.

## Evaluación

Se acepta cualquier secuencia válida. El comprobador repite las
operaciones: cada una debe unir cámaras vecinas, ninguna cámara puede
bajar de cero, puede haber como mucho 1000, y al final todas las cámaras
deben quedar vacías. `IMPOSSIBLE` debe imprimirse justo cuando los dos
lados de abajo difieren.

## Ejemplos

### Ejemplo 1

Entrada:

```
1 0 1 0 3 1 0 0
```

Salida:

```
EF-
AE-
BA+
CB-
AE-
```

### Ejemplo 2

Entrada:

```
0 1 0 1 2 3 2 2
```

Salida:

```
IMPOSSIBLE
```

## Solución

Se colorean las esquinas como un tablero de ajedrez: `A C F H` en un lado
y `B D E G` en el otro. Cada arista une los dos lados, así que cada
operación cambia los totales de ambos lados en la misma cantidad y su
diferencia nunca cambia. Si la diferencia no es cero, la respuesta es
`IMPOSSIBLE`.

Si no, primero se recorren una vez las doce aristas y en cada una se
destruyen tantos pares como permiten sus dos extremos. Las cantidades
solo bajan, así que después cada arista tiene un extremo vacío. Una
esquina que aún tiene partículas tiene vacías sus tres vecinas, y su
esquina opuesta, la única del otro lado que no es vecina suya, guarda
todas las partículas de ese lado. Como los totales son iguales, lo que
queda son `k` partículas en cada una de dos esquinas opuestas `u` y `w`.
Están a tres aristas, `u x y w`, y el trío «crear en `x y`, destruir en
`u x`, destruir en `y w`» quita una de cada una. La primera pasada usa
como mucho 400 operaciones y el resto como mucho `3·100`, así que nunca se
llega al límite de 1000.

Sea T la cantidad inicial en ocho cámaras (0<=T<=800) y R las
operaciones emitidas. El cubo tiene tamaño fijo: O(1) palabras de
conteos/vecinos. Cada eliminación directa consume dos partículas
originales; cada triple residual consume una pareja opuesta. Por
ello R=O(T) y tiempo O(T+1), incluido vacío/imposible. C++/Java/Rust/
Python simples guardan respuesta: O(R+1) caracteres/elementos; Go
simple ya emite con writer acotado. C++/Rust optimizados transmiten
operaciones, Java sigue con StringBuilder y Python guarda bloques
byte y su unión, O(R+1) salida. Go optimizado y lectores Rust/Python
añaden I bytes de entrada retenida. Estado fijo del cubo no implica
memoria de E/S constante.

Detalles a tener en cuenta:

- un par solo se puede destruir si ambas cámaras tienen una partícula,
  así que en cada trío la creación va primero;
- si todas las cantidades son cero, no hace falta ninguna operación (prueba 03);
- las ocho cantidades deben estar en una sola línea; repartirlas entre líneas
  incumple el formato de entrada, y Python solo lee la primera línea;
- `IMPOSSIBLE` depende solo de los totales de los dos lados, no de cómo
  se reparten las partículas.

Las respuestas se comprobaron con el comprobador en las 13 pruebas fijas y
generadas. El oráculo independiente y la repetición de las operaciones
validaron 3000 entradas aleatorias pequeñas y 374 casos límite, con un
máximo de 500 operaciones.

## Soluciones optimizadas

La solución optimizada en C++ imprime las mismas operaciones, pero
guarda las cantidades y los tres vecinos de cada vértice en pequeños
arreglos fijos indexados por la letra del vértice en lugar de
`std::map`, lee con `scanf` en lugar de `iostream` e imprime cada
operación con `printf` en el acto en lugar de juntar toda la salida en
una cadena: {1155_constructive_optimized.cpp}.

La solución optimizada en Java imprime las mismas operaciones, pero
guarda las cantidades y los tres vecinos de cada vértice en arreglos
fijos indexados por la letra del vértice en lugar de mapas de caracteres
empaquetados y listas creadas con lambdas, y lee los ocho números byte a
byte en bloques de 4 KB en lugar de con `Scanner`:
{1155_constructive_optimized.java}.

La solución optimizada en Rust imprime las mismas operaciones, pero
guarda las cantidades y los tres vecinos de cada vértice en arreglos
fijos indexados por la letra del vértice en lugar de tablas hash, y
escribe cada operación directamente en un `BufWriter` en lugar de juntar
toda la salida en una cadena: {1155_constructive_optimized.rs}.

La versión optimizada de Python usa tablas fijas de aristas y de rutas entre vértices opuestos. Imprime cada bloque de operaciones como una secuencia de bytes ya preparada.

### Mejora medida

Todas las alternativas optimizadas tienen Accepted, pero mejorar
un 30% no concede admisión independiente. C++ optimizado falla tiempo
pese a menor memoria; se conserva su base apta. Las otras cuatro
optimizadas cumplen los criterios temporales actuales aplicables
bajo 1 MiB. Las ganancias pareadas siguientes siguen siendo medidas.

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md):
puestos top diez/top 15% o referencia pequeña del compilador exacto
cuando corresponde; bajo 1 MiB solo tiempo. Mejorar 30% o una meta
aparte de primer puesto no da admisión. Se conservan bases significativas
sin asteriscos de objetivos de optimización.

- `1155_constructive_optimized.cpp`: reducción de tiempo -106.67%;
  reducción de memoria +75.25%; base: `1155_constructive.cpp`.

- `1155_constructive_optimized.java`: reducción de tiempo +40.38%;
  reducción de memoria +88.26%; base: `1155_constructive.java`.

- `1155_constructive_optimized.rs`: reducción de tiempo +0.00%;
  reducción de memoria +50.46%; base: `1155_constructive.rs`.
- `1155_constructive_optimized.py` usa 580 KB y tarda 0.078 s, frente a 612 KB y 0.078 s de la versión básica. En la clasificación de los intérpretes vigentes de Python/PyPy ocupa el puesto 18 de 131 por tiempo y el 18 de 131 por memoria. La versión básica ocupa los puestos 18 y 24, respectivamente.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1155_constructive_optimized.go`. Conserva mapas, orden de aristas
y construcción. fastScan lee bytes completos y convierte tokens en
vez de fmt.Scan; fastPrint sustituye solo fmt.Println en IMPOSSIBLE.
Ambos Go emiten operaciones por el mismo bufio.Writer y cierre de
cuatro bytes. El búfer fastPrint no reemplaza ese camino; retener
I bytes intercambia memoria de entrada por menor coste del parser.

Accepted #11328508 (Go 1.14 x64): **0.015 s / 984 KB**. Comparación archivada: `1155_constructive.go` (Go 1.14 x64) — 0.031 s / 1116 KB (#11281106).

La revisión Go actual solo nombra el ancho intacto de 64 bits en
conversiones enteras/flotantes de strconv. Accepted #11328508
(0.015 s / 984 KB) y su evaluación pertenecen a bytes anteriores;
el cambio de constante espera nuevo Accepted de fuente exacto.
Emisión de operaciones, construcción, bases y comentarios permanecen.

## Notas por lenguaje

- Todos usan invariante bipartito y eliminación por aristas, pero las
  operaciones pueden diferir. Con B=H=1 y lo demás cero, Python
  simple usa H-G-F-B y optimizado H-D-C-B. Ambas rutas de tres pasos
  son válidas; el checker reproduce legalidad y conteos finales,
  sin exigir bytes idénticos.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive.cpp](1155_constructive.cpp) | G++ 13.2 x64 | constructive | O(T+1) | AC | 0.015 s | 404 KB | 11281010 |
| [1155_constructive.go](1155_constructive.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.031 s | 1116 KB | 11281106 |
| [1155_constructive.java](1155_constructive.java) | Java 1.8 | constructive | O(T+1) | AC | 0.156 s | 3884 KB | 11281181 |
| [1155_constructive.py](1155_constructive.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 612 KB | 11281128 |
| [1155_constructive.rs](1155_constructive.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 436 KB | 11281207 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive_optimized.cpp](1155_constructive_optimized.cpp) \* | G++ 13.2 x64 | constructive | O(T+1) | AC | 0.031 s | 100 KB | 11307258 |
| [1155_constructive_optimized.java](1155_constructive_optimized.java) | Java 1.8 | constructive | O(T+1) | AC | 0.093 s | 456 KB | 11307261 |
| [1155_constructive_optimized.rs](1155_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 216 KB | 11307262 |
| [1155_constructive_optimized.py](1155_constructive_optimized.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 580 KB | 11323578 |
| [1155_constructive_optimized.go](1155_constructive_optimized.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.015 s | 948 KB | 11331195 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
