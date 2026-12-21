# 1741. Descarga mínima de actualizaciones con restricciones de licencia

[Timus 1741](https://acm.timus.ru/problem.aspx?space=1&num=1741) · dificultad 289 · dp

Problema original de Alex Samsonov (preparado por Marina Mukhacheva), del XIV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

Un cliente con licencia de la versión 1 debe llegar a la versión n.
Cada actualización lleva la versión x a la versión y > x y tiene un
tamaño. Una actualización pirata vuelve pirata el cliente para
siempre; una crackeada se instala en cualquier cliente; una con
licencia solo se instala en un cliente que siga teniendo licencia.
Hallar el menor tamaño total de actualizaciones, o indicar que no se
puede llegar a la versión n.

## Entrada

n y m (2 ≤ n ≤ 10⁴, 1 ≤ m ≤ 10⁴) y luego m actualizaciones `x y d s`
(1 ≤ x < y ≤ n, 1 ≤ d ≤ 10⁶), donde s es `Pirated`, `Cracked` o
`Licensed`.

La primera línea contiene n y m. Cada una de las m líneas siguientes describe una actualización. Un solo espacio separa los campos de cada línea. El tamaño d se expresa en megabytes.

## Salida

Si es alcanzable, primera línea Online y segunda el tráfico entero mínimo; de lo contrario una sola línea Offline.

## Evaluación

Tokens exactos ignorando blancos: Online seguido de un único entero decimal, Offline sin número. Importan mayúsculas, escritura entera y cantidad; sin tolerancia flotante ni testigo de camino.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 5
1 4 15 Licensed
1 2 2 Pirated
2 4 1 Licensed
2 3 3 Cracked
3 4 4 Pirated
```

Salida:

```
Online
9
```

### Ejemplo 2

Entrada:

```
4 2
1 2 3 Pirated
2 4 1 Licensed
```

Salida:

```
Offline
```

## Solución

Las actualizaciones solo suben la versión, así que las versiones se
pueden tratar en orden creciente, cada una después de todo lo que lleva
a ella. El estado es la versión junto con si el cliente sigue con
licencia o ya es pirata. Desde cada estado alcanzado, una actualización
pirata lleva al estado pirata de su destino, una crackeada conserva el
estado y una con licencia solo se permite desde el estado con licencia.
La respuesta es el menor de los dos valores de la versión n. `O(n + m)`.

Las bases conservan n+1 contenedores de adyacencia, m actualizaciones y dos costes por versión: espacio auxiliar y tiempo O(n+m). C++/Go/Rust usan registros tipados, Java objetos long[] por arista y contenedores por vértice, Python tuplas, tipos decodificados y listas: igual cota no implica igual sobrecoste. Rust sencillo y Python de lectura completa también tienen O(I+n+m) máximo con I bytes físicos. Un camino tiene a lo sumo n−1 actualizaciones y coste 9999·10⁶=9999000000: costes de 64 bits, peso individual e índices de 32 bits. Python conserva enteros arbitrarios; el centinela infinito no convierte costes finitos a float.

En nuestro primer ejemplo, pirata 1→2, crackeada 2→3 y pirata 3→4 cuestan 2+3+4=9, menos que la licenciada directa de 15. La barata licenciada 2→4 no puede seguir a la piratería. En el segundo, la única ruta contiene esa transición prohibida: Offline.

Trampas:

- el total puede llegar a unos 10¹⁰, más de lo que caben en 32 bits;
- una actualización crackeada deja con licencia a un cliente con
  licencia;
- no importa si la versión n termina con licencia.

Casos guardados y generados se verifican aparte con Dijkstra sobre el grafo expandido versión/licencia, incluida la cadena de 9999 aristas de peso máximo; es validación local, separada de métricas Accepted.

## Soluciones optimizadas

Se procesan las versiones en orden creciente con el coste mínimo de cada estado de licencia. Una actualización pirata siempre lleva al estado pirata. Una actualización modificada conserva el estado. Una actualización con licencia exige una licencia válida. Todas las transiciones avanzan, por lo que los costes son definitivos al procesarlos.

C++, Go y Java usan lectores de bytes con búfer y arreglos planos de aristas para reducir el coste del análisis y las asignaciones por vértice. Python compara campos de bytes sin decodificar y especializa las tres transiciones. El código gana complejidad sin cambiar las cotas asintóticas.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.

## Notas por lenguaje

C++, Go y Java usan arreglos planos de aristas y costes de 64 bits. Python conserva tuplas de adyacencia, lee tokens de bytes y usa dos listas de costes. La entrada añade O(I) bytes en el pico. Las transiciones requieren O(n+m) tiempo y el grafo O(n+m) espacio. Rust conserva la versión básica.

La versión optimizada de Python vacía explícitamente el búfer de salida antes de llamar a `os._exit(0)`. Así se reduce el trabajo al terminar, pero se omiten la limpieza normal y los manejadores de salida. El tiempo refleja todos los cambios juntos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1741_dp.cpp](1741_dp.cpp) | G++ 13.2 x64 | dp | O(n + m) | AC | 0.031 s | 1068 KB | 11308918 |
| [1741_dp.go](1741_dp.go) | Go 1.14 x64 | dp | O(n + m) | AC | 0.046 s | 3284 KB | 11289495 |
| [1741_dp.java](1741_dp.java) | Java 1.8 | dp | O(n + m) | AC | 0.156 s | 5788 KB | 11308919 |
| [1741_dp.py](1741_dp.py) | Python 3.12 x64 | dp | O(n + m) | AC | 0.109 s | 6872 KB | 11308920 |
| [1741_dp.rs](1741_dp.rs) | Rust 1.75 x64 | dp | O(n + m) | AC | 0.015 s | 2164 KB | 11289501 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1741_dp_optimized.cpp](1741_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N+M) | AC | 0.015 s | 196 KB | 11309342 |
| [1741_dp_optimized.java](1741_dp_optimized.java) | Java 1.8 | dp | O(N+M) | AC | 0.093 s | 748 KB | 11309343 |
| [1741_dp_optimized.go](1741_dp_optimized.go) | Go 1.14 x64 | dp | O(n+m) | AC | 0.031 s | 1184 KB | 11325051 |
| [1741_dp_parsing_optimized.py](1741_dp_parsing_optimized.py) | Python 3.12 x64 | dp, parsing | O(n + m) | AC | 0.093 s | 5352 KB | 11328660 |
