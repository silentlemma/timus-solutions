# 1169. Una red conexa con exactamente K pares críticos de ordenadores

[Timus 1169](https://acm.timus.ru/problem.aspx?space=1&num=1169) · dificultad 725 · constructive

Problema original de Mugurel Ionut Andreica, del Romanian Open Contest de diciembre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Hay que conectar `1 ≤ N ≤ 100` ordenadores con conexiones bidireccionales en
una sola red. Un par de ordenadores es crítico si quitar alguna conexión
los separa. Hay que construir una red con exactamente `K` pares críticos o
indicar que no existe.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Enteros N, K con 1<=N<=100 y 0<=K<=N(N-1)/2. Etiquetas 1..N;
como mucho una conexión no dirigida por pareja distinta.

## Salida

Cualquier lista válida, una pareja de etiquetas 1..N por línea,
sin bucles ni duplicados, o -1 si imposible. Sin cabecera de número
de aristas. N=1,K=0 permite lista vacía.

## Evaluación

Se acepta cualquier red cuyas conexiones sean distintas, unan ordenadores
distintos, los conecten todos y den exactamente `K` pares críticos; el
comprobador busca los puentes y cuenta los pares por sí mismo. `-1` debe
coincidir con la respuesta guardada.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 9
```

Salida:

```
1 2
2 3
3 1
3 4
4 5
5 6
6 4
```

## Actualización de envíos aceptados

Archivos actualizados: [1169_constructive.py](1169_constructive.py), [1169_constructive.rs](1169_constructive.rs), [1169_dp.java](1169_dp.java). Las tablas de soluciones muestran los nuevos Accepted correspondientes exactamente al código fuente de estos archivos. Las mediciones y posiciones comparativas anteriores pertenecen a versiones previas y se conservan como datos históricos. La auditoría en caché confirma implementaciones que cumplen los criterios en todos los lenguajes disponibles. Se conservan las versiones didácticas por su claridad; si un mismo archivo cubre también la versión rápida, debe cumplir el criterio de rendimiento.

## Solución

Al quitar los puentes de una red conexa queda dividida en partes
2-arista-conexas, y dos ordenadores forman un par no crítico exactamente
cuando están en la misma parte. Una parte tiene un ordenador o al menos
tres (dos ordenadores necesitarían dos conexiones entre ellos), y
cualquier tamaño así se puede realizar: cada parte de tamaño `s ≥ 3` es un
ciclo y las partes se unen en cadena con conexiones sueltas, que son los
puentes. Así que la pregunta es si `N` se puede repartir en tamaños de
`{1, 3, 4, …}` con `Σ s·(s − 1)/2 = N·(N − 1)/2 − K`.

Es una mochila pequeña: `reach[m][t]` dice si `m` ordenadores se pueden
repartir con `t` pares no críticos. Añadir una parte de tamaño `s` lleva
`reach[m − s][t]` a `reach[m][t + s(s − 1)/2]`. Recorriendo hacia atrás
desde `reach[N][target]` se recuperan los tamaños. `O(N²·N²)` pasos de
bits en el peor caso, unos 20 millones, o muchos menos con conjuntos de
bits.

Sean B=N(N-1)/2,T=B-K. Tablas booleanas nativas simples guardan
(N+1)(B+1) celdas: O(NB)=O(N³) espacio y O(N²B)=O(N⁴)
actualizaciones escalares. Python guarda N+1 enteros de hasta
B+1 bits: O(NB) bits más objetos/índices. C++ reserva 4951 bits
por fila independientemente de B. Desplazar/OR no cuesta un bit:
hasta ceil((B+1)/w) palabras, O(N² ceil((B+1)/w)) operaciones
de palabra con filas adecuadas; C++ sustituye B+1 por 4951. DP
unidimensional Go/Java/Rust usa O(N(T+1)) tiempo, O(T+1) celdas
más O(N) reconstrucción/aristas. Lectores completos retienen I bytes.

En ambos buscadores Python, estado fallido=(vértices restantes,
pares restantes, máximo ciclo). Hasta O(N²(T+1)) estados, cada uno
prueba N tamaños. Con acceso esperado O(1) a conjuntos y aritmética
unitaria de estos conteos acotados: O(N³(T+1))<=O(N⁵) tiempo y
O(N²(T+1))<=O(N⁴) registros. Recursión, tamaños y aristas añaden
O(N), entrada completa I bytes. No es coste constante de bits para
isqrt arbitrario al crecer N. Aquí N<=100 implica 1+8T<=39601;
argumentos pequeños, sin construir tabla previa.

Detalles a tener en cuenta:

- no existe una parte de dos ordenadores, así que por ejemplo un triángulo
  más un árbol es posible, pero un único par no crítico no;
- con `N = 1` no hace falta ninguna conexión y el único `K` posible es 0;
- un árbol hace críticos todos los pares, un solo ciclo ninguno.

Todos los veredictos se compararon con una solución escrita aparte para
todo `K` con `N ≤ 12` y para 300 pares aleatorios hasta `N = 100`, y cada
red impresa pasó el comprobador.

## Notas por lenguaje

- C++ guarda cada `reach[m]` como bitset y Python como entero grande, así
  que una parte se añade con un desplazamiento; Go, Java y Rust usan
  tablas booleanas normales.

## Soluciones optimizadas

Go usa una mochila ilimitada unidimensional. Para cada número de pares no críticos, minimiza los vértices que pertenecen a ciclos. Los restantes quedan aislados en sus componentes, y los tamaños guardados permiten reconstruir la solución. El envío 11317280 tardó 0.031 s y usó 1104 KB frente a 0.062 s y 1680 KB en la base.

Rust usa una mochila ilimitada unidimensional. Para cada número de pares no críticos, minimiza los vértices que pertenecen a ciclos. Los restantes quedan aislados en sus componentes, y los tamaños guardados permiten reconstruir la solución. El envío 11317285 tardó 0.015 s y usó 200 KB frente a 0.031 s y 616 KB en la base.

Java usa una mochila ilimitada unidimensional. Para cada número de pares no críticos, minimiza los vértices que pertenecen a ciclos. Los restantes quedan aislados en sus componentes, y los tamaños guardados permiten reconstruir la solución. El envío 11317286 tardó 0.109 s y usó 492 KB frente a 0.343 s y 2136 KB en la base.

Python prueba tamaños de ciclos en orden decreciente y memoriza los estados fallidos por vértices y pares restantes y tamaño máximo del ciclo. El envío 11317371 tardó 0.093 s y usó 692 KB, frente a 0.109 s y 592 KB de la versión sencilla. En la clasificación guardada, el envío quedó segundo en tiempo y primero en memoria.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321735 · Go 1.14 x64 №11322174 · Java 1.8 №11322176 · Python 3.12 x64 №11328267 · Rust 1.75 x64 №11322180.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1169_backtracking_parsing_optimized.py` y su predecesor dado
calculan costes triangulares y límites isqrt a demanda; ninguno
construye lista inicial de N elementos. El nuevo expande fórmula
y añade capacidad con máximo ciclo u: para r vértices restantes,
full=r//u,tail=r%u, como mucho
full*u(u-1)/2+tail(tail-1)/2 pares no críticos. Por convexidad
maximiza llenar bloques u; permitir cola de dos solo relaja la cota.
También rechaza u<3. Se conservan memoria de fallos y reconstrucción;
vacía ambos flujos antes de os._exit(0), evitando cierre del
intérprete tras escribir respuesta completa.

Accepted #11329235 (Python 3.12 x64): **0.078 s / 988 KB**. Comparación archivada: `1169_backtracking.py` (Python 3.12 x64) — 0.093 s / 692 KB (#11317371).

La revisión Python nueva actual corrige comentarios del límite
inverso y nombra factor discriminante 8 intacto. Accepted #11329235
(0,078 s / 988 KB) y tabla son de bytes anteriores; este cambio
de comentario/constante espera Accepted exacto nuevo. Bases y
búsqueda matemática intactas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1169_constructive.cpp](1169_constructive.cpp) | G++ 13.2 x64 | constructive | O(N⁴) bit steps | AC | 0.015 s | 236 KB | 11321735 |
| [1169_constructive.go](1169_constructive.go) | Go 1.14 x64 | constructive | O(N⁴) bit steps | AC | 0.062 s | 1680 KB | 11322174 |
| [1169_constructive.java](1169_constructive.java) | Java 1.8 | constructive | O(N⁴) bit steps | AC | 0.343 s | 2136 KB | 11322176 |
| [1169_constructive.py](1169_constructive.py) | Python 3.12 x64 | constructive | O(N⁴) bit steps | AC | 0.078 s | 608 KB | 11330222 |
| [1169_constructive.rs](1169_constructive.rs) | Rust 1.75 x64 | constructive | O(N⁴) bit steps | AC | 0.046 s | 632 KB | 11330223 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1169_dp.go](1169_dp.go) | Go 1.14 x64 | dp | O(N(T+1)) | AC | 0.031 s | 1104 KB | 11317280 |
| [1169_dp.rs](1169_dp.rs) | Rust 1.75 x64 | dp | O(N(T+1)) | AC | 0.015 s | 200 KB | 11317285 |
| [1169_dp.java](1169_dp.java) | Java 1.8 | dp | O(N(T+1)) | AC | 0.109 s | 512 KB | 11330224 |
| [1169_backtracking.py](1169_backtracking.py) | Python 3.12 x64 | backtracking | expected O(N³(T+1)) word work | AC | 0.093 s | 692 KB | 11317371 |
| [1169_backtracking_parsing_optimized.py](1169_backtracking_parsing_optimized.py) | Python 3.12 x64 | backtracking, parsing | expected O(N³(T+1)) word work | AC | 0.078 s | 976 KB | 11331093 |
