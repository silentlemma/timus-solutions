# 1737. Mnemotecnia y palíndromos 3

[Timus 1737](https://acm.timus.ru/problem.aspx?space=1&num=1737) · dificultad 254 · strings

Problema original de Alexander Ipatov, del XIV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

Listar en orden alfabético todas las palabras de longitud n sobre las
letras a, b y c que no tienen ninguna subcadena palíndroma de dos o más
letras. Si ocuparían más de 100 000 letras en total, imprimir
`TOO LONG`.

## Entrada

n (1 ≤ n ≤ 20 000).

## Salida

Las palabras, una por línea, o `TOO LONG`.

## Evaluación

El manifiesto usa exact: el ejecutor compara output.rstrip()==expected.rstrip(). Ignora blancos al final de toda la salida; espacios internos, saltos, orden, palabras ausentes y mayúsculas sí importan. Los vocablos van en orden lexicográfico, uno por línea. Los saltos no cuentan en el límite de 100000 letras: n=16666 da 99996 letras y 100002 bytes con seis LF, todavía se lista; n=16667 imprime TOO LONG.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
```

Salida:

```
abcabcab
acbacbac
bacbacba
bcabcabc
cabcabca
cbacbacb
```

## Solución

Un palíndromo de dos o más letras tiene en su centro un palíndromo de
dos o tres letras, así que basta con que no haya dos letras vecinas
iguales ni dos letras iguales a una de distancia. Entonces tres letras
seguidas cualesquiera son a, b y c en algún orden, y cada letra repite
la de tres posiciones atrás: la palabra es uno de los seis órdenes de
a, b y c repetido. Así hay tres palabras para n = 1 y seis para todo n
mayor, y la respuesta es `TOO LONG` cuando 6n > 100 000, es decir, desde
n = 16 667. `O(n)`.

Las cinco bases construyen y retienen hasta seis cadenas de longitud n antes de comprobar el límite: tiempo y espacio auxiliar O(n), incluso al emitir TOO LONG. Un número constante de cadenas no significa bytes constantes. Conjuntos/mapas deduplican n=1 y ordenan; Java también acumula toda la salida en StringBuilder. Las optimizadas comprueban primero el límite. Go/Java/Rust usan bloque de 3072 bytes alineado al período y búfer de salida de 4096: estado de salida constante; Go/Rust y ambas Python optimizadas además leen los I bytes físicos completos, O(I) máximo de entrada. C++ retiene arreglo fijo de respuesta completa de 100006 bytes y entrada centinela de 257 bytes, no un pequeño bloque en flujo. Python textual conserva un vocablo de longitud n, O(n) máximo de salida; Python binario retiene seis cadenas de bytes y su bloque unido, O(tamaño de salida), a cambio de una escritura y flush/os._exit independiente. Arranque y un tick no garantizan aceleración portable. Los porcentajes siguientes son mediciones históricas; la pareja binaria 0.062 s/736 KB usa 292 KB más que la textual 0.093 s/444 KB.

Nuestro n=8 repite dos veces cada orden de tres letras y añade sus dos primeras letras. Las seis salidas son distintas, ya ordenadas y suman 48 letras.

Trampas:

- para n = 1 los seis órdenes dan solo tres palabras distintas;
- el límite es sobre la longitud total, no sobre el número de palabras.

Las listas coinciden con la comprobación una por una de todas las
palabras sobre a, b y c para n hasta 9.

## Soluciones optimizadas

`1737_strings_optimized.cpp`. Mantiene los seis vocablos de período tres en orden lexicográfico para n>=2; trata aparte tres letras con n=1 y TOO LONG si 6*n>100000. Para cada pareja distinta inicial siembra hasta tres bytes y duplica el prefijo con memcpy. Todo prefijo que vuelve a repetirse tiene longitud múltiplo de tres; la última copia corta no se repite. take<=filled garantiza regiones sin solapamiento. Acumula seis palabras y saltos en 100006 bytes fijos y escribe una vez; n=16666 usa 100002. Esta versión retiene toda la salida acotada, no un bloque en flujo. Tiempo O(tamaño de salida), búfer fijo O(100006). Lector centinela de 256 bytes sustituye entrada formateada. Enumeración independiente hasta longitud nueve y fronteras del límite comprobadas; conserva generación didáctica.

Accepted exacto G++ 13.2 x64 #11327410: 0.015 s/172 KB. La comparación guardada de 2026-11-20 daba tiempo 1/50 y memoria 2/50, una instantánea histórica. La admisión actual sigue la política común a todas las familias y solo tiempo por debajo de 1024 KB; esta fuente pasa sin estrella. No existe meta separada para C++. La pareja antigua #11308823, 0.031 s/112 KB, sigue siendo otra ejecución histórica, no la medición de esta fuente. Se conservan las bases.

- `1737_strings_optimized.cpp`: 0.015 s / 172 KB; base didáctica conservada `1737_strings.cpp`: 0.031 s / 232 KB.

Para longitud al menos dos, las primeras dos letras distintas determinan la palabra periódica válida. Enumerar los pares alfabéticamente emite directamente las seis palabras en orden lexicográfico, sin conjunto, deduplicación ni ordenación. El caso de una letra emite tres palabras aparte. Se decide si la salida es demasiado larga antes de construirla. Go, Java y Rust escriben bloques acotados; Python escribe una palabra cada vez. El C++ actual retiene la salida completa acotada como se describe arriba.

- `1737_strings_optimized.go`: 0.015 s / 964 KB; base `1737_strings.go`: 0.031 s / 1448 KB; cambio respecto a la base: tiempo -51.6%, memoria -33.4%.
- `1737_strings_optimized.java`: 0.093 s / 388 KB; base `1737_strings.java`: 0.109 s / 3016 KB; cambio respecto a la base: tiempo -14.7%, memoria -87.1%.
- `1737_strings_optimized.py`: 0.093 s / 444 KB; base `1737_strings.py`: 0.109 s / 980 KB; cambio respecto a la base: tiempo -14.7%, memoria -54.7%.
- `1737_strings_optimized.rs`: 0.015 s / 196 KB; base `1737_strings.rs`: 0.015 s / 328 KB; cambio respecto a la base: tiempo -0.0%, memoria -40.2%.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1737_strings_implementation_optimized.py`. Las permutaciones de bytes se generan por sus índices al ejecutar y se escriben en un bloque binario. No se almacena una tabla de respuestas precalculadas. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11329036 (Python 3.12 x64): **0.062 s / 736 KB**. Comparación archivada: `1737_strings_optimized.py` (Python 3.12 x64) — 0.093 s / 444 KB (#11308821).

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% en métricas aplicables; memoria propia menor de 1024 KB significa solo tiempo. Con 1–10 rivales exactos se usa la referencia escasa en lugar del puesto. Se excluyen tiempos ajenos menores de 0.015 s; una muestra vacía no acredita cobertura formal. Una base apta cubre sin copiarla. Se conservan fuentes didácticas y distintas.

En caché C++ tiene 48 rivales actuales: base tiempo 42/49 falla, compacto 1/49 pasa, ambos menores de 1024 KB. Java tiene 17: base pasa tiempo 5/18 pero falla memoria 15/18; compacto de 388 KB pasa solo tiempo 1/18. CPython tiene nueve rivales exactos, no las 19 entradas actuales Python/PyPy. Tercero #11195186 (0.078 s/732 KB) da límite temporal 0.093 s. Todas nuestras Python están bajo 1024 KB: base 0.109 s falla pese al puesto ordinario 7/20; compacta textual 0.093 s y binaria 0.062 s pasan.

Go no tiene rivales actuales, pero al ampliar a la misma familia hay dos Go 1.3: base pasa tiempo 1/3 y memoria 2/3; compacto de 964 KB pasa solo tiempo 1/3. Rust recurre a un Rust 1.45; ambas fuentes menores de 1024 KB pasan tiempo 1/2. Ninguno carece totalmente de rivales ni necesita excepción cualitativa individual. Se conservan IDs Accepted, parejas tiempo/memoria, bytes fuente y marcas de las tablas.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1737_strings.cpp](1737_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.031 s | 232 KB | 11308913 |
| [1737_strings.go](1737_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1448 KB | 11289457 |
| [1737_strings.java](1737_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 3016 KB | 11308916 |
| [1737_strings.py](1737_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.109 s | 980 KB | 11308917 |
| [1737_strings.rs](1737_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 328 KB | 11289460 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1737_strings_optimized.cpp](1737_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(output size) time; fixed 100006-byte output buffer | AC | 0.015 s | 172 KB | 11327410 |
| [1737_strings_optimized.go](1737_strings_optimized.go) | Go 1.14 x64 | strings | O(output size) | AC | 0.015 s | 964 KB | 11308824 |
| [1737_strings_optimized.java](1737_strings_optimized.java) | Java 1.8 | strings | O(output size) | AC | 0.093 s | 388 KB | 11308825 |
| [1737_strings_optimized.py](1737_strings_optimized.py) | Python 3.12 x64 | strings | O(output size) | AC | 0.093 s | 444 KB | 11308821 |
| [1737_strings_optimized.rs](1737_strings_optimized.rs) | Rust 1.75 x64 | strings | O(output size) | AC | 0.015 s | 196 KB | 11308826 |
| [1737_strings_implementation_optimized.py](1737_strings_implementation_optimized.py) | Python 3.12 x64 | strings, implementation | O(output size) | AC | 0.062 s | 736 KB | 11329036 |
