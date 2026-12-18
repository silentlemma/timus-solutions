# 1193. Adelantar el inicio de una cola

[Timus 1193](https://acm.timus.ru/problem.aspx?space=1&num=1193) · dificultad 181 · greedy

Problema original de Anatoly Uglov, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Todos los trabajos comienzan la preparación juntos. Cada uno entra en una única cola tras T1 minutos por orden de disponibilidad y requiere T2 minutos de servicio ininterrumpido. Su plazo vence T3 minutos después del inicio previsto. Calcula el adelanto mínimo del inicio común para cumplir todos los plazos.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero N (1 ≤ N ≤ 40). Cada una de las N siguientes contiene tres enteros T1 T2 T3 con 0 ≤ T1 ≤ T3 ≤ 600 y 1 ≤ T2 ≤ 240. Los T1 son distintos.

## Salida

El número de minutos, 0 si no hace falta adelantar.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
5 4 10
0 8 8
3 5 15
```

Salida:

```
7
```

### Ejemplo 2

Entrada:

```
2
4 3 7
1 2 4
```

Salida:

```
0
```

## Solución

Ordena por T1 e inicia finish = 0. Cada trabajo termina en max(finish,T1)+T2 porque requiere que acabe la preparación y se libere el servidor. Adelantar s minutos conserva el orden y las esperas, adelantando cada fin en s. El mínimo viable es el máximo de cero y todos los valores finish−T3. En el primer ejemplo se termina en 8, 13 y 17 y el último trabajo requiere siete minutos. Ordenar cuesta O(N log(N+1)) y los registros ocupan O(N).

## Soluciones optimizadas

C++ guarda 40 registros en un vector fijo y usa O(log(N+1)) de pila al ordenar, ahorrando memoria con el mismo tiempo. Java indexa 601 posiciones mediante tiempos distintos. El plazo cabe en los diez bits bajos y la duración positiva en los altos deja el cero para posiciones vacías. El recorrido ordenado cuesta O(N+601) de tiempo y O(601) de espacio.

## Notas por lenguaje

Las llegadas al final no superan 600 + 40·240 = 10200. Python y Rust conservan además O(I) bytes de entrada. Java rápido lee bytes y usa un búfer de salida fijo.

Las mediciones mejoran tanto en tiempo como en memoria en Java.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1193_greedy.cpp](1193_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 192 KB | 11283459 |
| [1193_greedy.go](1193_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.031 s | 1116 KB | 11283460 |
| [1193_greedy.java](1193_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.140 s | 3776 KB | 11283464 |
| [1193_greedy.py](1193_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.078 s | 380 KB | 11283463 |
| [1193_greedy.rs](1193_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 236 KB | 11283465 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1193_greedy_optimized.cpp](1193_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 116 KB | 11307306 |
| [1193_greedy_sorting_optimized.java](1193_greedy_sorting_optimized.java) | Java 1.8 | greedy, sorting | O(N+601) time; 601 integer slots | AC | 0.078 s | 356 KB | 11341435 |
