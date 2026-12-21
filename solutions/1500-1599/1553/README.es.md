# 1553. Cuevas y túneles

[Timus 1553](https://acm.timus.ru/problem.aspx?space=1&num=1553) · dificultad 282 · trees

Problema original del Novosibirsk SU Contest en el campus de Petrozavodsk, septiembre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

N ≤ 100000 cuevas forman un árbol. Cada cueva tiene un nivel de
radiación, 0 al principio. Hay que responder Q ≤ 100000 consultas:
«I U V» sube el nivel de la cueva U en V ≤ 10000, y «G U V» pregunta el
nivel más alto en el camino de U a V.

Límite de tiempo: 3 segundos. Límite de memoria: 64 MB.

## Entrada

Primero 1 ≤ N ≤ 100000; siguen N−1 pares de extremos a,b en1…N que forman un árbol. Luego Q, como máximo100000, y Q líneas. I U V suma0 ≤ V ≤10000 al vértice1 ≤ U ≤ N. G U V consulta el máximo del camino inclusivo entre1 ≤ U,V ≤ N. Niveles inicialmente cero; las consultas se procesan en orden. Sin consultas G la salida es vacía.

## Salida

La respuesta a cada consulta G, una por línea.

## Evaluación

Las pruebas normalizan los saltos de línea y quitan los espacios en blanco finales antes de comparar la salida completa. Emita los enteros pedidos en orden, uno por línea. Blancos iniciales, cambios de espaciado interno y tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
1 2
1 3
3 4
3 5
9
G 2 4
I 3 9
G 2 4
I 2 12
G 4 5
G 2 5
I 3 0
G 3 3
G 1 1
```

Salida:

```
0
9
9
12
9
0
```

## Solución

Descomposición en caminos pesados: se enraíza el árbol en la cueva 1 y
cada cueva continúa su cadena por el hijo con el subárbol más grande.
Cualquier camino de una cueva hacia la raíz cruza como mucho ⌊log₂ N⌋ + 1
cadenas, porque al bajar por cada arista ligera el tamaño del subárbol
se reduce al menos a la mitad. Las cadenas se colocan una tras otra, de modo que cada una
ocupa posiciones consecutivas, y se mantiene un árbol de segmentos de
máximos sobre las posiciones.

Un aumento cambia una hoja y los máximos sobre ella. Una consulta de
camino sube desde el extremo cuya cabeza de cadena es más profunda,
tomando el máximo en ese tramo de la cadena, hasta que los dos extremos
comparten cadena, y termina con el tramo entre ellos. El árbol se
construye sin recursión, a partir de un orden de búsqueda en anchura,
porque un camino de 100000 cuevas desbordaría una búsqueda recursiva.
`O((N + Q) log² N)`.

Detalles a tener en cuenta:

- una consulta de una cueva a sí misma es el nivel de esa cueva
  (pruebas 01, 02, 03);
- se permiten aumentos de 0 (prueba 04);
- el nivel no supera 10⁹ (10⁵ aumentos de 10⁴) y cabe en 32 bits
  con signo; las bases compiladas conservan 64 bits, las variantes
  compactas usan 32 bits y la base Python usa enteros de Python;
- un camino puede dividirse en dos cadenas si la cueva 1 es interior:
  gen2 tiene cadenas de 52487 y 47513 cuevas, en vez de una de 100000 cuevas.

## Soluciones optimizadas

Se conservan la descomposición en cadenas pesadas y el árbol de segmentos iterativo. Los arreglos planos evitan reservar memoria por vértice. Como los valores solo aumentan, se puede detener la propagación al encontrar un máximo sin cambios. Índices y niveles caben en 32 bits con signo. La preparación usa O(N) tiempo y espacio, una actualización O(log N) y una consulta O(log² N).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.

## Notas por lenguaje

Las versiones optimizadas de C++, Java y Python detienen la propagación en el primer máximo que no cambia. Go optimizado actualiza los ancestros hasta la raíz. Python agrupa las salidas. Go almacena enlaces y niveles en int32. Java reutiliza arreglos del recorrido al numerar las cadenas. Rust conserva la versión básica.

El espacio O(N) corresponde a las estructuras del árbol. Sean B el tamaño de la entrada en bytes y R el número de consultas de máximo en un camino. Python básico conserva los elementos de la entrada y las respuestas. Rust guarda la cadena de entrada y la salida. Ambos usan O(N + B + R) de espacio en total. Java básico acumula las respuestas y usa O(N + R). Las versiones optimizadas de Java y Python escriben lotes acotados. Python lee línea a línea y usa O(N + L) de espacio, donde L es la longitud de la línea más larga.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1553_trees.cpp](1553_trees.cpp) | G++ 13.2 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.390 s | 9584 KB | 11287607 |
| [1553_trees.go](1553_trees.go) | Go 1.14 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.203 s | 19108 KB | 11287610 |
| [1553_trees.java](1553_trees.java) | Java 1.8 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.203 s | 10684 KB | 11287615 |
| [1553_trees.py](1553_trees.py) | Python 3.12 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 2.140 s | 60768 KB | 11287612 |
| [1553_trees.rs](1553_trees.rs) | Rust 1.75 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.140 s | 19664 KB | 11287616 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1553_trees_optimized.cpp](1553_trees_optimized.cpp) | G++ 13.2 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.046 s | 5200 KB | 11309316 |
| [1553_trees_optimized.java](1553_trees_optimized.java) | Java 1.8 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.187 s | 6968 KB | 11309559 |
| [1553_trees_optimized.py](1553_trees_optimized.py) | Python 3.12 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 1.703 s | 5432 KB | 11309314 |
| [1553_trees_optimized.go](1553_trees_optimized.go) | Go 1.14 x64 | trees | O(N) prep; O(log N) update; O(log² N) query | AC | 0.062 s | 6132 KB | 11328277 |
