# 1424. Microbús

[Timus 1424](https://acm.timus.ru/problem.aspx?space=1&num=1424) · dificultad 697 · greedy

Problema original de Dmitry Kovalioff, Ilya Grebnov y Nikita Rybak (idea de Sergey Sofronov), de Timus Top Coders: First Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un microbús de M plazas (M ≤ 1000) hace un viaje de la parada 1 a la N
(N ≤ 100 000). K personas (K ≤ 50 000) quieren viajar, la persona i de
la parada S[i] a la F[i], y cada una paga P sea cual sea la distancia.
El conductor puede rechazar a cualquiera. Hay que imprimir el mayor
beneficio y los números de las personas a llevar, en cualquier orden;
vale cualquier conjunto óptimo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primera línea: N (2≤N≤100000), M (1≤M≤1000), K (0≤K≤50000), P (1≤P≤10000). Siguen K líneas S[i],F[i] con 1≤S[i]<F[i]≤N; los identificadores son 1..K en orden de entrada.

## Salida

El beneficio y luego las personas a llevar.

## Comprobación

El verificador semántico exige beneficio máximo igual a la referencia y luego identificadores distintos en 1..K. La cantidad por P debe igualar el beneficio y los viajes semiabiertos [S,F) nunca deben ocupar más de M plazas en ningún segmento. Acepta cualquier conjunto óptimo y orden de identificadores; ignora diferencias de espacios.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 2 6 9
1 4
2 6
1 5
2 3
4 6
3 6
```

Salida:

```
36
1 5 6 4
```

## Solución

Todos pagan lo mismo, así que hay que llevar a tantas personas como sea
posible con como mucho M a bordo a la vez; una plaza que queda libre en
una parada puede ocuparse en esa misma parada. Se recorren las paradas
en orden. En cada parada bajan aquellos cuyo viaje termina allí, suben
todos los que esperan, y mientras haya más de M a bordo se rechaza al
que va más lejos, como si nunca se le hubiera llevado.

Rechazar al que va más lejos es seguro: entre los que van a bordo tras
una parada, cualquier plan óptimo debe dejar fuera al menos tantos como
el exceso, y cambiar un viaje largo conservado por el corto que se
rechazó nunca llena más una parada posterior, porque el viaje corto
termina antes. Un montículo de máximos por parada final encuentra al
que va más lejos, y unos contadores de viajeros por parada final
mantienen el número a bordo. `O(N + K log K)`.

Detalles a tener en cuenta:

- los viajes son semiabiertos: quien baja en una parada libera la plaza
  para quien sube allí (prueba 05);
- sin ninguna persona la respuesta es 0 y una lista vacía (prueba 02);
- varias personas pueden querer exactamente el mismo viaje (pruebas 04,
  gen3).

## Soluciones optimizadas

C++ plano asigna plazas vorazmente por destino creciente. upper_bound encuentra la plaza libre más reciente; aceptar una petición borra su destino anterior con memmove y añade el nuevo máximo al final. Peor tiempo O(N+M+KM), espacio O(N+M+K) más búferes fijos. Los pares Accepted registrados son #11326980: 0.015 s / 920 KB, y multiset conservado #11317526: 0.078 s / 1032 KB. Esas ejecuciones no aíslan una ganancia causada por desplazamientos contiguos. El árbol inserta M destinos iniciales, por lo que su cota completa es O(N+(M+K) log(M+1)), incluida inicialización y M=1.

Accepted del fuente exacto #11326980: 0.015 s / 920 KB. Comparación G++ 13.2 guardada el 2026-11-20: tiempo 1/43, memoria 3/43.

Se procesan los viajes por destino creciente. Se asigna el asiento que se liberó más tarde entre los que ya están libres al subir el pasajero.

Los viajes se agrupan por parada de origen en arreglos compactos. Cada clave del montículo contiene el destino y el número del pasajero para poder descartar el viaje más lejano.

**Envíos de las versiones optimizadas en Timus**

`1424_sorting_greedy_optimized.cpp` (G++ 13.2 x64) №11326980 · `1424_sorting_greedy.cpp` (G++ 13.2 x64) №11317526 · `1424_greedy_optimized.go` (Go 1.14 x64) №11317540 · `1424_greedy_optimized.java` (Java 1.8) №11317543 · `1424_greedy_optimized.py` (Python 3.12 x64) №11317528 · `1424_greedy_optimized.rs` (Rust 1.75 x64) №11317532.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322134 · Go 1.14 x64 №11322135 · Java 1.8 №11322136 · Python 3.12 x64 №11322137 · Rust 1.75 x64 №11322139.

## Notas por lenguaje

El barrido sencillo por inicio guarda grupos de embarque, contadores de salida, marcas y un montículo que puede conservar viajes terminados: espacio auxiliar O(N+K), no sólo O(M). Lectura/salida completas retienen además sus bytes. Java sencilla usa StreamTokenizer, listas de identificadores empaquetados como objetos y PriorityQueue<Integer>; optimizada usa lectura de bytes, arreglos char de cabezas/enlaces/contadores y claves Long empaquetadas. Go/Rust/Python optimizados usan análogamente campos compactos de 16 bits, destinos de 32 bits y claves destino/identificador en vez de listas anidadas por parada. Python usa array/bytearray y lotes acotados; Rust BufRead/BufWriter. El tiempo del montículo sigue siendo O(N+K log(K+1)).

Las alternativas C++ agrupan por destino y conservan O(N+K+M) viajes/plazas. Las M inserciones iniciales multiset cuestan O(M log(M+1)); el arreglo inicializa M ceros en O(M). Ambas permiten liberar y reutilizar plaza en la misma parada; sus medidas originales son observaciones, no un experimento causal.

Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB. C++ plano cumple tiempo 1/43; multiset tiempo 26/43 incumple y conserva asterisco. Go/Java/Python optimizados cumplen límites exactos respectivos 0.91540 s / 7875.20 KB, 0.25070 s / 11366.60 KB, 0.30475 s / 14103.60 KB. Ambas versiones Rust cumplen 0.078 s / 10722.60 KB. Bases anteriores y pares de medidas conservados.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1424_greedy.cpp](1424_greedy.cpp) | G++ 13.2 x64 | greedy | O(N + K log K) | AC | 0.078 s | 4772 KB | 11322134 |
| [1424_greedy.go](1424_greedy.go) | Go 1.14 x64 | greedy | O(N + K log K) | AC | 0.109 s | 12396 KB | 11322135 |
| [1424_greedy.java](1424_greedy.java) | Java 1.8 | greedy | O(N + K log K) | AC | 0.218 s | 13936 KB | 11322136 |
| [1424_greedy.py](1424_greedy.py) | Python 3.12 x64 | greedy | O(N + K log K) | AC | 0.203 s | 30052 KB | 11322137 |
| [1424_greedy.rs](1424_greedy.rs) | Rust 1.75 x64 | greedy | O(N + K log K) | AC | 0.046 s | 10368 KB | 11322139 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1424_sorting_greedy_optimized.cpp](1424_sorting_greedy_optimized.cpp) | G++ 13.2 x64 | sorting, greedy | O(N+M+KM) time; O(N+M+K) space | AC | 0.015 s | 920 KB | 11326980 |
| [1424_sorting_greedy.cpp](1424_sorting_greedy.cpp) \* | G++ 13.2 x64 | sorting, greedy | O(N + (M+K) log(M+1)) | AC | 0.078 s | 1032 KB | 11317526 |
| [1424_greedy_optimized.py](1424_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N + K log K) | AC | 0.203 s | 3804 KB | 11317528 |
| [1424_greedy_optimized.rs](1424_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N + K log K) | AC | 0.046 s | 1752 KB | 11317532 |
| [1424_greedy_optimized.go](1424_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N + K log K) | AC | 0.031 s | 3916 KB | 11317540 |
| [1424_greedy_optimized.java](1424_greedy_optimized.java) | Java 1.8 | greedy | O(N + K log K) | AC | 0.14 s | 4604 KB | 11317543 |

\* Las soluciones marcadas aún pueden mejorar en la clasificación objetivo.
