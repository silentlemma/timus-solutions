# 1774. El barbero del ejército de magos

[Timus 1774](https://acm.timus.ru/problem.aspx?space=1&num=1774) · dificultad 519 · matching

Problema original de Magaz Asanov, del XV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

n personas necesitan dos afeitados cada una, en dos minutos enteros
distintos de su estancia: la persona i llega en el minuto tᵢ y se queda
sᵢ minutos, así que valen los minutos de tᵢ a tᵢ + sᵢ − 1. En un minuto
se puede afeitar a lo sumo a k personas. Decidir si se puede afeitar a
todos y dar los dos minutos de cada uno.

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

n y k (1 ≤ n, k ≤ 100) y luego tᵢ y sᵢ de cada persona
(0 ≤ tᵢ ≤ 1000, 2 ≤ sᵢ ≤ 1000).

## Salida

`No`, o `Yes` y para cada persona dos minutos pᵢ < qᵢ. Se acepta
cualquier horario válido.

## Evaluación

El checker constructivo confía en la factibilidad esperada/de referencia: con No solo acepta el token exacto único No. Si no, exige Yes exacto y2n tokens de minutos enteros, verifica tᵢ≤pᵢ<qᵢ≤tᵢ+sᵢ−1 en orden y carga≤k por minuto. Acepta cualquier horario válido, no solo el mostrado. Ignora espacio; Python int permite signos/ceros iniciales, pero fallan fracciones, mayúsculas incorrectas, tokens extra/ausentes y horarios inválidos. Sin tolerancia numérica. El checker no prueba No por sí mismo: otro oráculo de asignación en minutos sin comprimir verifica factibilidad de los casos.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 1
2 4
3 2
```

Salida:

```
Yes
2 5
3 4
```

### Ejemplo 2

Entrada:

```
3 1
0 5
0 5
0 5
```

Salida:

```
No
```

## Solución

Es un problema de flujo: cada persona envía 2 afeitados, cada minuto
recibe a lo sumo k, y una persona puede enviar a lo sumo un afeitado a
cada minuto de su estancia. Los minutos entre dos momentos consecutivos
de llegada o salida ven a las mismas personas, así que se agrupan en
bloques: un bloque de L minutos recibe a lo sumo k·L afeitados, y a lo
sumo min(L, 2) de una misma persona. Con a lo sumo 2n − 1 bloques la red
es pequeña, y el algoritmo de Dinic halla el flujo máximo; se puede
afeitar a todos justo cuando vale 2n.

Dentro de un bloque los afeitados se reparten por turno entre sus
minutos, los de cada persona seguidos. Así dos afeitados de una persona
en un bloque caen en minutos distintos, pues L ≥ 2 cuando envía dos
allí, y ningún minuto recibe más de k, ya que el bloque admite a lo sumo
k·L. La red tiene O(n²) aristas y lleva a lo sumo 2n afeitados, cada uno
hallado por un camino en O(n²), así que `O(n³)` en total.

Nuestro primer ejemplo fuerza minutos3/4 para la visita corta, dejando2/5 a la larga con capacidad1. El segundo demanda6 en solo cinco minutos de capacidad uno: No.

Trampas:

- los dos afeitados de una persona deben ir en minutos distintos, algo
  que una simple cuenta por bloque no ve;
- el último minuto válido es tᵢ + sᵢ − 1, no tᵢ + sᵢ;
- el horario no es único, así que el verificador comprueba las ventanas
  y la carga de cada minuto.

Casos pequeños se verifican por búsqueda exhaustiva de pares, todos los actuales por asignación residual independiente por minuto. Python MAIN conservado se compara con esos resultados y se valida cada horario. Todos los fuentes pasan batería completa; se distingue de rendimiento histórico del juez.

La versión didáctica en C++ crea un vértice para cada minuto de 0 a 1999. La fuente envía dos unidades a cada persona. Una arista de capacidad uno conecta a la persona con cada minuto de su estancia, y cada minuto envía como máximo k unidades al sumidero. Un flujo entero de 2n asigna exactamente dos minutos válidos y distintos a cada persona. Las rutas aumentantes se buscan en profundidad y añaden una unidad. Si no queda ninguna, el flujo es máximo. Los minutos elegidos se leen directamente de las aristas saturadas de persona a minuto. Para E=n+2000+Σsᵢ aristas directas, tiempo O(nE), espacio O(E).

## Soluciones optimizadas

C++/Go/Java/Rust mantienen Dinic comprimido y recuperación cíclica. Como mucho2n extremos distintos, B≤2n−1 bloques y n+B+2≤301 vértices. Aristas persona/bloque≤nB, directas nB+n+B; con inversas y dos centinelas2(nB+n+B+1)≤40400: índices y niveles caben en16bits. C++/Go/Rust usan registros de tres campos unsigned16; Java arrays char paralelos. Se limita capacidad al sumidero a min(kL,2n) antes de estrechar tipo: solución completa necesita≤2n≤200. Actualizaciones preservan total de cada par residual, también inversas≤200.

Contar aristas antes de reservar, sustituir listas por heads/next y reutilizar BFS/niveles/cursores. Tabla2001extremos recorre0..2000 en vez de ordenar/mapas. Recuperar desde capacidades inversas con temporal de dos elementos (Java asigna ese pequeño array por persona), sin enlaces por arista. Cada persona recibe≤min(L,2) posiciones cíclicas consecutivas distintas; total≤kL garantiza por minuto≤ceil(total/L)≤k. Ordenar la pareja.

Cada aumento exitoso envía al menos una unidad entera, total≤2n. Cursores recorren O(E) por fase, rutas exitosas cuestan O(V), hay≤2n fases útiles: O(nE+nV)=O(n³), grafo O(n²), recursión/BFS O(n). Más ajustado que Dinic genérico O(V²E); escanear extremos suma2001pasos fijos. Se conservan bases; Python usa el mismo modelo comprimido.

## Notas por lenguaje

Bases comprimidas usan O(n²) para grafo/enlaces de recuperación. Python/Rust retienen I bytes físicos; Python además tokens/enteros: añadir O(I). Rust compacto también guarda I; Go/Java compactos entrada4096bytes. Go/Java/Rust construyen salida O(n) con reserva inicial1200, ampliable y no límite duro; C++ imprime directamente. El didáctico1774_flow.cpp usa2000vértices minuto,E=n+2000+Σsᵢ aristas directas y DFS unitario: O(nE) tiempo/O(E) memoria, leyendo saturadas por minuto creciente.

[Criterios comunes](../../RATING_CRITERIA.md): top10 O top15%, solo tiempo bajo1024KB;1–10pares exactos sustituyen puestos por referencia escasa con mayor límite temporal relativo/de un tick, excluyendo tiempos ajenos menores0.015s. Caché C++26:base comprimida560KB tiempo1/27 pasa,por minuto3584KB tiempo1/27 memoria4/27 pasa. Java9exactos,tercero#6545434(0.109s/11172KB),límites0.12535s/12847.80KB:base0.14s falla tiempo,compacto histórico0.093s/572KB pasa solo tiempo. CPython tiene UN exacto#10760980(0.234s/12768KB),no ambosPython/PyPy:límites0.26910s/14683.20KB,base intacta0.078s/3972KB pasa AMBAS. No duplicar Python.

Go/Rust no tienen resultados ajenos ni ampliando al lenguaje; muestra vacía/estrella histórica no prueba puesto. Se retienen sin aplicar las revisiones cualitativas compactas: cuatro fuentes añaden comentarios ingleses de límites16bits, candidatos y referencia C++ compacta requieren nuevo Accepted exacto. IDs/tiempo/memoria de tablas siguen siendo mediciones históricas de bytes previos. Seis simples intactos mantienen su evidencia. Revisiones solo de comentarios pasan controles locales y esperan próxima tanda grande; no se atribuyen métricas antiguas a hashes nuevos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1774_matching.cpp](1774_matching.cpp) | G++ 13.2 x64 | matching | O(n^3) | AC | 0.015 s | 560 KB | 11328295 |
| [1774_matching.go](1774_matching.go) | Go 1.14 x64 | matching | O(n^3) | AC | 0.031 s | 3476 KB | 11289701 |
| [1774_matching.java](1774_matching.java) | Java 1.8 | matching | O(n^3) | AC | 0.14 s | 3552 KB | 11328296 |
| [1774_matching.py](1774_matching.py) | Python 3.12 x64 | matching | O(n^3) | AC | 0.078 s | 3972 KB | 11328297 |
| [1774_matching.rs](1774_matching.rs) | Rust 1.75 x64 | matching | O(n^3) | AC | 0.046 s | 960 KB | 11328298 |
| [1774_flow.cpp](1774_flow.cpp) | G++ 13.2 x64 | flow | O(nE) | AC | 0.015 s | 3584 KB | 11315880 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1774_matching_optimized.cpp](1774_matching_optimized.cpp) | G++ 13.2 x64 | matching | O(n³) | AC | 0.015 s | 308 KB | 11333931 |
| [1774_matching_optimized.go](1774_matching_optimized.go) \* | Go 1.14 x64 | matching | O(n³) | AC | 0.031 s | 1016 KB | 11333391 |
| [1774_matching_optimized.java](1774_matching_optimized.java) | Java 1.8 | matching | O(n³) | AC | 0.109 s | 580 KB | 11334011 |
| [1774_matching_optimized.rs](1774_matching_optimized.rs) \* | Rust 1.75 x64 | matching | O(n³) | AC | 0.031 s | 304 KB | 11334012 |

\* Se conservan marcas históricas de Go/Rust compactos mientras falta Accepted exacto nuevo; sin rivales no hay puesto numérico demostrado.
