# 2000. Puntuaciones óptimas al recoger pesos en una línea

[Timus 2000](https://acm.timus.ru/problem.aspx?space=1&num=2000) · dificultad 160 · games

Problema original de Ilya Kuchumov, preparado por Kirill Devyatkin; Concurso Regional por Equipos de Programación de los Urales 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos jugadores parten de posiciones dadas en un arreglo no negativo. El
primero comienza y alternan turnos. En cada turno se recoge el valor
actual, se sustituye por cero y se avanza una celda a izquierda o
derecha sin salir. Pueden compartir celda. Termina cuando todos los
valores son cero. Cada cual maximiza su puntuación final y, ante empate,
minimiza la contraria. Hallar ambas puntuaciones óptimas.

`10≤n≤100000`, valores enteros de 0 a 10000, posiciones `p,q` desde 1. Tiempo 0,5
segundos, memoria 64 MB.

## Entrada

Longitud `n`, los `n` valores y después las posiciones del primer y
segundo jugador, en ese orden. La longitud va en la primera línea, los
valores en la segunda y las dos posiciones en la tercera.

## Salida

Dos enteros: puntuaciones del primero y del segundo.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
12
7 0 0 8 0 6 0 5 0 9 0 4
9 3
```

```
24 15
```

En el ejemplo propio el primer jugador empieza en la celda 9 y el segundo en la 3; ambos valores iniciales son cero. La celda 6 equidista de los inicios y pertenece al primero. Este protege las celdas 6–12 y obtiene 6+5+9+4=24; el segundo protege las celdas 1–5 y obtiene 7+8=15. Sus puntuaciones suman el total original 39.

## Solución

Al terminar, la suma de puntuaciones es la suma original, de modo que
maximizar la propia ya minimiza la otra. La no negatividad permite
garantizar el peso de una región completa sin necesitar evitar celdas.

### Inicios diferentes

Los primeros turnos globales posibles para recoger la celda `i` son
`T1(i)=2·|i−p|+1` y `T2(i)=2·|i−q|+2`. Una distancia igual favorece al
primero. Esto divide la línea en territorios contiguos: si `p<q`, con
`c=floor((p+q)/2)` el primero obtiene 1..c; si `p>q`, con
`c=ceil((p+q)/2)` obtiene c..n. El segundo recibe el complemento.

Las distancias por sí solas no prueban que se pueda recorrer en ambas
direcciones. La estrategia de garantía consiste en avanzar hacia el
rival hasta la frontera propia, recogerla antes de que el otro pueda
hacerlo y regresar inmediatamente hacia el extremo exterior. El rival
debe pasar por esa frontera para entrar en la región exterior. Compartir
posiciones está permitido, pero ahora recoge más tarde y tiene la misma
velocidad: puede seguir, sin adelantar el recorrido exterior. Así se
garantiza todo el peso positivo de la región, independientemente del
rival. El juego puede terminar antes de visitar las celdas restantes de
valor cero; eso no cambia ninguna puntuación.

Ambos pueden garantizar sus sumas y estas suman el total, por lo que
ninguno fuerza más contra la defensa del otro. Las puntuaciones son
óptimas. Es un argumento de prioridad temporal de recogida, no un
bloqueo físico de las celdas ocupadas.

### El mismo inicio

El primero recoge el valor inicial. Sean `L,R` las sumas estrictamente a
izquierda y derecha. Puede elegir la mayor y caminar al extremo,
garantizando `a[p]+max(L,R)`; quien siga permanece detrás. El segundo
observa la primera dirección y elige la opuesta, defendiendo su frente
móvil. Si el primero regresa, no puede recoger antes que ese frente. Así
el primero no supera el inicio más el lado elegido inicialmente, como
máximo la garantía anterior. En un extremo el lado opuesto está vacío y
el segundo sigue, obteniendo cero.

El resultado es `a[p]+max(L,R)` y `min(L,R)`. Un arreglo completamente
nulo termina inmediatamente con dos ceros.

### Complejidad y horizonte de comprobación

Tiempo `O(n)`, memoria de entrada `O(n)` y espacio aritmético adicional
`O(1)`. La suma no supera `10^9`; los C++, Go y Java sencillos usan puntuaciones de 64 bits con signo y Rust sencillo usa u64. Go optimizado amplía uint16 a int64 antes de sumar. C++ y Java optimizados acumulan en int con signo; Rust de prefijos usa u32 y amplía solo al imprimir. Son seguros porque 10^9 es menor que los máximos de 32 bits con y sin signo. Python usa enteros exactos.

Cada defensa recoge su región en como máximo `2n` turnos propios, por lo
que bastan `4n` turnos alternos. En minimax truncado la defensa del
primero da la misma cota inferior y la del segundo la superior
complementaria; el peso no recogido es no negativo. Por tanto este
horizonte ya da el valor completo, y un minimax de `4n` turnos comprueba
exactamente los casos pequeños.

Recoger antes de mover. El empate del punto medio es del primero en
ambos órdenes izquierda/derecha. Inicios iguales requieren el lado de
mayor suma. Cruzar ceros cuesta turnos; compartir celda no bloquea.
Conservar las identidades si el primero empieza a la derecha.

## Soluciones optimizadas

Todas las versiones usan las regiones óptimas y la regla de inicio compartido demostradas arriba. C++ lee con un búfer recargable de cuatroKiB, guarda valores en un arreglo estático uint16_t y suma como máximo mil millones en int con signo. Reserva la longitud máxima incluso para entradas menores. Go almacena uint16, amplía a int64 antes de sumar y sustituye fmt.Fscan por un lector de dígitos bufio. Java usa char, sumas int y entrada/salida primitiva con búfer. Los límites justifican cada representación estrecha.

Python y Rust construyen únicamente prefijos al leer y evalúan las fórmulas con un número constante de accesos. Los inicios llegan después de los valores; retenerO(n) datos es intencional. Rust usa prefijos u32, getchar/putchar mediante su entradaC y salida ampliada a i64; todo prefijo cabe. Python lee bloques acotados, conserva prefijos enteros exactos sin lista completa de tokens ni arreglo separado de valores, y vacía la salida antes de os._exit(0). El espacio esO(n), no streamingO(1); no hay secuencia pregenerada.

C++, Go, Java y Python con prefijos registran menores tiempo y memoria que sus bases. Rust con prefijos tiene igual tiempo mostrado y menor memoria. Cada fila optimizada ofrece una ventaja medida; la granularidad del reloj no prueba una mejora asintótica. Las bases de suma directa permanecen y los pares exactos figuran solo en las tablas.

## Notas por lenguaje

Las cinco familias tienen fuentes coincidentes aptas según los [criterios compartidos](../../RATING_CRITERIA.md). Solo se ignora memoria estrictamente por debajo de1024KB; en otro caso hacen falta ambas métricas. Ningún rango histórico ni recibo antiguo sustituye las tablas actuales.

Suma directa y prefijos requierenO(n) tiempo y datos retenidos. Las lecturas completas conservan además texto/tokens; los lectores compactos acotan sus búferes. Arriba se describen tipos de suma y límites seguros. Un arreglo todo cero produce dos ceros; el empate central favorece al primer jugador en ambas orientaciones; un inicio compartido cuenta su valor una sola vez.

`tests/test_minimax.py` simula independientemente acciones alternadas de recoger antes de mover con horizonte4n. Comprueba todos los pares de inicio de tres arreglos de longitud mínima, incluidos corredores cero y lados empatados, frente a la función legible. Las suites de compilador reales ejecutan además todos los casos guardados y generados de tamaño máximo.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2000_games.cpp](2000_games.cpp) | G++ 13.2 x64 | games | O(n) | AC | 0.031 s | 1224 KB | 11292433 |
| [2000_games.go](2000_games.go) | Go 1.14 x64 | games | O(n) | AC | 0.062 s | 2484 KB | 11292434 |
| [2000_games.java](2000_games.java) | Java 1.8 | games | O(n) | AC | 0.140 s | 1300 KB | 11307192 |
| [2000_games.py](2000_games.py) | Python 3.12 x64 | games | O(n) | AC | 0.125 s | 11780 KB | 11292435 |
| [2000_games.rs](2000_games.rs) | Rust 1.75 x64 | games | O(n) | AC | 0.046 s | 2916 KB | 11292437 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2000_games_optimized.cpp](2000_games_optimized.cpp) | G++ 13.2 x64 | games | O(n) | AC | 0.015 s | 276 KB | 11307194 |
| [2000_games_optimized.go](2000_games_optimized.go) | Go 1.14 x64 | games | O(n) | AC | 0.031 s | 1232 KB | 11307195 |
| [2000_games_optimized.java](2000_games_optimized.java) | Java 1.8 | games | O(N) time; O(N) auxiliary space | AC | 0.109 s | 748 KB | 11327442 |
| [2000_prefix_sums_optimized.py](2000_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(n) | AC | 0.109 s | 6364 KB | 11341215 |
| [2000_prefix_sums_optimized.rs](2000_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(n) time; O(n) space | AC | 0.046 s | 456 KB | 11325507 |
