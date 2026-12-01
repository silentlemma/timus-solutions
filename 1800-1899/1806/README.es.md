# 1806. Telégrafos móviles

[Timus 1806](https://acm.timus.ru/problem.aspx?space=1&num=1806) · dificultad 178 · graphs

Problema original de Pavel Atnashev, de la subregión oriental del NEERC 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada uno de n telégrafos tiene un número distinto de diez cifras. Un
mensaje puede ir de a a b si b difiere de a en exactamente una cifra o
por un intercambio de dos cifras; tarda cost[l], donde l es la longitud
de su prefijo común. Hallar la ruta más rápida del primer telégrafo al
último, o indicar que no existe.

Límite de tiempo: 3 segundos. Límite de memoria: 256 MB.

## Entrada

La primera línea contiene n (2 ≤ n ≤ 50000). La segunda tiene diez costes enteros entre 1 y 10000 en orden no creciente, para prefijos comunes de longitud 0 a 9. Siguen n líneas con cadenas distintas de exactamente diez dígitos decimales; se permiten ceros iniciales. Los índices son 1 a n en orden de entrada: origen 1 y destino n.

## Salida

Si no hay ruta, imprimir solo -1. En otro caso imprimir el tiempo mínimo, el número de telégrafos de la ruta y sus índices desde 1 hasta n en orden del recorrido. Los índices empiezan en uno; sirve cualquier ruta óptima.

## Evaluación

El checker local acepta cualquier ruta óptima válida. Comprueba tokens enteros, longitud positiva igual al número de vértices, índices dentro del rango, extremos 1 y n, cambio de una cifra o intercambio en cada arista y suma de costes. El mínimo y el caso -1 se comparan con la respuesta guardada o generada: el checker no calcula por sí mismo caminos mínimos. Enteros malformados, ruta vacía, tokens sobrantes y aristas inválidas se rechazan con código 1.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
9 9 9 9 9 9 9 9 3 1
0000000000
0000000001
0000000010
0000000011
```

Salida:

```
4
3
1 2 4
```

### Ejemplo 2

Entrada:

```
2
10 9 8 7 6 5 4 3 2 1
7777777777
8888888888
```

Salida:

```
-1
```

## Solución

Ejecutar Dijkstra desde el vértice 1, con pesos estrictamente positivos. Por cada vértice fijado generar como máximo 90 cambios de una cifra y 45 intercambios de cifras distintas; buscar los candidatos en una tabla hash de números a índices. Un cambio en posición p desde cero, o un intercambio p<q, difiere por primera vez en p y cuesta cost[p]. Las potencias de diez fijas conservan las diez posiciones, incluidos ceros iniciales. Se omiten entradas obsoletas; al extraer n queda fijada su distancia. Los predecesores reconstruyen una ruta óptima. Se generan todos los vecinos legales y ninguna transición ilegal, por lo que se aplica la corrección usual de Dijkstra.

El primer ejemplo propio admite 1→2→4 por 1+3=4 y 1→3→4 por 3+1=4; el checker debe aceptar ambas rutas. En el segundo difieren las diez cifras y no hay arista.

Sea E el número de aristas dirigidas, E≤135n, e I los bytes de entrada. Con acceso hash amortizado O(1), el tiempo es O(135n+(n+E)log(n+E)), es decir O(n log n) para diez cifras fijas, más O(I) de lectura. Las tablas planas deterministas de C++/Go/Java/Rust compactos usan sondeo lineal: estar como mucho medio llenas no garantiza acceso O(1) en el peor caso. Las colisiones pueden exigir O(n) sondeos por consulta y dan la cota conservadora O(n²+n log n), incluida la construcción. Los contenedores hash estándar también requieren supuestos de acceso medio para la cota condicional; la biblioteca Java puede ofrecer garantías mejores. T_hash en las tablas es este tiempo condicionado, no una promesa incondicional.

Arreglos, hash, predecesores y ruta ocupan O(n). Los montículos con duplicados de todas las versiones básicas y de Python/Rust compactos ocupan O(n+E)=O(n); los indexados de C++/Go/Java compactos tienen como máximo n entradas. Ambos Rust retienen el String completo de entrada: O(n+I). Ambos Python alcanzan O(n+I) por leer y dividir toda la entrada; borrar tokens antes de la búsqueda compacta no elimina ese pico. Las demás versiones leen incrementalmente y usan O(n), incluidos el StringBuilder Java y las cadenas de salida del Go básico. Rust compacto conserva BinaryHeap perezoso y toda la entrada aunque imprima la ruta con BufWriter.

Los números requieren 64 bits; intercambiar cifras iguales no crea arista. Los pesos positivos hacen simple una ruta mínima: como máximo n−1 aristas de coste 10000, distancia ≤499990000, dentro de 32 bits con signo. Los programas enumeran cambios de diez cifras y no construyen todas las parejas cuadráticas.

## Soluciones optimizadas

La solución optimizada en C++ sustituye `std::unordered_map` por una
tabla plana de direccionamiento abierto cuyo tamaño es una potencia de
dos, al menos `2n`, y cuyas casillas guardan el índice del telégrafo más
uno, y cero si están vacías; la casilla se elige por hash multiplicativo
del número, una colisión pasa a la casilla siguiente y, como la tabla
está como mucho medio llena, una búsqueda suele terminar tras pocos
sondeos. Las distancias son `int`: una ruta más rápida tiene como mucho
`n − 1 ≤ 49 999` pasos de como mucho 10000 cada uno, menos de
`5 · 10^8 < 2^31`. La cola es un montículo binario indexado con
disminución de clave, así que cada telégrafo ocupa como mucho una
casilla del montículo en lugar de entradas repetidas, y el arreglo del
montículo se reutiliza para imprimir la ruta. Los números se analizan a
mano desde bloques de 4 KB en lugar de leerlos como cadenas con `scanf`
y convertirlos: {1806_graphs_optimized.cpp}.

La solución optimizada en Go sustituye el mapa por una tabla plana de
direccionamiento abierto de índices `int32` cuyo tamaño es una potencia
de dos, al menos `2n`, donde cero marca una casilla vacía; la casilla se
elige por hash multiplicativo del número, una colisión pasa a la casilla
siguiente y la tabla medio vacía suele mantener cortos los sondeos. Las
distancias son `int32`: una ruta más rápida tiene como mucho
`n − 1 ≤ 49 999` pasos de como mucho 10000 cada uno, menos de
`5 · 10^8 < 2^31`. La cola es un montículo binario indexado de `int32`
con disminución de clave en lugar de `container/heap` con sus llamadas
por interfaz y entradas repetidas. Los números se analizan a mano desde
el lector con búfer en lugar de con `fmt.Fscan`, y la ruta se escribe
directamente en la salida: {1806_graphs_optimized.go}.

La solución optimizada en Java sustituye el `HashMap` de claves `Long`
empaquetadas por una tabla plana de direccionamiento abierto de índices
`int` cuyo tamaño es una potencia de dos, al menos `2n`, donde cero
marca una casilla vacía; la casilla se elige por hash multiplicativo del
número, una colisión pasa a la casilla siguiente y la tabla medio vacía
suele mantener cortos los sondeos. Las distancias son `int`: una ruta
más rápida tiene como mucho `n − 1 ≤ 49 999` pasos de como mucho
10000 cada uno, menos de `5 · 10^8 < 2^31`. La cola es un montículo
binario indexado con disminución de clave en lugar de una
`PriorityQueue` de pares `long[]` con un comparador lambda, así que no
se crea ningún objeto por entrada de la cola. Los números se analizan a
mano desde bloques de bytes de 4 KB: {1806_graphs_optimized.java}.

La solución optimizada en Python anota, para cada posición, qué dígitos
aparecen en ella en algún número de telégrafo, y se salta los cambios e
intercambios que pondrían allí otro dígito, porque ningún telégrafo
puede tener ese número vecino. Un telégrafo sale del diccionario de
números en cuanto se extrae de la cola, porque con costes positivos ya
no puede mejorar, así que las búsquedas posteriores encuentran menos
números, y la lista de tokens de la entrada se libera antes de la
búsqueda. Su Accepted seleccionado usa PyPy: {1806_graphs_optimized.py}. El CPython básico y el PyPy compacto cambian a la vez el código y el intérprete; las mediciones no aíslan una aceleración causada por el intérprete.

La solución optimizada en Rust sustituye el `HashMap` por una tabla
plana de direccionamiento abierto de índices `u32` cuyo tamaño es una
potencia de dos, al menos `2n`, donde cero marca una casilla vacía; la
casilla se elige por hash multiplicativo del número, una colisión pasa a
la casilla siguiente y la tabla medio vacía suele mantener cortos los
sondeos. Las distancias son `i32` y los vértices del montículo `u32`, la
mitad de `i64` y `usize`: una ruta más rápida tiene como mucho
`n − 1 ≤ 49 999` pasos de como mucho 10000 cada uno, menos de
`5 · 10^8 < 2^31`. Los dígitos de un número van a un arreglo fijo en
lugar de a un vector nuevo por cada telégrafo, y la ruta se escribe
directamente en la salida en lugar de reunirse en cadenas:
{1806_graphs_optimized.rs}.

### Mejora medida

Cada versión optimizada tiene Accepted y reduce el tiempo o la memoria
al menos un 30% frente a la versión básica del mismo lenguaje. Se
conservan los fuentes básicos. Una reducción negativa indica mayor
coste. El asterisco solo se refiere al objetivo de clasificación.

- `1806_graphs_optimized.cpp`: reducción de tiempo +65.06%; reducción de
  memoria +70.82%; base: `1806_graphs.cpp`.

- `1806_graphs_optimized.go`: reducción de tiempo +38.11%; reducción de
  memoria +65.91%; base: `1806_graphs.go`.

- `1806_graphs_optimized.java`: reducción de tiempo +46.02%; reducción
  de memoria +69.51%; base: `1806_graphs.java`.

- `1806_graphs_optimized.py`: reducción de tiempo +58.00%; reducción de
  memoria +16.30%; base: `1806_graphs.py`.

- `1806_graphs_optimized.rs`: reducción de tiempo +35.78%; reducción de
  memoria +50.36%; base: `1806_graphs.rs`.

## Notas por lenguaje

T_hash significa O(n log n) con hash amortizado O(1); la cota conservadora por colisiones O(n²+n log n) se explica arriba. Añadir O(I) de lectura. Diez cifras son fijas: el factor 135 no crece con n. El espacio incluye la entrada retenida.

C++/Go/Java compactos combinan tablas planas, distancias de 32 bits y montículos indexados. Rust compacto estrecha tipos, pero conserva duplicados en el montículo. Python descarta dígitos ausentes de cada posición; con pesos positivos es seguro borrar números ya fijados. Se conservan fuentes básicos y comentarios sustanciales. Los porcentajes siguientes describen los pares históricos elegidos, no un criterio independiente ni una comparación controlada de intérpretes. Rigen los [criterios de clasificación](../../RATING_CRITERIA.md); Python básico permanece por claridad aunque solo la implementación optimizada alcance el umbral numérico.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1806_graphs.cpp](1806_graphs.cpp) | G++ 13.2 x64 | graphs | T_hash; O(n) space | AC | 0.312 s | 4756 KB | 11304248 |
| [1806_graphs.go](1806_graphs.go) | Go 1.14 x64 | graphs | T_hash; O(n) space | AC | 0.328 s | 8788 KB | 11290019 |
| [1806_graphs.java](1806_graphs.java) | Java 1.8 | graphs | T_hash; O(n) space | AC | 0.578 s | 12740 KB | 11304250 |
| [1806_graphs.py](1806_graphs.py) | Python 3.12 x64 | graphs | T_hash; O(n+I) space | AC | 2.343 s | 16464 KB | 11304252 |
| [1806_graphs.rs](1806_graphs.rs) | Rust 1.75 x64 | graphs | T_hash; O(n+I) space | AC | 0.218 s | 6680 KB | 11304254 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1806_graphs_optimized.cpp](1806_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | T_hash; O(n) space | AC | 0.109 s | 1388 KB | 11307284 |
| [1806_graphs_optimized.go](1806_graphs_optimized.go) | Go 1.14 x64 | graphs | T_hash; O(n) space | AC | 0.203 s | 2996 KB | 11307288 |
| [1806_graphs_optimized.java](1806_graphs_optimized.java) | Java 1.8 | graphs | T_hash; O(n) space | AC | 0.312 s | 3884 KB | 11307286 |
| [1806_graphs_optimized.py](1806_graphs_optimized.py) | PyPy 3.10 x64 | graphs | T_hash; O(n+I) space | AC | 0.984 s | 13780 KB | 11307367 |
| [1806_graphs_optimized.rs](1806_graphs_optimized.rs) | Rust 1.75 x64 | graphs | T_hash; O(n+I) space | AC | 0.140 s | 3316 KB | 11307327 |
