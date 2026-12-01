# 1162. ¿Puede una cadena de cambios de divisas con comisiones aumentar el dinero?

[Timus 1162](https://acm.timus.ru/problem.aspx?space=1&num=1162) · dificultad 185 · shortest_paths

Problema original de Nick Durov, de la subregión norte del concurso regional ACM ICPC del noreste de Europa 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Hay `N ≤ 100` divisas y `M ≤ 100` casas de cambio, cada una entre dos
divisas en ambos sentidos con su propio tipo y comisión por sentido:
cambiar `x` da `(x − comisión)·tipo`, y la cantidad nunca puede ser
negativa. Empezando con `V` unidades de la divisa `S`, decide si alguna
secuencia de cambios termina en la divisa `S` con más de `V`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primero N, M, S, V; siguen M líneas en orden
A B R_AB C_AB R_BA C_BA. A,B son monedas en 1..N; R_AB,C_AB
son tipo/comisión A→B y R_BA,C_BA los inversos. La comisión se
paga en moneda origen. Varios puntos pueden servir la misma pareja.

`1 ≤ S ≤ N ≤ 100`, `1 ≤ M ≤ 100` y `0 ≤ V ≤ 1000`.
Los tipos están en `[0.01, 100]` y las comisiones en `[0, 100]`, ambos con
un máximo de dos decimales. Los decimales de `V` no están limitados.
Para cualquier secuencia que utilice cada casa de cambio como máximo una
vez, la razón entre la cantidad final y la inicial es menor que `10000`.

## Salida

`YES` o `NO`.

## Evaluación

Tokens YES/NO exactos, ignorando espacios. Referencia:
1162_shortest_paths.cpp. Se conservan validación y Accepted
históricos; abajo se identifican revisiones pendientes.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 2 1 10.0
1 2 1.0 1.0 1.0 1.0
2 3 1.1 1.0 1.1 1.0
```

Salida:

```
NO
```

### Ejemplo 2

Entrada:

```
3 2 1 20.0
1 2 1.0 1.0 1.0 1.0
2 3 1.1 1.0 1.1 1.0
```

Salida:

```
YES
```

## Solución

Cada moneda es un vértice y cada dirección una arista. Si `x≥fee`,
el cambio da `(x−fee)·rate`. Las cinco bases usan Bellman–Ford síncrono:
tras `j` rondas, `best[c]` maximiza el capital con hasta `j` cambios; la
siguiente ronda solo lee ese vector y escribe otro. Las tasas positivas
hacen monótono todo sufijo: basta el máximo por moneda. Diferenciar un
estado inalcanzable de un cero alcanzable.

La aritmética es exacta. Sea `P=max(2, cifras fraccionarias de V)` y
`D=10^P` el denominador inicial. Tasas/comisiones son centésimas enteras
`R,C`. Omitir si el numerador `x<C·D/100`; si no, el nuevo numerador es
`(x−C·D/100)·R`, con denominador `100D`. Escalar también por 100 los
importes conservados y el capital inicial en cada ronda. No se truncan
decimales de V ni se usan flotantes o epsilon.

Responder YES al superar el capital inicial en S. Una ronda sin mejoras
es un punto fijo y prueba NO. Una mejora en la ronda N revela un ciclo
rentable: si todos los segmentos repetidos de la ruta no aumentasen su
capital de entrada, eliminarlos conservaría la viabilidad y no empeoraría
el sufijo monótono. Quedaría una ruta simple de como máximo N−1 aristas,
contradicción. El ciclo es `A·x−B`, `B≥0`; una mejora estricta con `x≥0`
implica `A>1`, y repetirlo crece sin límite. Cada punto tiene dirección
inversa de tasa positiva; con suficiente dinero se paga el regreso a S
y se supera V. Un capital inicial cero no puede crecer.

Tras N rondas hay `O(P+N)` cifras por estado. Relajaciones y copias cuestan
`O(N(N+M)(P+N))` operaciones de dígito; una cota conservadora que incluye
leer decimales es `O(P²+N(N+M)(P+N))`. Estados vivos: `O(N(P+N))` cifras,
más `O(M)` aristas de tamaño fijo. C++/Rust usan dígitos en base 100,
Go `big.Int`, Java `BigInteger`, Python enteros arbitrarios. Solo se
nombran las funciones del literal 100 y se aplica el formato; las cinco
bases tienen Accepted nuevo de su SHA exacto. Se respaldan todos los
bytes originales y se mantienen los algoritmos.

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md), sin
primer puesto por lenguaje, corte por ID, primeras 1000 filas ni
admisión separada por mejora del 30%. Se excluyen rivales bajo
0,015 s antes de seleccionar; solo nuestro tiempo tiene suelo.
Bajo 1024 KB solo tiempo, de otro modo ambas métricas; puestos
ordinarios o comparación pequeña de versión exacta. La caché de
fuentes confirma C++ optimizado, ambos Go optimizados, Java
optimizado y ambos Rust. Python queda cubierto por su base CPython
apta; PyPy optimizado falla tiempo y conserva estrella. Bases intactas.

Instantáneas filtradas históricas del 1–2 de noviembre de 2026:
Go puestos tiempo/memoria 3/5 con 5/5 registros rivales, Java
43/46 con 117/117, Python/PyPy 75/1 con 77/77. Esas muestras
no son admisión actual. La muestra Rust antigua vacía no acreditaba
puesto; la auditoría posterior tiene rivales Rust elegibles y
confirma ambos resultados temporales.

## Soluciones optimizadas

`1162_shortest_paths_optimized.java`. Conserva Bellman-Ford/Jacobi síncrono exacto en la componente no dirigida de la moneda inicial. Las aristas solo leen importes de la ronda anterior; buffers propios en base 10^9 y escalado del denominador conservan toda la precisión fraccionaria inicial. Construye los dígitos por grupos de nueve desde la derecha, con hasta dos ceros virtuales, y coloca directamente la unidad potencia de diez. Un lector de 1024 bytes interpreta tasas/comisiones acotadas en centésimas exactas; salida YES/NO directa sin inicializar BigInteger, conversión de cadenas ni formato en esta fuente optimizada. Comprueba comisión antes de restar; capital cero se rechaza y componentes desconectadas no importan. Para P decimales iniciales y C vértices retenidos, cota conservadora O(P^2+C*(C+M)*(P+C)) trabajo de dígitos y O(C*(P+C)+N+M) espacio. No redondea el capital inicial a centésimas. Constructores y aritmética contrastados con BigInteger, incluidos miles de decimales; conserva la base didáctica BigInteger.

Accepted exacto Java 1.8 #11327477: 0,093 s / 524 KB. Comparación
guardada del 2026-11-20: tiempo 4/353, memoria 3/353. Bajo
1024 KB solo tiempo determina admisión: cumple sin estrella y
sin otra meta de primer puesto. El anterior #11308454 de
0,125 s / 1224 KB es otro par histórico, no medición de este fuente.
Se conservan fuentes didácticos.

- `1162_shortest_paths_optimized.java`: 0.093 s / 524 KB; base didáctica conservada `1162_shortest_paths.java`: 0.125 s / 4932 KB.

`1162_shortest_paths_optimized.cpp`. Conserva Bellman–Ford síncrono exacto, la compresión de la componente inicial y búferes reutilizables de miembros en base 10^9. Analiza tasas y comisiones acotadas directamente como centésimas enteras, sin cadenas temporales ni conversiones mediante excepciones. El capital inicial mantiene toda su precisión decimal con el análisis anterior de cadena a miembros. No cambian relajaciones, escala del denominador ni criterio de ciclo rentable. Con D miembros como máximo e I bytes de entrada, tiempo O(N(N+M)D+I) y espacio O(ND+M+I); D crece con precisión y pasadas.

Accepted del fuente exacto #11326984: 0.001 s / 248 KB. Comparación G++ 13.2 guardada el 2026-11-20: tiempo 1/437, memoria 118/437.

`1162_shortest_paths_optimized.rs`. Conserva Bellman–Ford síncrono exacto con denominador común multiplicado por 100 por ronda. Dígitos u32 en base 10⁹ y acarreos u64 sustituyen base 100; reutiliza dos capas y buffers de resta/producto. Tasas/comisiones en centésimas exactas, precisión inicial conservada, sin comparación flotante. Con D dígitos máximos e I bytes: cota O(N(N+M)D+I) tiempo y O(ND+M+I) espacio; D depende de precisión y rondas.

Frente a `1162_shortest_paths.rs`: tiempo 0.046 s → 0.046 s; memoria 300 KB → 128 KB.

**C++, Go, Java.** Las tres versiones optimizadas mantienen Jacobi exacto y el sufijo
`_optimized`. Se restringen a la componente no dirigida de S: los puntos
son bidireccionales, las otras componentes nunca ayudan. Con C vértices
retenidos bastan C rondas. Es poda estructural, no garantiza poder pagar
cualquier comisión.

Go reutiliza buffers `big.Int` con almacenamiento propio y temporales;
copia con `Set`, sin asignar superficialmente la estructura. C++/Java
usan base `10^9`, lectura por bloques de nueve cifras y reutilización
de capacidad/temporales, evitando dígitos cortos u objetos inmutables.
Con comisión cero se omite la resta. Siempre se leen estados anteriores,
sin convertir el algoritmo en relajación en el mismo vector.

Con `B=10^9`, cada dígito es menor que B y el factor como máximo 10000:
producto más acarreo menor que `B·10000=10^13`, seguro en `uint64_t`
de C++ y `long` de Java. Restar solo si hay capital; préstamo 0 o 1,
representable en los tipos elegidos. Multiplicar con alias lee cada
dígito antiguo antes de escribir; buffers distintos poseen su memoria.
Se cubren cero, potencias de la base y cadenas de préstamos. La cota
asintótica es igual; se reducen dígitos, asignaciones y vértices.

Para ambos Go optimizados, D=O(P+N) es longitud máxima en bloques
de base fija, I bytes leídos. big.Int multiplica por tasas/comisiones
acotadas o 100, compara, resta y copia: O(D) cada vez, no coste
constante. Go comprimido hace hasta C<=N rondas; parsing Go usa
N. Cota común conservadora O(I+P²+N(N+M)D), incluida conversión
decimal; espacio vivo O(ND+M) con bloques DP/temporales propios,
token inicial y aristas. Comprimir reduce DP a C(C+M)D. Ninguno
de los Go llama al recolector Python.

**Python/PyPy.** Python mantiene Bellman–Ford síncrono exacto y la reserva 100^N: hasta N intercambios dividen por 100 sin perder dígitos. El decimal inicial se convierte en bloques de hasta 1000 dígitos, sin el límite de una conversión única. Las tuplas conservan comisiones exactas precalculadas. Cada ocho líneas se recogen objetos muertos del análisis; solo cambia su vida en memoria, nunca cantidades ni accesibilidad. Se intercambia tiempo de recolección por memoria máxima. Permanecen las cinco bases exactas claras.

Para Python optimizado D=O(P+N) mide bloques enteros de base
fija y G todo trabajo de collect() explícitos. N rondas hacen
O(N(N+M)) actualizaciones/copias de O(D), incluida multiplicación
o división por 100 o tasa acotada. Conversión por bloques y reserva
cuestan conservadoramente O(P²+N²+I). Total
O(I+P²+N(N+M)D+G). Cada una de O(M) comisiones precalculadas
puede retener D bloques además de O(N) enteros DP: espacio
O((N+M)D+I), incluidas conservadoramente líneas/tokens. O(N+M)
registros numéricos no implica registros de tamaño fijo. Hay hasta
floor(M/8) recolecciones durante entrada, coste G; no es gratis
ni se afirma ya medido por separado.

- `1162_shortest_paths_optimized.cpp`: 0.001 s / 248 KB; base: `1162_shortest_paths.cpp`, 0.046 s / 676 KB; cambio de tiempo -67.4%; cambio de memoria -63.3%; suelo del temporizador 0.015 s.
- `1162_shortest_paths_optimized.go`: 0.031 s / 1304 KB; base `1162_shortest_paths.go`: 0.031 s / 5436 KB; cambio respecto a la base: tiempo -0.0%, memoria -76.0%.

- `1162_shortest_paths_optimized.py`: 0.156 s / 416 KB; base `1162_shortest_paths.py`: 0.078 s / 708 KB; cambio respecto a la base: tiempo +100.0%, memoria -41.2%.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1162_parsing_optimized.go`. Los tipos y comisiones de dos decimales se leen como centésimas int64 exactas, sin enteros grandes temporales por arista. Se conservan cantidades iniciales arbitrarias, Bellman–Ford con denominador común y big.Int independientes reutilizados, sin aproximación flotante. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios. Los dígitos completos se convierten dentro del bloque, manteniendo local el cursor hasta un límite. La acumulación negativa admite el mínimo con signo y evita una rama o llamada por dígito, conservando EOF y signos opcionales.

Accepted #11329137 (Go 1.14 x64): **0.015 s / 1168 KB**. Comparación archivada: `1162_shortest_paths.go` (Go 1.14 x64) — 0.031 s / 5436 KB (#11308459).

La revisión parsing Go actual solo corrige dos comentarios de
E/S engañosos. Accepted #11329137 (0,015 s / 1168 KB) y la tabla
pertenecen a bytes anteriores; este cambio de comentarios espera
nuevo Accepted exacto. Algoritmo, E/S y bases relevantes intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths.cpp](1162_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.046 s | 676 KB | 11308458 |
| [1162_shortest_paths.go](1162_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.031 s | 5436 KB | 11308459 |
| [1162_shortest_paths.java](1162_shortest_paths.java) | Java 1.8 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.125 s | 4932 KB | 11308466 |
| [1162_shortest_paths.py](1162_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.078 s | 708 KB | 11308471 |
| [1162_shortest_paths.rs](1162_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.046 s | 300 KB | 11308481 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths_optimized.cpp](1162_shortest_paths_optimized.cpp) | G++ 13.2 x64 | shortest_paths | O(N(N+M)D+I) time; O(ND+M+I) space | AC | 0.001 s | 248 KB | 11326984 |
| [1162_shortest_paths_optimized.go](1162_shortest_paths_optimized.go) | Go 1.14 x64 | shortest_paths | O(I+P²+N(N+M)D) time; O(ND+M) space | AC | 0.031 s | 1304 KB | 11308453 |
| [1162_shortest_paths_optimized.java](1162_shortest_paths_optimized.java) | Java 1.8 | shortest_paths | O(P^2+C*(C+M)*(P+C)) digit time; O(C*(P+C)+N+M) storage | AC | 0.093 s | 524 KB | 11327477 |
| [1162_shortest_paths_optimized.py](1162_shortest_paths_optimized.py) \* | PyPy 3.10 x64 | shortest_paths | O(I+P²+N(N+M)D+G) time; O((N+M)D+I) space | AC | 0.156 s | 416 KB | 11309920 |
| [1162_shortest_paths_optimized.rs](1162_shortest_paths_optimized.rs) | Rust 1.75 x64 | shortest_paths | O(N(N+M)D+I) time; O(ND+M+I) space | AC | 0.046 s | 128 KB | 11325629 |
| [1162_parsing_optimized.go](1162_parsing_optimized.go) | Go 1.14 x64 | parsing | O(P^2 + N(N+M)(P+N)) | AC | 0.015 s | 1180 KB | 11331010 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
