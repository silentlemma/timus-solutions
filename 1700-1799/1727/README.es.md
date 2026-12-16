# 1727. Enteros distintos con suma de cifras dada

[Timus 1727](https://acm.timus.ru/problem.aspx?space=1&num=1727) · dificultad 202 · greedy

Problema original de Ivan Burmistrov, del Concurso Regional de Programación por Equipos de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

Hallar un conjunto de enteros positivos distintos menores que 10⁵ cuyas
cifras sumen n en total, o imprimir −1 si no lo hay.

## Entrada

Una línea contiene un entero n con 0 < n < 10⁵.

## Salida

Imprime la cantidad en la primera línea y los enteros distintos separados por espacios en la segunda. Sirve cualquier conjunto válido. Si es imposible, imprime −1.

## Evaluación

El comprobador lee una cantidad positiva y exactamente ese número de enteros distintos entre 1 y 99999. Verifica la suma de las cifras sin tener en cuenta el orden ni los saltos de línea. Rechaza −1 porque siempre hay solución. Para 23 sirven tanto {89,6} como {9,8,6}. Se admite un signo más inicial y ceros iniciales en los tokens decimales. No se admiten guiones bajos entre cifras.

## Ejemplos

### Ejemplo 1

Entrada:

```
23
```

Salida:

```
2
89 6
```

## Solución

Sea `s(x)` la suma decimal de cifras y `L=100000`. Las bases voraces
calculan `s(i)=s(i//10)+i%10` para todo `i<L`, recorren desde `L−1` hacia
abajo y eligen un número cuando su suma cabe en el objetivo restante.
Cada valor se visita una vez: los elegidos son distintos y válidos.
Tiempo y tabla auxiliar `O(L)`; los `q` valores de salida ocupan `O(q)`.

¿Por qué termina? Cada número de `[90000,99999]` suma como máximo 45;
el bloque completo suma `9·10000+4·45·1000=270000`. Si el resto aún fuera
al menos 45 al acabar el bloque, todos sus números habrían cabido. Pero
restar 270000 del `n<100000` inicial no puede dejar un resto no negativo.
Así, el resto baja de 45 dentro del bloque y después nunca aumenta.
Al llegar a las cifras todavía libres `9,8,…,1`, representan vorazmente
cualquier resto de 0 a 45. Antes de `d`, mantener
`remainder≤d(d+1)/2`; elegir `d` si cabe conserva la cota para `d−1`.
El resto final es cero, por lo que nunca hace falta −1.

## Soluciones optimizadas

Mientras el resto supere 45, toma números consecutivos desde 99999 hacia abajo calculando la suma de cifras al usarlos. Todos caben. La cota del bloque garantiza que el bucle termina antes de llegar a una cifra. Salta directamente a 9,8,…,1 y aplica el mismo invariante del resto. Los dos rangos son disjuntos.

Con D=5 posiciones decimales, la construcción tarda O(qD+D) incluido el formato de salida y guarda O(q) números. Evita la tabla de O(L) y el recorrido de candidatos descartados.

## Notas por lenguaje

Las cinco construcciones reducen la memoria medida. Java, Python y Rust también registran tiempos menores, mientras que C++ y Go empatan con sus versiones básicas. Python suma las cifras de cadenas decimales. Una diferencia de un solo intervalo del reloj no demuestra una aceleración estable.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1727_greedy.cpp](1727_greedy.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.015 s | 596 KB | 11308491 |
| [1727_greedy.go](1727_greedy.go) | Go 1.14 x64 | greedy | O(L) | AC | 0.031 s | 2268 KB | 11289382 |
| [1727_greedy.java](1727_greedy.java) | Java 1.8 | greedy | O(L) | AC | 0.125 s | 2196 KB | 11289385 |
| [1727_greedy.py](1727_greedy.py) | Python 3.12 x64 | greedy | O(L) | AC | 0.093 s | 1636 KB | 11289384 |
| [1727_greedy.rs](1727_greedy.rs) | Rust 1.75 x64 | greedy | O(L) | AC | 0.046 s | 1096 KB | 11289388 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1727_constructive_optimized.cpp](1727_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(qD + D) | AC | 0.015 s | 200 KB | 11308058 |
| [1727_constructive_optimized.go](1727_constructive_optimized.go) | Go 1.14 x64 | constructive | O(qD + D) | AC | 0.031 s | 1272 KB | 11308060 |
| [1727_constructive_optimized.java](1727_constructive_optimized.java) | Java 1.8 | constructive | O(qD + D) | AC | 0.109 s | 836 KB | 11308061 |
| [1727_constructive_optimized.py](1727_constructive_optimized.py) | Python 3.12 x64 | constructive | O(qD + D) | AC | 0.078 s | 932 KB | 11341585 |
| [1727_constructive_optimized.rs](1727_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(qD + D) | AC | 0.031 s | 256 KB | 11308062 |
