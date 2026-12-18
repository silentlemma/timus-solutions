# 1997. Emparejar visitas evitando un intervalo de duraciones

[Timus 1997](https://acm.timus.ru/problem.aspx?space=1&num=1997) · dificultad 549 · matching

Problema original de Denis Dublennykh, preparado por Oleg Dolgorukov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un registro contiene todas las entradas y salidas de visitantes; el
local está vacío antes y después del registro. Cada visita debe durar
como máximo `b` unidades o como mínimo `a`. El intervalo abierto entre
ambos límites está prohibido. Determinar si todos los eventos admiten
esa explicación y, de ser así, dar cualquier asignación completa de
salidas a entradas.

Hay `2≤n≤1000` eventos, `1≤b,a≤10^9`, `b+1<a`. Los tiempos son distintos
y crecientes, entre 1 y `10^9`. La dirección 0 significa entrada y 1
salida. Tiempo 1 segundo y memoria 64 MB.

## Entrada

Primero `a b`, después `n`, y luego `n` líneas con tiempo y dirección.

## Salida

Escribir `Liar` si no existe una asignación completa. En otro caso
escribir `No reason` y una pareja de tiempos de entrada y salida por
visitante. Se acepta cualquier emparejamiento correcto en cualquier
orden.

## Evaluación

El checker valida directamente una explicación positiva: cada entrada y salida se usa una vez y toda duración es positiva y permitida. Para `Liar`, busca independientemente un emparejamiento perfecto mediante filas de bits y caminos aumentantes ordinarios. El archivo esperado no decide la factibilidad, por lo que también se rechaza un `Liar` almacenado o generado incorrectamente. Se acepta cualquier asignación válida y orden de pares. `python tests/checker.py --self-test` prueba exhaustivamente emparejamientos pequeños, límites de duración, respuestas incorrectas y archivos esperados deliberadamente erróneos.

## Ejemplos

```
6 3
4
1 0
2 0
5 1
10 1
```

```
No reason
1 10
2 5
```

```
6 3
4
1 0
2 0
6 1
10 1
```

```
Liar
```

En el primero las visitas `(1,10)` y `(2,5)` duran 9 y 3 unidades,
cumpliendo los límites largo y corto. En el segundo la salida a tiempo 6
produciría duración 5 o 4 con cualquiera de las entradas, ambas
prohibidas. Una salida posterior no puede reparar ese evento.

## Solución

Construimos un grafo bipartito: un vértice izquierdo por entrada y uno
derecho por salida. Una entrada `e` se conecta con una salida `x`
exactamente si `x>e` y se cumple `x−e≤b` o `x−e≥a`. La igualdad en ambos
límites está permitida. Cada arista representa una visita posible.

Una explicación válida equivale a un emparejamiento perfecto. La
explicación usa cada entrada y salida una vez y por tanto define dicho
emparejamiento. Recíprocamente, sus aristas producen visitas positivas
permitidas que utilizan todos los eventos. Si las cantidades de entradas
y salidas difieren, no hay solución.

### Caminos aumentantes por capas

Aplicamos Hopcroft–Karp. Guardamos la pareja de cada vértice,
inicialmente libre. BFS empieza en todos los vértices izquierdos libres,
recorre opciones derechas y vuelve por la pareja actual de un vértice
ocupado. Guarda distancias izquierdas y la longitud mínima hasta un
extremo derecho libre.

DFS sigue solo capas consecutivas y termina únicamente en un vértice
derecho libre a esa distancia mínima. Al regresar por un camino exitoso,
sustituye parejas en ambos lados y aumenta el tamaño en uno. Un cursor
por vértice izquierdo evita revisar otra vez opciones fallidas dentro de
la fase. Un vértice fallido se elimina de las capas actuales. Repetimos
fases BFS hasta que no exista camino aumentante.

Cambiar las aristas de un camino alternante conserva el emparejamiento y
aumenta su cardinalidad. Si al terminar existiera uno mayor, la
diferencia simétrica contendría un camino alternante con extremos
libres, contradiciendo el último BFS. El resultado es máximo; explica el
registro si su tamaño coincide con el número de entradas. Se imprimen
los tiempos de los eventos emparejados.

Una fase cuesta `O(E+V)`: BFS recorre el grafo y los cursores DFS
examinan cada arista como máximo una vez. Al agotar caminos mínimos
aumenta su longitud. Después de `O(sqrt V)` fases los caminos son
largos; al ser disjuntos en vértices, quedan como máximo `O(sqrt V)`
aumentos. Se obtiene la cota estándar `O((E+V) sqrt V)`.

### Un criterio local no basta

Con `a=10,b=2`, entradas 1 y 10 y salidas 11 y 14 admiten
`(10,11),(1,14)`. Asignar primero la salida 11 a la entrada elegible más
antigua deja duración prohibida 4. El emparejamiento permite revisar
decisiones anteriores.

### Complejidad

Como máximo 500 vértices por lado y 250000 aristas. Construir el grafo
cuesta `O(n²)`; emparejar, `O((E+V) sqrt V)`. Total `O(n² sqrt n)` tiempo y
`O(n²)` memoria para las cinco bases Hopcroft–Karp de grafo explícito. Cada llamada recursiva avanza
una capa izquierda, con profundidad máxima 500. Las diferencias caben en
32 bits con signo; Rust también usa tiempos de 64 bits.

La entrada da `a` antes de `b`; dirección 0 es entrada. Las duraciones
iguales a `b` y `a` son válidas; el intervalo abierto y las salidas
anteriores están prohibidos. Que cada vértice tenga una arista no basta:
varias entradas pueden necesitar la misma salida. Reiniciar cursores por
fase y actualizar ambas parejas al aumentar.

La versión didáctica en C++ construye el mismo grafo de duraciones y busca un camino aumentante por entrada. DFS toma una salida permitida si está libre o intenta reasignar su pareja actual a otra salida. Cada búsqueda visita cada salida como máximo una vez. Si no hay camino, las entradas procesadas ya no se pueden emparejar todas y el registro completo es imposible. Las parejas finales reconstruyen las visitas. Con V entradas y E aristas, tiempo O(V² + VE) y espacio O(V + E).

## Notas por lenguaje

Las cinco bases Hopcroft–Karp guardan listas de adyacencia explícitas; el C++ didáctico adicional busca un camino aumentante ordinario por entrada. C++ y Go usan tiempos enteros, Java usa int, Python enteros exactos y Rust i64. Las diferencias caben en 32 bits con signo. El Go implícito también calcula e+a y e+b, como máximo 2×10^9. Sus índices uint16 y parejas/distancias int16 cubren hasta 500 visitantes y el marcador −1. Rust optimizado guarda destinos en u16, pero conserva índices de matching usize. Cada búsqueda recursiva pasa por vértices izquierdos distintos y tiene profundidad máxima 500. Python y Rust ordinario conservan toda la entrada; Rust optimizado lee bloques acotados, pero guarda registros, grafo y respuesta. Estos cambios de E/S no alteran el algoritmo de emparejamiento.

## Soluciones optimizadas

Go conserva Hopcroft–Karp sin listas de adyacencia densas. Entradas y salidas ya ordenadas; para entrada e, índices permitidos forman e<x≤e+b y x≥e+a. Tres punteros monótonos hallan todos los límites linealmente. BFS y cursores DFS recorren primer intervalo, saltan hueco prohibido y recorren segundo. Son exactamente las aristas explícitas: misma prueba de caminos aumentantes mínimos. Hasta500 visitantes permiten uint16 para índices e int16 para parejas y distancias con−1. Cola reutilizada, sin listas de registros/resultado ni fmt; sumas de umbrales≤2×10^9 caben en int32. V visitantes y E aristas implícitas: O((E+V) sqrt V) para matching, O(n) preparación y O(V+n) espacio en lugar de O(E+V). Cantidades desiguales fallan y duraciones son positivas y permitidas. Se conservan las versiones sencillas significativas de grafo explícito; los demás lenguajes usan los fuentes que cumplen los criterios descritos abajo.

Las bases conservadas de C++ y Java cubren el conjunto rápido sin copias. En la auditoría guardada, C++ #11292418 (0.015 s, 772 KB) cumple con puesto temporal 1/36, sin comparar memoria por ser menor de 1024 KB; Java #11328331 (0.109 s, 1116 KB) cumple ambas clasificaciones ordinarias: tiempo 2/13 y memoria 1/13. Python #11292420 (0.109 s, 4532 KB) cumple la comparación de muestra pequeña del compilador exacto: cinco rivales seleccionan el tercer resultado #11139161 (0.234 s, 4756 KB), con límites de 0.26910 s y 5469.40 KB. Rust usa la versión optimizada independiente #11328976 (0.031 s, 396 KB): solo se compara tiempo y cumple el límite de 0.046 s que contempla los ticks frente al único rival del mismo compilador #10854323 (0.031 s). Rust sencillo #11292422 (0.015 s, 1656 KB) es correcto, pero supera el límite de memoria de 377.20 KB de ese rival y no cubre el conjunto rápido. Go dispone de la versión implícita indicada abajo. Se conservan todos los números Accepted y sus mediciones.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1997_matching_implementation_optimized.rs`. Los destinos acotados de adyacencia se guardan en 16 bits y se convierten a índice al visitar. No cambian el recorrido ni las condiciones de respuesta. Se leen tokens con un búfer nativo acotado; los cortos se guardan dentro del objeto y solo los largos reservan espacio extra. La conversión decimal conserva las cotas con signo sin guardar toda la entrada de comandos. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

Accepted #11328976 (Rust 1.75 x64): **0.031 s / 396 KB**. Comparación archivada: `1997_matching.rs` (Rust 1.75 x64) — 0.015 s / 1656 KB (#11292422).

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1997_matching.cpp](1997_matching.cpp) | G++ 13.2 x64 | matching | O(n^2 sqrt n) | AC | 0.015 s | 772 KB | 11292418 |
| [1997_matching.go](1997_matching.go) | Go 1.14 x64 | matching | O(n^2 sqrt n) | AC | 0.015 s | 4116 KB | 11292419 |
| [1997_matching.java](1997_matching.java) | Java 1.8 | matching | O(n^2 sqrt n) | AC | 0.109 s | 1116 KB | 11328331 |
| [1997_matching.py](1997_matching.py) | Python 3.12 x64 | matching | O(n^2 sqrt n) | AC | 0.109 s | 4532 KB | 11292420 |
| [1997_matching.rs](1997_matching.rs) | Rust 1.75 x64 | matching | O(n^2 sqrt n) | AC | 0.015 s | 1656 KB | 11292422 |
| [1997_dfs_matching.cpp](1997_dfs_matching.cpp) | G++ 13.2 x64 | dfs, matching | O(V² + VE) | AC | 0.015 s | 764 KB | 11315933 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1997_matching_optimized.go](1997_matching_optimized.go) | Go 1.14 x64 | matching | O(n + (E+V) sqrt V) | AC | 0.015 s | 928 KB | 11315782 |
| [1997_matching_implementation_optimized.rs](1997_matching_implementation_optimized.rs) | Rust 1.75 x64 | matching, implementation | O(n^2 sqrt n) | AC | 0.031 s | 396 KB | 11328976 |
