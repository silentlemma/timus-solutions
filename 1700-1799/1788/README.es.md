# 1788. Elegir parejas para minimizar costes ponderados de quienes quedan solos

[Timus 1788](https://acm.timus.ru/problem.aspx?space=1&num=1788) · dificultad 162 · greedy

Problema original de Sofia Tekhazheva (preparado por Denis Dublennykh), del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

El primer grupo tiene n elementos con coeficientes positivos g_i y el segundo m elementos con coeficientes positivos b_j. Elige cualquier emparejamiento parcial uno a uno entre grupos y llama k al número de parejas. Los elementos emparejados cuestan cero. Cada elemento sin pareja del primer grupo cuesta g_i y del segundo k·b_j. Minimiza el coste total, incluyendo k=0.

Tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

Primera línea: enteros n, m (1≤n, m≤100). Segunda: exactamente n enteros g₁..gₙ. Tercera: exactamente m enteros b₁..bₘ. Cada coeficiente es un entero positivo entre 1 y 1000.

## Salida

Un entero: el coste total mínimo.

## Evaluación

Exactamente un token entero no negativo canónico: el mínimo total único. Se ignoran espacios; valores/escrituras incorrectos, fracciones y tokens extra o ausentes fallan. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 5
2 80 1
10 8 12 9 11
```

Salida:

```
41
```

## Solución

Fija k, con0≤k≤min(n,m). Si un coeficiente seleccionado del primer grupo es menor que uno sin seleccionar, intercambiarlos no aumenta el coste restante. En el segundo grupo el intercambio ahorra k veces la diferencia. Selecciona por tanto los k mayores de cada grupo; con k=0 la segunda selección es vacía y cuesta cero. Cualquier biyección entre grupos seleccionados es válida y tiene igual coste.

Ordena ambos grupos ascendentemente. Para cada k suma los n−k menores g más k veces los m−k menores b y minimiza. Las bases y C++/Java compactos repiten sumas: ordenación másO(min(n,m)·(n+m)), acotado porO((n+m)²). Los arreglos vivos ocupanO(n+m); Python añade segmentos temporales y tokens de entrada, Rust básico conserva la String. Repetir recorridos no crea una cantidad cuadrática de elementos vivos.

Todo candidato es como máximo1000·(100−k)·(k+1)≤2550000, alcanzado con100 coeficientes1000 en cada grupo y k=49 o50. El óptimo no supera99000: para n≤99 elige k=0; para n=100 elige k=m y deja como máximo99 elementos del primer grupo. El máximo óptimo se alcanza con n=100,m=1 y todos los g=1000. Ambas cotas caben en signed32bits; contadores C++/Rust más anchos son seguros.

El ejemplo propio desordenado cuesta83,41,55,51 para k=0,1,2,3: una sola pareja es mejor. Las comprobaciones independientes enumeran emparejamientos parciales reales y usan selección dinámica sin ordenar, sin presuponer la conclusión de intercambio.

## Soluciones optimizadas

C++ conserva ordenación y sumas repetidas de prefijos, cambiando iostream por scanf/printf. Java mantiene esos bucles y sustituye Scanner por un lector recargable de cuatroKiB. Rust mantiene ambos grupos ordenados y sus sumas restantes: empieza en k=0, resta el siguiente coeficiente mayor de cada grupo y evalúa el próximo k. Cada candidato cuestaO(1) tras ordenar, paraO(n log n+m log m) tiempo total yO(n+m) arreglos. getchar/putchar del entornoC y almacenamiento decimal fijo evitan una String de entrada decodificada y formato de salida.

C++ y Rust tienen igual tiempo registrado y menor memoria que sus bases; Java mejora ambas métricas. Rust mejora además la cota asintótica de las sumas. Las mediciones no garantizan repetir un tick. Se conservan las cinco bases legibles y comentarios útiles; los pares exactos figuran solo en tablas.

## Notas por lenguaje

Las cinco familias tienen fuentes aptas según los [criterios compartidos](../../RATING_CRITERIA.md). Go/Python legibles aptos no necesitan copias optimizadas idénticas. Java básico sigue siendo pedagógico y su versión compacta aporta cobertura rápida. Solo se ignora memoria estrictamente por debajo de1024KB; en el límite y por encima se exigen ambas métricas. Sin rival del compilador actual se usa la alternativa documentada del mismo lenguaje; rangos históricos no sustituyen tablas actuales.

`tests/test_selection.py` enumera independientemente emparejamientos parciales reales para grupos pequeños y verifica todas las respuestas esperadas almacenadas mediante programación dinámica sobre coeficientes sin ordenar. Esta elige miembros sin pareja sin invocar la fórmula de intercambio ordenado. Todos los casos generados también ejecutan cada versión de compilador. Los arreglos provienen de la entrada, sin secuencia pregenerada.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1788_greedy.cpp](1788_greedy.cpp) | G++ 13.2 x64 | greedy | O((n + m)^2) | AC | 0.015 s | 404 KB | 11304222 |
| [1788_greedy.go](1788_greedy.go) | Go 1.14 x64 | greedy | O((n + m)^2) | AC | 0.031 s | 1100 KB | 11289825 |
| [1788_greedy.java](1788_greedy.java) | Java 1.8 | greedy | O((n + m)^2) | AC | 0.125 s | 1852 KB | 11304227 |
| [1788_greedy.py](1788_greedy.py) | Python 3.12 x64 | greedy | O((n + m)^2) | AC | 0.093 s | 448 KB | 11304230 |
| [1788_greedy.rs](1788_greedy.rs) | Rust 1.75 x64 | greedy | O((n + m)^2) | AC | 0.046 s | 232 KB | 11304233 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1788_greedy_optimized.cpp](1788_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O((n + m)^2) | AC | 0.015 s | 172 KB | 11307198 |
| [1788_greedy_optimized.java](1788_greedy_optimized.java) | Java 1.8 | greedy | O((n + m)^2) | AC | 0.093 s | 396 KB | 11307199 |
| [1788_greedy_optimized.rs](1788_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n log n+m log m) | AC | 0.046 s | 72 KB | 11325110 |
