# 2109. Ancestro común de un tramo de vértices consecutivos

[Timus 2109](https://acm.timus.ru/problem.aspx?space=1&num=2109) · dificultad 533 · trees, dp

Problema original de Vladimir Leskov, del Campeonato Juvenil de la UrFU 2016.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un árbol de n vértices tiene raíz en el vértice 1. Una ruta [L, R] va de
L a L + 1, luego a L + 2 y así hasta R, siempre por caminos del árbol.
Para cada una de las q rutas, imprimir el vértice visitado más cercano a
la raíz. Los límites son 4 segundos y 300 MB.

## Entrada

Primera línea entero n,1 ≤ n ≤ 200000. Vértices 1..n,raíz 1. Siguientes n-1 líneas extremos u,v con 1 ≤ u,v ≤ n,u≠v,árbol no dirigido y camino único. Luego entero q,0 ≤ q ≤ 1000000,y q líneas L,R con 1 ≤ L ≤ R ≤ n. Respuestas en ORDEN ORIGINAL;con q=0 no hay líneas de respuesta.

## Salida

La respuesta de cada ruta, una por línea.

## Evaluación

Comparación local exacta: run_tests.same compara textos COMPLETOS tras rstrip(). Solo ignora blanco al final de toda salida. Espacios iniciales/interiores,orden incorrecto,líneas faltantes o respuestas extra importan. q IDs enteros uno por línea;q=0 salida vacía(solo blanco final se ignora). Sin tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
9
1 8
8 2
2 6
6 4
2 5
1 3
3 9
9 7
3
4 6
2 3
6 7
```

Salida:

```
2
1
1
```

### Ejemplo 2

Entrada:

```
10
1 2
2 3
2 4
1 5
5 6
6 7
5 8
8 9
8 10
3
3 6
6 9
7 10
```

Salida:

```
1
5
5
```

## Solución

La ruta recorre exactamente el subárbol mínimo que une L, L + 1, …, R, y
el vértice de ese subárbol más cercano a la raíz es el ancestro común
más bajo de todo el tramo. Ese ancestro es el menos profundo de los
ancestros por pares LCA(i, i + 1) con L ≤ i < R: todos ellos están en
su subárbol, y el camino entre dos vértices de ramas hijas distintas
tiene que pasar por él.

Así que c(i) = LCA(i, i + 1) se calcula una vez para todo i, fuera de
línea, con el método de Tarjan: en una búsqueda en profundidad un vértice
terminado se une a su padre, y al entrar en el vértice v el
representante de un vecino ya visitado i ± 1 es su ancestro común. Entre
los ancestros de un vértice el menos profundo tiene el menor número en
preorden, así que se guarda ese número para c(i) y cada ruta se responde
con una consulta de mínimo en rango sobre una tabla dispersa, en O(1).
L = R se responde con el propio L.

La búsqueda es iterativa, porque el árbol puede ser un camino de 2 · 10⁵
vértices. El tiempo total es O(n log n + q).

Primer ejemplo propio:4→5→6 queda bajo 2;2→3 y 6→7 pasan raíz 1:2,1,1. Segundo:3..6 pasa raíz;6..9 y 7..10 unen dos ramas bajo 5,dan 5 aunque 5 esté fuera de esos intervalos numéricos.

Sea H=1+floor(log 2(n)),I bytes de entrada,Z bytes de salida. Tablas dispersas:O(I+Z+n*H+q)tiempo y O(n*H)grafo/DFS/RMQ,incluye n=1/q=0. Bases C++/Java y rápidos Go/Python consultas/salida acotada en flujo:espacio O(n*H),independiente de q. Go/Rust sencillos conservan entrada completa:O(I+n*H). Python sencillo conserva tokens split mediante map perezoso, q referencias de salida y texto unido:O(I+n*H+q+Z),O(n*H+q)con tokens canónicos acotados. C++ didáctico de segmentos:O(I+Z+(n+q)*H)tiempo/O(n*H)espacio. q=0 omite DFS/RMQ en bases C++/Python y ambos rápidos;Go/Java/Rust sencillos aún preprocesan,mismo límite superior. Ninguno recorre árbol recursivamente.

La versión didáctica en C++ calcula profundidades y padres con un recorrido en anchura. Construye una tabla de ancestros a distancias 1, 2, 4 y sucesivas potencias de dos. Para hallar LCA(i, i + 1), eleva primero el vértice más profundo hasta igualar las profundidades. Si coinciden, ese vértice es el LCA. Si quedan separados, se elevan ambos con los saltos más largos que los mantienen distintos y se toma su padre. Un árbol de segmentos guarda los LCA de pares consecutivos y devuelve el de menor profundidad. La consulta [L, R] abarca los pares que empiezan de L a R − 1. Si L = R, responde L. El tiempo es O((n + q) log(n + 1)) y el espacio es O(n log(n + 1)).

## Soluciones optimizadas

Go y CPython conservan Tarjan/DSU iterativo para LCA de IDs consecutivos y sparse table de posiciones de preorden. Al salir, un subárbol apunta al ancestro activo más cercano; consultar al vecino numérico ya visto da su LCA. Sea a el ancestro común más bajo de las ciudades de [L, R]. Si L < R y a está en el intervalo, un par consecutivo lo contiene. Si a queda fuera, algún par consecutivo pasa de un subárbol hijo de a a otro. En ambos casos ese par tiene LCA a. Todos los LCA de pares consecutivos están en el subárbol de a, así que a tiene el menor preorden. Las nuevas versiones usan arreglos de 32 bits para el grafo, los padres, los representantes, el preorden y la tabla de mínimos. Una pila de enteros con signo registra las entradas y salidas. El preorden cero indica que el vértice aún está por visitar. La tabla usa índices desde cero. El grafo y los datos temporales del DFS quedan fuera de alcance antes de construirla. Las consultas y respuestas se procesan por bloques. Si L = R se devuelve L. Si q = 0 se omiten el DFS y la tabla. Go calcula el nivel con bits.Len. Python divide bloques de 65 536 bytes, conserva el número incompleto y escribe cada 8192 respuestas. Su tabla usa arreglos de enteros sin signo. Los índices de aristas llegan a 399 998 y los valores absolutos de los eventos a 200 000. Tiempo O(n log n + q), memoria O(n log n). Las bases de C++, Java y Rust también cubren las versiones rápidas.

El envío aceptado en Python 3.12 x64 tarda 2.984 s frente a 2.875 s de la base y usa 19 348 KB frente a 222288 KB.

[Criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% ordinario,empates comparten puesto/porcentaje redondea arriba.1–10 rivales del compilador EXACTO SUSTITUYEN puestos por referencia 1/2/3,margen 15% y mínimo un tic. Nuestra memoria<1024 KB exime memoria;si no,ambas;todas filas aquí≥1024 KB,AMBAS. Excluir autor propio y tiempos externos bajo 0.015 s ANTES de cohorte;elevar solo nuestros menores. Sin primer puesto separado,mejora 30% ni corteID/fecha. Bases significativas/pares conservados,incluso variantes distintas más lentas.

Cobertura:C++ sparse base tiempo 8/50,memoria 2/50 pasa AMBAS top 10;didáctico segmentos 16/50,3/50 falla tiempo pero se conserva. Java EXACTOS 1.8 tiene 8 rivales:TERCERO#7213549 a 2.230 s/112172 KB da topes 2.5645 s/128997.80 KB;propio 0.437 s/17600 KB pasa AMBAS por sustitución,no ranking ordinario. Rust EXACTO 1.75 tiene 1 rival:#11117463 a 1.593 s/73292 KB fija 1.83195 s/84285.80 KB;propio 0.359 s/77192 KB pasa AMBAS,se quita vieja estrella simple. Go/Python CERO rivales incluso todas versiones:rangos numéricos DESCONOCIDOS. Revisiones individuales ligadas a fuente cubren Go rápido y Python SIMPLE frente a C++ sparse Accepted intacto. Marcas previas Go/Python optimizados indican desconocido,no fallo medido;otra Python no hereda aprobación base.Sin copias idénticas para bases admitidas.

## Notas por lenguaje

Base C++ usa entrada/salida 65536 bytes.Java BufferedInputStream más otro buffer 65536 y BufferedOutputStream.Go/Rust sencillos guardan entrada;Python base también cachea cadenas de respuesta por preorden,acumula referencias y une salida. Go rápido:uint 32 grafo/tabla,int 32 eventos,entrada/salida 65536,bits.Len.Python rápido:array("I")/array("i"),bloques 65536 con token incompleto,lotes 8192 respuestas;token canónico≤7 dígitos/respuesta≤6 más salto.Anchos se comprueban en runtime fijado.Temporales grafo/DFS salen de prepare antes de RMQ:vida lógica,no promesa de momento Go GC.n=200000 da 3337857 entradas dispersas/13351428 bytes a 4 cada una.Índices aristas≤399998/eventos absolutos≤200000/posiciones RMQ≤199999 (marcas desde1≤200000) caben 32 bits;salida≤7000000 bytes.Flujos válidos admiten EOF tras último número/bloques parciales.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2109_trees_dp.cpp](2109_trees_dp.cpp) | G++ 13.2 x64 | trees, dp | O(I+Z+n*H+q) time; O(n*H) space | AC | 0.406 s | 26432 KB | 11294864 |
| [2109_trees_dp.go](2109_trees_dp.go) | Go 1.14 x64 | trees, dp | O(I+Z+n*H+q) time; O(I+n*H) space | AC | 0.296 s | 98064 KB | 11294866 |
| [2109_trees_dp.java](2109_trees_dp.java) | Java 1.8 | trees, dp | O(I+Z+n*H+q) time; O(n*H) space | AC | 0.437 s | 17600 KB | 11328341 |
| [2109_trees_dp.py](2109_trees_dp.py) | Python 3.12 x64 | trees, dp | O(I+Z+n*H+q) time; O(I+n*H+q+Z) space | AC | 2.875 s | 222288 KB | 11294869 |
| [2109_trees_dp.rs](2109_trees_dp.rs) | Rust 1.75 x64 | trees, dp | O(I+Z+n*H+q) time; O(I+n*H) space | AC | 0.359 s | 77192 KB | 11294872 |
| [2109_trees_segment_tree.cpp](2109_trees_segment_tree.cpp) | G++ 13.2 x64 | trees, segment_tree | O(I+Z+(n+q)*H) time; O(n*H) space | AC | 0.953 s | 29604 KB | 11315899 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2109_trees_dp_optimized.go](2109_trees_dp_optimized.go) \* | Go 1.14 x64 | trees, dp | O(I+Z+n*H+q) time; O(n*H) space | AC | 0.25 s | 21888 KB | 11315683 |
| [2109_trees_dp_optimized.py](2109_trees_dp_optimized.py) \* | Python 3.12 x64 | trees, dp | O(I+Z+n*H+q) time; O(n*H) space | AC | 2.984 s | 19348 KB | 11315684 |

\* Go/Python sin rivales elegibles:rangos numéricos desconocidos.Marcadores previos optimizados conservados;aprobaciones cualitativas individuales cubren Go rápido y Python sencillo,no fallo medido.
