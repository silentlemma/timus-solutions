# 1031. El conjunto más barato de billetes de tren con tres tarifas

[Timus 1031](https://acm.timus.ru/problem.aspx?space=1&num=1031) · dificultad 392 · dp, two_pointers

Problema original de Pavel Zaletsky, del III Campeonato Universitario por Equipos de Programación de los Urales, 1999.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N` estaciones (`2 ≤ N ≤ 10 000`) están sobre una línea; la estación 1 está
a distancia 0 y las demás a distancias crecientes dadas (como mucho `10^9`, y
estaciones vecinas a como mucho `L3`). Un billete cubre un viaje entre dos
estaciones a distancia `X`: cuesta `C1` si `X ≤ L1`, `C2` si `L1 < X ≤ L2`,
`C3` si `L2 < X ≤ L3`, y los viajes más largos requieren varios billetes,
cambiando en estaciones (`1 ≤ L1 < L2 < L3 ≤ 10^9`,
`1 ≤ C1 < C2 < C3 ≤ 10^9`). Encuentra la forma más barata de viajar entre dos
estaciones dadas; la respuesta no supera `10^9`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene seis enteros: `L1 L2 L3 C1 C2 C3`. Después vienen el entero `N` y dos números enteros de estación distintos
en `1..N` (en cualquier orden). Las siguientes `N - 1` líneas dan
distancias enteras positivas y distintas desde la estación 1 hasta
las estaciones 2..`N`, en orden creciente.

## Salida

El menor precio total.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.


El auxiliar independiente `tests/check_fixture_06.py` construye el grafo no dirigido completo de billetes legales para el caso guardado 06 y ejecuta Dijkstra con cola de prioridad. Comprueba las desigualdades de cota inferior de todas las aristas y una ruta de coste igual, confirmando 1430 sin ninguna DP por estaciones. `python tests/check_fixture_06.py` imprime JSON con los hashes del caso y el certificado. Se comprueba la reproducción exacta de `tests/06.certificate.json`; tras un cambio deliberado del caso, se regenera con `python tests/check_fixture_06.py --write`.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 6 8 20 30 40
7
2 6
3
5
9
12
17
19
```

Salida:

```
70
```

### Ejemplo 2

Entrada:

```
1 2 3 1 2 3
2
2 1
1
```

Salida:

```
1
```

## Solución

Se intercambian las estaciones para que `a < b`; ir hacia atrás nunca
ayuda. Sea `cost[i]` la forma más barata de ir de `a` a la estación `i`,
con `cost[a] = 0`; el último billete va de alguna estación `j` a `i` y cuesta
la tarifa de la distancia `x[i] - x[j]`.

**DP cuadrática.** Se prueban todas las `j` con `x[i] - x[j] ≤ L3`. Son hasta
`N^2 / 2 = 5·10^7` pasos cuando un billete llega lejos: suficiente en C++,
no en Python.

**Tres punteros.** `cost` nunca decrece a lo largo de la línea: un camino a
la estación `i + 1` termina con un billete desde alguna `j`, y el billete de
`j` a `i` no es más largo, así que no es más caro. Por tanto, para un billete
de la tarifa `k` el mejor origen es la estación **más lejana** `j` con
`x[i] - x[j] ≤ Lk`: tiene el menor `cost` entre todos los orígenes que
alcanza esa tarifa. Al crecer `i`, esos orígenes más lejanos solo avanzan,
así que se guarda un puntero por tarifa y se adelanta mientras la distancia
supere `Lk`. Cada paso prueba tres candidatos: `O(N)` en total.

Aunque las bandas tarifarias son disjuntas, la recurrencia puede probar el precio `Ck` para toda distancia de hasta `Lk`. Cada transición legal aparece con su precio real; las transiciones adicionales solo cobran de más. Si un candidato usa una tarifa superior a la de su banda real, la ventana más barata también contiene su estación inicial. Por la monotonía de `cost`, el primer predecesor de esa ventana tiene un coste de prefijo no mayor; su candidato con la tarifa menor domina al candidato sobrevalorado. El mínimo coincide así con la recurrencia original de bandas disjuntas.

Ambas DP guardan `O(N)` posiciones y costes; los tres punteros añaden
solo estado constante. Las bases Python y Rust también guardan toda
la entrada, `O(I)`, siendo `I` su longitud. Python optimizado usa arreglos
compactos `O(N)` y bloques acotados. Rust optimizado conserva solo
`K = b - a + 1` posiciones/costes: `O(K)`. Go optimizado reserva arreglos
para el límite de 10000 estaciones; su capacidad es lineal en ese límite,
no constante con independencia de él.

Detalles a tener en cuenta:

- las estaciones pueden venir en orden decreciente;
- un billete de una tarifa barata sirve para cualquier viaje más corto, así
  que un viaje de longitud `X ≤ L1` cuesta `C1`, no `C3`;
- la respuesta cabe en 32 bits, pero usa enteros de 64 bits para las sumas.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

Go y Rust mantienen un puntero por tarifa en la estación más temprana aún alcanzable. El coste mínimo no decrece en la línea, por lo que ese predecesor es el más barato para la tarifa. Solo conservan el intervalo consultado. Rust asigna O(K) posiciones y costes para K = b - a + 1; Go reserva arreglos para como máximo 10000 estaciones. Sus búferes de entrada y salida están acotados.

Python optimizado guarda las N posiciones y los costes hasta la estación b en arreglos sin signo de 32 bits. Las coordenadas no superan 10^9 y cada coste de prefijo guardado no supera la respuesta final, también limitada a 10^9. Las sumas candidatas usan enteros ordinarios de Python, por lo que probar una transición cara no desborda los arreglos compactos. Se despliegan explícitamente las tres transiciones de tarifas; cada distancia consecutiva cabe en la tarifa más larga, garantizando un predecesor para ella. El lector usa bloques de 4096 bytes y conserva el token incompleto entre bloques. El tiempo es O(N + I) y el espacio algorítmico O(N), más el bloque y el espacio de trabajo del token; I es el tamaño de entrada. Ambos flujos de salida se vacían antes de terminar el proceso independiente.

Las bases legibles de C++ y Java con tres punteros ya cubren sus lenguajes sin duplicados. Python básico conserva su utilidad didáctica pero supera el umbral de memoria aplicable; la fuente optimizada independiente proporciona la cobertura admisible. Solo las tablas contienen los identificadores actuales y sus mediciones emparejadas. Se aplican los [criterios compartidos](../../../docs/RATING_CRITERIA.md) a cada fuente y compilador exactos.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- **C++**, **Go**, **Python**, **Java**, **Rust**: tres punteros.
- **C++** tiene además la DP cuadrática.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1031_dp.cpp](1031_dp.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.078 s | 284 KB | 11278426 |
| [1031_dp_two_pointers.cpp](1031_dp_two_pointers.cpp) | G++ 13.2 x64 | dp, two_pointers | O(N) | AC | 0.015 s | 280 KB | 11278425 |
| [1031_dp_two_pointers.go](1031_dp_two_pointers.go) | Go 1.14 x64 | dp, two_pointers | O(N) | AC | 0.031 s | 1440 KB | 11278427 |
| [1031_dp_two_pointers.java](1031_dp_two_pointers.java) | Java 1.8 | dp, two_pointers | O(N) | AC | 0.093 s | 668 KB | 11278429 |
| [1031_dp_two_pointers.py](1031_dp_two_pointers.py) | Python 3.12 x64 | dp, two_pointers | O(N) | AC | 0.078 s | 1684 KB | 11278428 |
| [1031_dp_two_pointers.rs](1031_dp_two_pointers.rs) | Rust 1.75 x64 | dp, two_pointers | O(N) | AC | 0.031 s | 516 KB | 11278430 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1031_dp_two_pointers_optimized.go](1031_dp_two_pointers_optimized.go) | Go 1.14 x64 | dp, two_pointers | O(N) | AC | 0.031 s | 884 KB | 11311110 |
| [1031_dp_two_pointers_optimized.rs](1031_dp_two_pointers_optimized.rs) | Rust 1.75 x64 | dp, two_pointers | O(N) | AC | 0.031 s | 276 KB | 11310607 |
| [1031_dp_two_pointers_optimized.py](1031_dp_two_pointers_optimized.py) | Python 3.12 x64 | dp, two_pointers | O(N) | AC | 0.078 s | 1048 KB | 11345894 |
