# 1282. Árbol de juego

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

`1282_games_optimized.java`. Conserva minimax ascendente: máximo a profundidad par, mínimo a impar. Aplana hijos en first/next y genera un orden primitivo desde la raíz. Guarda solo paridad de profundidad y resultados -1,0,+1 en bytes. Recorre al revés para evaluar hijos antes del padre, sin recursión aun en cadenas. El lector acepta +1 directamente. Tiempo y espacio O(N), sin listas anidadas ni orden con objetos ni entrada decodificada completa.

Frente a `1282_games.java`: tiempo 0.140 s → 0.109 s; memoria 1656 KB → 680 KB.

Go evalúa el árbol desde las hojas y guarda un resultado para cada jugador al turno. El resultado del hijo para el segundo jugador aporta al máximo del padre y el del primero a su mínimo. Un nodo queda listo al terminar su último hijo. Entonces su contador de hijos se reutiliza como enlace de la pila de nodos listos, evitando otra pila o listas de adyacencia.

Java optimizado toma `O(I+N)` de tiempo y `O(N+B)` de espacio auxiliar
para arrays primitivos de hijos/orden, paridad y resultados, más un
búfer de entrada de 1024 bytes y tokens cortos temporales. El solucionador
no instancia el ayudante genérico de salida. Go toma `O(I+N)` de tiempo
y reserva un array fijo de `W+1` registros, `W = 1000`, más 256 bytes
de entrada: espacio `O(W+B)` incluso para árboles pequeños. Cada registro
guarda padre, contador de hijos/enlace listo y ambos resultados; no
necesita adyacencia ni pila recursiva.

Los fuentes base [1282_games.cpp](1282_games.cpp), [1282_games.py](1282_games.py)
y [1282_games.rs](1282_games.rs) ya cubren sus posiciones rápidas sin
duplicarlos. En la auditoría guardada C++ cumple ranking ordinario; Python
y Rust usan la referencia del grupo pequeño del mismo compilador. Los tres
están por debajo de 1024 KB, por lo que solo se compara tiempo. Java base
(`0.140 s / 1656 KB`) no cumple la comparación exigida; Java optimizado
(`0.109 s / 680 KB`) cumple ranking ordinario por tiempo. Las versiones
sencillas significativas de Java y Go se conservan sin asteriscos de meta
de optimización.

Go no tiene referencia numérica de ranking. Su fuente optimizado tiene una
aprobación cualitativa anterior registrada por separado, asistida por modelo
y con adjudicación manual de observaciones. No es un aprobado numérico ni
una prueba individual independiente; esta corrección documental conserva
sus hashes de fuentes y enunciado. Se retiene la marca Go existente sin
interpretarla como un fallo numérico medido.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md) rigen todos los lenguajes:
diez primeros o 15% superior para las métricas necesarias, sustituidos por
la referencia cuando hay 1–10 envíos rivales válidos en el mismo compilador.
Con menos de 1024 KB solo se compara tiempo. Se excluyen rivales por debajo
de `0.015 s`; solo nuestro tiempo se eleva a ese mínimo. No hay otro
requisito de primer puesto o mejora del 30%, ni corte por fecha o ID.

Comparación histórica del 18 de noviembre de 2026: `1282_games_optimized.java`
ocupaba 8/25 por tiempo y 2/25 por memoria. Son puestos de una instantánea
archivada, no una regla nueva que exija ambas métricas. Los ID Accepted,
tiempos y memorias emparejados de las tablas se conservan.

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
| [1282_games_dp.go](1282_games_dp.go) \* | Go 1.14 x64 | games, dp | O(I+N) | AC | 0.031 s | 792 KB | 11310821 |
| [1282_games_optimized.java](1282_games_optimized.java) | Java 1.8 | games | O(I+N) | AC | 0.109 s | 680 KB | 11325014 |

\* Go tiene Accepted; no hay referencia numérica. Su revisión cualitativa vinculada por hashes se describe arriba; la marca conservada no afirma un fallo numérico.
