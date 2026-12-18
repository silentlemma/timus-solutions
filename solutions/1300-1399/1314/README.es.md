# 1314. Persecución en el metro

[Timus 1314](https://acm.timus.ru/problem.aspx?space=1&num=1314) · dificultad 561 · bfs

Problema original con idea de Leonid Volkov, preparado por Alexander Somov, Leonid Volkov e Igor Goldberg, del Octavo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 11–16 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un metro tiene entre 1 y 50 líneas de 2 a 50 estaciones cada una; una
estación es un número entre 1 y 32 767, y una estación que aparece en
varias líneas (o varias veces en una) es un único lugar donde se
cruzan. Un fugitivo entra por la primera de M ≥ 1 estaciones registradas
por una baliza y viaja hasta un destino elegido por una ruta más corta,
contando solo los tramos recorridos. La baliza registra en orden todas
las estaciones del camino. Hay que imprimir, en orden creciente, todas
las estaciones que pueden ser el destino.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Un entero N, 1 ≤ N ≤ 50; N líneas con K, 2 ≤ K ≤ 50, y K enteros
entre 1 y 32767 como IDs. Al final M ≥ 1 y los M IDs enteros registrados
en orden.

## Salida

Los destinos posibles, uno por línea.

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`): todos
los IDs posibles en orden creciente; los espacios no influyen. Se pide
una estación por línea. Los tests defensivos aceptan salida vacía si
un registro incoherente no admite destino.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
4 4 9 15 22
3 9 30 40
2 4 9
```

Salida:

```
9
15
22
30
40
```

## Solución

Se une con una arista cada par de estaciones vecinas de una línea. Sea
s la primera estación registrada y e la última, y d la distancia en
tramos. El fugitivo sigue una ruta más corta de s al destino t, y el
registro es su principio, así que:

- el registro debe ser un camino por aristas y él mismo una ruta más
  corta, d(s, e) = M − 1;
- t puede ser el destino exactamente cuando una ruta más corta de s a t
  pasa por e, es decir, d(s, t) = d(s, e) + d(e, t).

Sean S=32768 el dominio de IDs, V las estaciones distintas, E las
apariciones de aristas (se conservan paralelas), M la longitud del
registro y C las entradas de adyacencia inspeccionadas al validarlo.
V ≤ 2500, E ≤ 2450. Cada BFS y propagación cuestan `O(V+E)`, pero las
versiones con índices directos inicializan/recorren S posiciones y leen
el registro. C++, Go, Java, Rust sencillos y Rust con entrada C tardan
`O(S+V+E+M+C)`; Python usa conjuntos hash y ordenación: tiempo esperado
`O(V log V+E+M)`. Con grado máximo Δ, C=`O(M*Δ)`. En un prefijo mínimo
real no se repiten estaciones y la suma de grados inspeccionados no
supera 2E; los casos defensivos incoherentes necesitan el término C.

C++ comprimido tarda `O((V+E+M) log(V+E)+C)` con ordenación y búsquedas
binarias; Java/Rust compactos y Go con bitset tienen la cota conservadora
`O(S+V+E+M+C)`. I bytes de entrada y Z de salida añaden `O(I+Z)` tiempo.

Sean B los búferes acotados. C++/Go sencillos usan `O(S+V+E+M+B)`;
Java añade el StringBuilder de salida Z y Rust sencillo la entrada I.
Python guarda read/split, diccionario de conjuntos, registro y salida:
`O(I+V+E+M+Z+B)`. C++ comprimido lee el registro en flujo y usa
`O(V+E+B)`; Rust compacto usa `O(I+S+V+E+B)`. Java reserva hasta 50N
vértices y 98N aristas dirigidas: `O(S+50N+Z+B)`. Los arrays fijos de
Go reservan 2500 estaciones, 2450 aristas y bitset/prefijos de S/64
palabras: `O(S/64+2500+2450+B)`, sin reducirse para V pequeño. Rust
con entrada C guarda head/distancias directos, arrays enlazados,
registro y búfer de 4096 bytes: `O(S+E+M+B)` con tokens habituales;
los tokens largos añaden su longitud de spill.

El enunciado promete un registro coherente. Si no lo es (una estación
desconocida, dos estaciones que no son vecinas o un rodeo), no sirve
ningún destino y no se imprime nada.

Detalles a tener en cuenta:

- la propia e es un destino, ya que el viaje puede terminar justo ahí
  (prueba 01);
- con una sola estación registrada sirve cualquier estación alcanzable
  desde ella (pruebas 02 y 07);
- un registro de dos estaciones que no son vecinas no sirve para nada
  (prueba 04);
- una estación más adelante en la línea no sirve si un atajo llega
  antes (prueba 05).

Un oráculo independiente incluye el registro exacto como restricción
de prefijo en su grafo de estados y comprueba qué rutas restringidas
son globalmente mínimas. Enumerar todos los caminos simples en 400
redes pequeñas con semilla fija lo contrasta; se ejecuta el main real
de Python sobre ellas. Se verifican todos los casos guardados/generados,
incluidas redes máximas y el registro de 2451 estaciones. Los registros
incoherentes son extensiones defensivas.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1314_bfs_optimized.go` se ha revalidado individualmente frente a `1314_bfs_optimized.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Se comprimen los números de estación en orden y se guardan las listas de vecinos en un
arreglo plano. Un BFS desde la primera estación registrada obtiene las capas de distancia.
Tras validar el prefijo, se marca la última estación registrada y se propagan las marcas por
aristas hacia la siguiente capa en orden BFS. Exactamente las estaciones marcadas admiten
una continuación mínima. La compresión cuesta O((V + E) log(V + E)) en tiempo y los arreglos
usan O(V + E) en espacio. El envío 11316949 tardó 0,015 s y usó 224 KB. La versión sencilla tardó 0,015 s y usó 1256 KB.

Go comprime los números de estación con un conjunto de bits y guarda la adyacencia y la cola de BFS en arreglos fijos. El bit alto de cada distancia marca qué estaciones pueden continuar el camino mínimo registrado. Go 1.14 x64, envío 11322926. Tiempo 0,015 → 0,015 s, memoria 1844 → 376 KB.

Rust asigna índices compactos a las estaciones y guarda sus vecinos en un único arreglo contiguo. El envío 11317248 tardó 0,062 s y usó 320 KB frente a 0,046 s y 1532 KB en la base.

Java guarda los índices compactos de las estaciones y los enlaces de adyacencia en arreglos de enteros cortos. El envío 11317252 tardó 0,109 s y usó 636 KB frente a 0,093 s y 2864 KB en la base.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1314_bfs_implementation_optimized.rs`. La adyacencia usa arreglos enlazados, identificadores de vértice de 16 bits e índices next/head con signo, en vez de miles de vectores. Se mantienen las distancias de BFS. Se leen tokens con un búfer nativo acotado; los cortos se guardan dentro del objeto y solo los largos reservan espacio extra. La conversión decimal conserva las cotas con signo sin guardar toda la entrada de comandos. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

Accepted #11328977 (Rust 1.75 x64): **0.015 s / 556 KB**. Comparación archivada: `1314_bfs.rs` (Rust 1.75 x64) — 0.046 s / 1532 KB (#11322322).

## Notas por lenguaje

- C++/Go/Java/Rust sencillos y Rust con entrada C indexan por IDs
  originales; Python usa diccionario. C++ comprimido usa búsqueda
  binaria; Java/Rust compactos un mapa de S entradas y Go rápido
  índices rank/popcount del bitset.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322317 · Go 1.14 x64 №11322318 · Python 3.12 x64 №11321737 · Java 1.8 №11322321 · Rust 1.75 x64 №11322322.

Solo Rust con entrada C extrae el tamaño del token corto a
`INLINE_TOKEN_BYTES`; no cambian valor ni algoritmo. Accepted #11328977
describe los bytes exactos anteriores. La revisión con la constante
nombrada espera su propio Accepted en el próximo lote grande.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1314_bfs.cpp](1314_bfs.cpp) | G++ 13.2 x64 | bfs | O(S + V + E + M + C) | AC | 0.015 s | 1256 KB | 11322317 |
| [1314_bfs.go](1314_bfs.go) | Go 1.14 x64 | bfs | O(S + V + E + M + C) | AC | 0.015 s | 1844 KB | 11322318 |
| [1314_bfs.java](1314_bfs.java) | Java 1.8 | bfs | O(S + V + E + M + C) | AC | 0.093 s | 2864 KB | 11322321 |
| [1314_bfs.py](1314_bfs.py) | Python 3.12 x64 | bfs | O(V log V + E + M) | AC | 0.078 s | 1884 KB | 11321737 |
| [1314_bfs.rs](1314_bfs.rs) | Rust 1.75 x64 | bfs | O(S + V + E + M + C) | AC | 0.046 s | 1532 KB | 11322322 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1314_bfs_optimized.cpp](1314_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O((V + E + M) log(V + E) + C) | AC | 0.015 s | 224 KB | 11316949 |
| [1314_bfs_optimized.go](1314_bfs_optimized.go) \* | Go 1.14 x64 | bfs | O(S + V + E + M + C) | AC | 0.015 s | 376 KB | 11322926 |
| [1314_bfs_optimized.rs](1314_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(S + V + E + M + C) | AC | 0.062 s | 320 KB | 11317248 |
| [1314_bfs_optimized.java](1314_bfs_optimized.java) | Java 1.8 | bfs | O(S + V + E + M + C) | AC | 0.109 s | 636 KB | 11317252 |
| [1314_bfs_implementation_optimized.rs](1314_bfs_implementation_optimized.rs) | Rust 1.75 x64 | bfs, implementation | O(S + V + E + M + C) | AC | 0.015 s | 568 KB | 11331133 |

\* La tabla completa guardada de Go no tiene rivales elegibles: su clasificación numérica es desconocida, no un fallo medido. La revisión previa asistida por modelo se vincula al enunciado anterior y requiere renovarse tras aclarar restricciones y comprobación; no se reutiliza automáticamente.
