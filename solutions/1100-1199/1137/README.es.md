# 1137. Unir rutas de autobús circulares en una sola ruta por todos los tramos

[Timus 1137](https://acm.timus.ru/problem.aspx?space=1&num=1137) · dificultad 317 · graphs

Problema original del cuarto de final de la región central de Rusia, Rybinsk, 17–18 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una ciudad tiene `n ≤ 100` rutas de autobús circulares, cada una una
secuencia cerrada de hasta 200 paradas con números de 1 a 1000; dos rutas
no comparten ningún tramo de calle, y desde cualquier parada se puede
llegar a cualquier otra. Construye una sola ruta circular que recorra
cada tramo antiguo exactamente una vez, en su sentido antiguo, sin usar
otros tramos. Imprime `0` si es imposible.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Enteros 1<=n<=100 y, para cada ruta, 2<=m<=200. Cada una de las n
líneas da m y m+1 IDs enteros de paradas en [1,1000], con último
igual al primero. E=Σm<=20000 segmentos.

## Salida

El número de paradas `k` de la nueva ruta y sus `k + 1` paradas en el
mismo formato, o `0`.

## Evaluación

Se acepta cualquier ruta válida. El comprobador verifica el número, que
la ruta termina donde empieza y que sus tramos son exactamente los
antiguos, contados con multiplicidad.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
4 12 35 48 35 12
3 35 71 90 35
2 48 999 48
```

Salida:

```
9 12 35 71 90 35 48 999 48 35 12
```

## Solución

Los tramos son las aristas de un grafo dirigido, y la nueva ruta es un
circuito euleriano suyo. Cada ruta antigua es un ciclo, así que sale de
cada parada tantas veces como entra; sumando todas las rutas, cada parada
tiene grado de entrada igual al de salida. Junto con la promesa de que
todas las paradas están conectadas, esa es justo la condición del
circuito euleriano, así que la respuesta nunca es `0`.

El algoritmo de Hierholzer encuentra el circuito. Se mantiene una pila,
empezando por cualquier parada de la primera ruta. Se mira la parada de
arriba: si aún tiene un tramo de salida sin usar, se toma el siguiente y
se apila su final; si no, se desapila la parada y se añade al circuito.
El circuito sale al revés. Un puntero por parada al siguiente tramo sin
usar hace que todo el recorrido sea `O(E)` para `E ≤ 20000` tramos.

Sea S=1000 la capacidad de IDs y E los segmentos. Adyacencias/punteros
simples usan O(S+E) palabras; pila activa y circuito invertido guardan
hasta E+1 paradas cada uno: espacio de grafo O(S+E). Python/Rust
añaden I bytes de entrada completa, Python también tokens split; texto
retenido de salida añade B bytes, B=O(E) con IDs acotados. Go optimizado
usa O(S+E) palabras y un arreglo compartido de pila/circuito. Python/Rust
optimizados reservan M=20000 segmentos aun con entradas pequeñas:
O(S+M) celdas de 16 bits, no espacio de grafo constante independiente
de capacidades. Python añade tokens de una línea física y bloques
acotados de salida. Ningún caso requiere recursión de profundidad E.

Detalles a tener en cuenta:

- un recorrido simple que sigue tramos hasta atascarse puede cerrar un
  bucle demasiado pronto; la pila inserta los bucles que faltan;
- el número impreso es el de tramos, y la lista tiene una parada más
  porque la primera se repite al final;
- el recorrido usa una pila explícita, ya que puede tener 20000 pasos de
  profundidad;
- una ruta puede pasar varias veces por la misma parada y usar una calle
  en ambos sentidos.

Las respuestas se comprobaron con el comprobador en todas las pruebas y
en 150 conjuntos aleatorios de rutas.

## Soluciones optimizadas

Go, Python y Rust usan números de parada de 16 bits y comparten un vector entre el recorrido activo y el circuito terminado. La pila crece desde el frente. Al extraer una parada se libera una celda y se coloca la parada al final, de modo que el circuito queda en orden directo. Ambas partes guardan como máximo una parada por tramo usado más la inicial. Python y Rust también guardan la adyacencia en vectores planos de destinos y aristas siguientes de 16 bits.

La caché exacta confirma C++ reutilizado solo por tiempo con 468 KB
y Java por ambos puestos ordinarios con 2104 KB. Go base/optimizado
y Rust base cumplen ambas métricas ordinarias. Python simple falla
la meta y sigue didáctico; Python/Rust optimizados cumplen solo tiempo
bajo 1 MiB. Rigen los [criterios compartidos](../../../docs/RATING_CRITERIA.md),
sin copias idénticas ni asteriscos de objetivos en fuentes didácticos.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes hacen el mismo recorrido con el mismo orden de
  tramos, así que sus respuestas son idénticas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1137_graphs.cpp](1137_graphs.cpp) | G++ 13.2 x64 | graphs | O(E) | AC | 0.015 s | 468 KB | 11279418 |
| [1137_graphs.go](1137_graphs.go) | Go 1.14 x64 | graphs | O(E) | AC | 0.062 s | 3648 KB | 11279419 |
| [1137_graphs.java](1137_graphs.java) | Java 1.8 | graphs | O(E) | AC | 0.093 s | 2104 KB | 11279422 |
| [1137_graphs.py](1137_graphs.py) | Python 3.12 x64 | graphs | O(E) | AC | 0.093 s | 3688 KB | 11279421 |
| [1137_graphs.rs](1137_graphs.rs) | Rust 1.75 x64 | graphs | O(E) | AC | 0.015 s | 1268 KB | 11279423 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1137_graphs_optimized.go](1137_graphs_optimized.go) | Go 1.14 x64 | graphs | O(E) | AC | 0.031 s | 1144 KB | 11310529 |
| [1137_graphs_optimized.py](1137_graphs_optimized.py) | Python 3.12 x64 | graphs | O(E) | AC | 0.078 s | 780 KB | 11310614 |
| [1137_graphs_optimized.rs](1137_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(E) | AC | 0.015 s | 320 KB | 11310571 |
