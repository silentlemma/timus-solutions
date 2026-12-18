# 1741. Monstruo de la comunicación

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

Las bases conservan n+1 contenedores de adyacencia, m actualizaciones y dos costes por versión: espacio auxiliar y tiempo O(n+m). C++/Go/Rust usan registros tipados, Java objetos long[] por arista y contenedores por vértice, Python tuplas, tipos decodificados y listas: igual cota no implica igual sobrecoste. Rust sencillo y Python de lectura completa también tienen O(I+n+m) máximo con I bytes físicos; Python compacto de arrays procesa líneas. Un camino tiene a lo sumo n−1 actualizaciones y coste 9999·10⁶=9999000000: costes de 64 bits, peso individual e índices de 32 bits. Python conserva enteros arbitrarios; el centinela infinito no convierte costes finitos a float.

C++/Java compactos y Python de arrays usan head/to/link/weight/kind planos y dos arrays de costes: siguen O(n+m), con menos objetos. Go también aplana aristas, índices int32 y pesos int64, pero mantiene su bucle sobre dos estados, a diferencia de las otras tres versiones. La nueva parsing Python retiene tuplas de adyacencia y el máximo de tokens de lectura completa; aplana solo las dos listas DP y guarda tipos como bytes, distinta del compacto de arrays. Búferes fijos y gastos de runtime/asignador se cuentan aparte. Un tick no prueba aceleración fiable. Se conservan las versiones sencillas y distintas.

En nuestro primer ejemplo, pirata 1→2, crackeada 2→3 y pirata 3→4 cuestan 2+3+4=9, menos que la licenciada directa de 15. La barata licenciada 2→4 no puede seguir a la piratería. En el segundo, la única ruta contiene esa transición prohibida: Offline.

Trampas:

- el total puede llegar a unos 10¹⁰, más de lo que caben en 32 bits;
- una actualización crackeada deja con licencia a un cliente con
  licencia;
- no importa si la versión n termina con licencia.

Casos guardados y generados se verifican aparte con Dijkstra sobre el grafo expandido versión/licencia, incluida la cadena de 9999 aristas de peso máximo; es validación local, separada de métricas Accepted.

## Soluciones optimizadas

`1741_dp_optimized.go`. Conserva la DP DAG de dos estados: cero aún licenciado, uno pirata. Procesa versiones crecientes porque toda actualización va a una mayor; P entra en uno, C conserva y L no está disponible desde uno. Guarda aristas en arreglos planos enlazados: extremos/enlaces int32, tipo byte y peso int64, en lugar de listas anidadas de estructuras con relleno. Mantiene costes int64: un camino puede superar 32 bits. La primera letra distingue las tres palabras indicadas y se consume cada token completo. Tiempo y espacio O(n+m), incluida inicialización. os.Stdin.Read/os.Stdout.Write portables y conversión entera directa usan búferes fijos de entrada y salida de 4096 bytes. Se atienden escrituras parciales antes de reutilizar el búfer de salida. Se conserva la fuente sencilla original con Accepted.

Frente a `1741_dp.go`: tiempo 0.046 s → 0.031 s; memoria 3284 KB → 1 184 KB.

Para C++, Java y Python compacto de arrays: Se mantiene la DP del DAG de versiones crecientes con estados de licencia limpia y pirateada. Arreglos planos reemplazan contenedores por vértice y objetos de arista. Una actualización pirata lleva el mínimo de ambos estados solo al pirata; una crackeada mantiene cada estado y una licenciada solo acepta el limpio. Se distingue el tipo una vez por actualización. Los costes usan 64 bits, con índices compactos. No se necesitan cola de prioridad ni Dijkstra.

- `1741_dp_optimized.cpp`: 0.015 s / 196 KB; base `1741_dp.cpp`: 0.031 s / 1068 KB; cambio respecto a la base: tiempo -51.6%, memoria -81.6%.
- `1741_dp_optimized.java`: 0.093 s / 748 KB; base `1741_dp.java`: 0.156 s / 5788 KB; cambio respecto a la base: tiempo -40.4%, memoria -87.1%.
- `1741_dp_optimized.py`: 0.109 s / 972 KB; base `1741_dp.py`: 0.109 s / 6872 KB; cambio respecto a la base: tiempo -0.0%, memoria -85.9%.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1741_dp_parsing_optimized.py`. Se aplanan los dos estados de programación dinámica y se guardan los tipos de carácter en bytes. Las dos transiciones explícitas sustituyen el bucle interior sin cambiar la recurrencia. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328660 (Python 3.12 x64): **0.093 s / 5352 KB**. Comparación archivada: `1741_dp.py` (Python 3.12 x64) — 0.109 s / 6872 KB (#11308920).

## Notas por lenguaje

Todas las familias usan los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15%, solo tiempo bajo 1024 KB y referencia escasa en lugar de puestos con 1–10 rivales exactos. Se excluyen tiempos ajenos menores de 0.015 s; se toma el mayor límite relativo o de un tick. No hay primer puesto obligatorio ni admisión por mejora de 30%; las parejas anteriores siguen como observaciones históricas.

En caché C++ tiene 56 rivales actuales: base falla tiempo 26/57 y memoria 13/57; compacto de 196 KB pasa solo tiempo 1/57. Java tiene 19: base pasa top 10 por tiempo 6/20 y memoria 5/20; compacto de 748 KB pasa tiempo 1/20. Go carece de rivales actuales, pero al ampliar a la familia hay dos Go 1.3: base pasa tiempo 1/3 y memoria 2/3, compacto ambos 1/3. Es un pase numérico, no admisión cualitativa sin rivales.

CPython tiene seis rivales exactos, no las diez entradas actuales Python/PyPy. Tercero #11147770 (0.093 s/6632 KB) da límites 0.109 s/7626.80 KB. Base 0.109 s/6872 KB y parsing 0.093 s/5352 KB pasan ambos; compacto de arrays 0.109 s/972 KB pasa solo tiempo. Rust tiene un rival exacto Rust 1.75, #11239456 (0.031 s/2568 KB), límites 0.046 s/2953.20 KB: sencillo 0.015 s/2164 KB pasa ambos y cubre Rust sin copia. Bytes fuente, IDs Accepted y parejas tiempo/memoria no cambian; no hace falta reenviar.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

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
| [1741_dp_optimized.py](1741_dp_optimized.py) | Python 3.12 x64 | dp | O(N+M) | AC | 0.109 s | 972 KB | 11309341 |
| [1741_dp_optimized.go](1741_dp_optimized.go) | Go 1.14 x64 | dp | O(n+m) | AC | 0.031 s | 1184 KB | 11325051 |
| [1741_dp_parsing_optimized.py](1741_dp_parsing_optimized.py) | Python 3.12 x64 | dp, parsing | O(n + m) | AC | 0.093 s | 5352 KB | 11328660 |
