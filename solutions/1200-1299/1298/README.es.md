# 1298. Visitar todas las casillas con saltos de caballo

[Timus 1298](https://acm.timus.ru/problem.aspx?space=1&num=1298) · dificultad 234 · backtracking

Problema original del folclore (preparado por Den Raskovalov), de la Novena Competición Abierta por Equipos de Programación para Escolares, 13 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

En un tablero N × N (1 ≤ N ≤ 8) hay que encontrar un recorrido del
caballo: un camino de saltos de caballo que pasa por cada casilla
exactamente una vez. Se imprimen las casillas en orden, con una letra
para la columna y un número para la fila, o `IMPOSSIBLE` si no hay
recorrido.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El número N.

## Salida

N² casillas, una por línea, o `IMPOSSIBLE`.

## Evaluación

La referencia identifica los tamaños imposibles. En los demás casos se exigen N² líneas con una coordenada válida y distinta por línea y se comprueba cada salto de caballo. Las pruebas cubren todos los tamaños del 1 al 8.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
```

Salida:

```
IMPOSSIBLE
```

### Ejemplo 2

Entrada:

```
6
```

Salida:

```
a1
b3
a5
c6
e5
f3
e1
c2
a3
b1
d2
f1
e3
f5
d4
e6
f4
e2
c1
a2
b4
a6
c5
d3
f2
d1
b2
c4
d6
b5
c3
e4
f6
d5
b6
a4
```

## Solución

Cada casilla es un vértice y cada salto de caballo una arista; sea
`V=N²`. Las versiones sencillas hacen búsqueda en profundidad con retroceso
desde cada inicio. Marcan y añaden la casilla actual, prueban todos los
vecinos libres y deshacen marca y paso si falla la rama. Una ruta de V
vértices es un recorrido. Solo si fallan todas las ramas desde todos los
inicios se declara imposible: la completitud no depende del orden.

La regla de Warnsdorff prueba primero vecinos con menos continuaciones
libres. Solo ordena, sin omitir ramas. Suele hallar testigos pronto,
pero no garantiza tiempo polinómico. Una cota peor gruesa es
`O(V·8^V)` tiempo y `O(V)` espacio: grado máximo ocho y profundidad V.
El dominio permitido es pequeño (`V≤64`) y se verifica entero abajo.

N=1 tiene el recorrido a1. La búsqueda exhaustiva ordinaria demuestra
la imposibilidad para N=2,3,4. Para N=5,6,7,8 la salida real proporciona
un recorrido completo. No tiene que ser cerrado ni empezar en una casilla
concreta. El comportamiento observado de la heurística no prueba una cota.

## Soluciones optimizadas

Java y Python representan las casillas libres y los movimientos mediante máscaras. Las reflexiones y la transposición preservan los saltos, por lo que basta un inicio por clase de simetría. Si quedan dos o más casillas, una casilla aislada en el subgrafo libre impide continuar. La última queda exenta. Una cota conservadora es O(V²·8^V) tiempo y O(V) palabras de tamaño fijo para V ≤ 64.

## Notas por lenguaje

Go optimizado omite los tamaños 2 a 4, descartados por búsqueda exhaustiva. Para los demás prueba inicios hasta hallar un recorrido. Reduce las asignaciones con arreglos fijos, inserción estable y búferes de bytes. Java optimizado actualiza grados y la máscara de aislados y los restaura al retroceder. Usa los 64 bits de long para N = 8. Python optimizado usa máscaras enteras. En las mediciones Go ahorra memoria, Java mejora tiempo y memoria y Python reduce el tiempo a cambio de algo más de memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1298_backtracking.cpp](1298_backtracking.cpp) | G++ 13.2 x64 | backtracking | O(V·8^V) | AC | 0.015 s | 216 KB | 11284706 |
| [1298_backtracking.go](1298_backtracking.go) | Go 1.14 x64 | backtracking | O(V·8^V) | AC | 0.015 s | 4468 KB | 11284709 |
| [1298_backtracking.java](1298_backtracking.java) | Java 1.8 | backtracking | O(V·8^V) | AC | 0.156 s | 7116 KB | 11284720 |
| [1298_backtracking.py](1298_backtracking.py) | Python 3.12 x64 | backtracking | O(V·8^V) | AC | 0.171 s | 544 KB | 11284718 |
| [1298_backtracking.rs](1298_backtracking.rs) | Rust 1.75 x64 | backtracking | O(V·8^V) | AC | 0.015 s | 244 KB | 11284723 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1298_backtracking_optimized.py](1298_backtracking_optimized.py) | Python 3.12 x64 | backtracking | O(V²·8^V) | AC | 0.062 s | 636 KB | 11308531 |
| [1298_backtracking_optimized.java](1298_backtracking_optimized.java) | Java 1.8 | backtracking | O(V²·8^V) time; O(V) bounded words | AC | 0.078 s | 420 KB | 11341971 |
| [1298_backtracking_parsing_optimized.go](1298_backtracking_parsing_optimized.go) | Go 1.14 x64 | backtracking, parsing | O(V·8^V) | AC | 0.015 s | 804 KB | 11341970 |
