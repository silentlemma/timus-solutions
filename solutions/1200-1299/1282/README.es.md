# 1282. Juego óptimo desde la raíz hasta una hoja

[Timus 1282](https://acm.timus.ru/problem.aspx?space=1&num=1282) · dificultad 338 · games

Problema original de Sergey Volchenkov, Vladimir Pinaev y Michael Kopachev, del cuarto de final de la región central de Rusia del ACM ICPC 2003–2004, Rybinsk, 15–16 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un juego para dos se da con su árbol de 1 < N ≤ 1000 nodos con raíz en el
nodo 1. Se mueve por turnos, empezando en la raíz quien juega primero,
bajando a un hijo. Cada hoja guarda el resultado: +1 si gana quien
juega primero, −1 si gana quien juega segundo, 0 si hay empate. ¿Qué
resultado se alcanza con el mejor juego de ambos?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y luego, para los nodos 2 a N, `N padre` para un nodo interior o
`L padre resultado` para una hoja.

## Salida

`+1`, `-1` o `0`.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
9
N 1
N 1
L 1 0
L 2 -1
L 2 +1
L 3 +1
L 3 +1
L 3 +1
```

Salida:

```
+1
```

### Ejemplo 2

Entrada:

```
8
N 1
N 1
L 2 +1
L 2 0
L 3 -1
L 3 +1
L 3 0
```

Salida:

```
0
```

### Ejemplo 3

Entrada:

```
10
L 8 +1
N 1
L 3 +1
N 1
L 5 -1
L 8 0
N 3
N 5
L 9 +1
```

Salida:

```
+1
```

## Solución

Es minimax. Quien juega primero mueve en los nodos de profundidad par y
toma el mayor valor de los hijos; quien juega segundo, en los de
profundidad impar, y toma el menor. Un nodo puede aparecer antes que su
padre, así que los valores no se calculan en el orden de la entrada: un
recorrido en anchura desde la raíz da todas las profundidades, y
recorrer ese orden al revés visita a todos los hijos antes que al padre.
`O(I+N)` de tiempo, donde `I` son los bytes de entrada y `B` los
búferes fijos de E/S. C++ y Go usan `O(N+B)` de espacio auxiliar para
listas de hijos, resultados, profundidades y orden. Java, Python y Rust
conservan también toda la entrada, con espacio `O(I+N+B)`.

Detalles a tener en cuenta:

- un padre puede aparecer después de su hijo (prueba 05);
- una cadena de 1000 nodos haría profunda una recursión ingenua
  (prueba 06);
- los resultados se escriben `+1`, con signo más, en la entrada y en la
  salida.

Los siete fuentes pasan 13 casos. Un oráculo de estrategias por umbral
comprueba cada respuesta; en árboles pequeños se enumeran además las
estrategias completas de ambos jugadores.

## Soluciones optimizadas

Go evalúa el árbol desde las hojas y guarda un resultado para cada jugador al turno. El resultado del hijo para el segundo jugador aporta al máximo del padre y el del primero a su mínimo. Un nodo queda listo al terminar su último hijo. Entonces su contador de hijos se reutiliza como enlace de la pila de nodos listos, evitando otra pila o listas de adyacencia.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Java optimizado toma `O(I+N)` de tiempo y `O(N+B)` de espacio auxiliar
para arrays primitivos de hijos/orden, paridad y resultados, más un
búfer de entrada de 1024 bytes y tokens cortos temporales. El solucionador
no instancia el ayudante genérico de salida. Go toma `O(I+N)` de tiempo
y reserva un array fijo de `W+1` registros, `W = 1000`, más 256 bytes
de entrada: espacio `O(W+B)` incluso para árboles pequeños. Cada registro
guarda padre, contador de hijos/enlace listo y ambos resultados; no
necesita adyacencia ni pila recursiva.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1282_games.cpp](1282_games.cpp) | G++ 13.2 x64 | games | O(I+N) | AC | 0.015 s | 240 KB | 11284458 |
| [1282_games.go](1282_games.go) | Go 1.14 x64 | games | O(I+N) | AC | 0.031 s | 1208 KB | 11284463 |
| [1282_games.java](1282_games.java) | Java 1.8 | games | O(I+N) | AC | 0.140 s | 1656 KB | 11284474 |
| [1282_games.py](1282_games.py) | Python 3.12 x64 | games | O(I+N) | AC | 0.093 s | 780 KB | 11284470 |
| [1282_games.rs](1282_games.rs) | Rust 1.75 x64 | games | O(I+N) | AC | 0.015 s | 284 KB | 11284475 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1282_games_dp_optimized.go](1282_games_dp_optimized.go) | Go 1.14 x64 | games, dp | O(I+N) | AC | 0.031 s | 792 KB | 11310821 |
| [1282_games_optimized.java](1282_games_optimized.java) | Java 1.8 | games | O(I+N) | AC | 0.109 s | 680 KB | 11325014 |
