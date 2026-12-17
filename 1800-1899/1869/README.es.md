# 1869. Vagones necesarios en el tramo de mayor demanda

[Timus 1869](https://acm.timus.ru/problem.aspx?space=1&num=1869) · dificultad 239 · prefix_sums, simulation

Problema original de Denis Dublennykh, del Campeonato Abierto de la Universidad Federal de los Urales, 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un tren va de Vladivostok (estación 1) a Moscú (estación n) parando en
las estaciones 1, …, n, y luego vuelve por el mismo camino. aᵢⱼ
personas compraron billete de la estación i a la j: viajan en el tren
de ida si i < j y en el de vuelta si i > j. Cada vagón tiene 36
asientos. ¿Cuántos vagones necesita el tren para que todos tengan
asiento?

Límite de tiempo: 1.0 segundo. Límite de memoria: 64 MB.

## Entrada

Entero n (2≤n≤100), luego n filas de n enteros a_ij (0≤a_ij≤1000, a_ii=0). La fila i da viajeros de i a cada destino; ida y vuelta son viajes distintos.

## Salida

El menor número de vagones.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
0 36 0 37
18 0 35 0
0 1 0 36
0 72 1 0
```

Salida:

```
3
```

## Solución

Corte entre k y k+1: ida i → j cruza cuando i≤k<j, vuelta cuando j≤k<i. Para CADA dirección se suma en extremo MENOR y resta en MAYOR, recorriendo índices crecientes. El prefijo da la carga de ese tramo. En vuelta no son subidas/bajadas físicas: se sube en la estación mayor, pero el intervalo de un barrido ascendente empieza abajo. Se toma el mayor pico por dirección, sin sumarlos. Pico P necesita (P+35)//36 vagones; P=0 produce 0.

Las cinco simulaciones añaden cada entrada a todo tramo cubierto: tiempo peor O(n³+I), I bytes de entrada. Memoria distinta: C++ usa dos arreglos fijos 100int,800 bytes explícitos en compilador registrado más estado constante, O(1) bajo esa capacidad. Go/Java usan O(n) cargas y leen en flujo. Python lee una fila, O(n+B) con longitud máxima B. Rust conserva String COMPLETO y cargas: máximo O(n+I), no solo O(n) de trabajo.

Las diferencias ordinarias tardan O(n²+I), cargas O(n). C++/Go/Java en flujo usan O(n) total; Python guarda n² enteros más corte de fila, O(n²+I); Rust texto completo y cargas, O(n+I). Las cotas permiten palabras fijas. Fila canónica hasta 5n+1 bytes, pero leer entero y por filas sigue siendo distinto.

Ejemplo propio: ida 73,72,73 y vuelta 18,73,73; pico 73 requiere 3vagones, sin sumar viajes. Cada corte por dirección tiene hasta k(n-k) entradas: P≤1000floor(n²/4)≤2500000, diferencia absoluta≤100000. Bastan 32 bits con signo;64 bits también seguros y sumar 35 no desborda. Se conservan docentes y comentarios sustanciales.

## Soluciones optimizadas

Python empaquetado lee fila con Struct para n campos uint32 little-endian y trata n campos uint32 como entero base b=2^32. Para estación i de índice cero, R y L contienen entradas estrictamente derechas e izquierdas. floor(bR/(b-1)), desplazado i campos a posiciones mayores, aporta sufijos derechos a ida. Identidad b^(t+1)/(b-1)=1+b+...+b^t+1/(b-1); la fracción descartada es la suma de las cifras de R dividida por (b-1), menor que 1 porque suma≤1000n≤100000<b-1. No aparece unidad extra en campo inferior.

Vuelta usa ((b^i-1)L)//(b-1) truncado a i campos bajos: coincide allí con L(1+b+...+b^(i-1)). Campo k<i suma destinos≤k, carga de vuelta del mismo corte ascendente. Coeficiente de fila≤100000 y acumulado≤1000n²≤10000000<b, sin acarreo; último campo sin uso vale cero. Se implementa la repunidad con desplazamientos/resta y división por b-1 fijo de 32 bits, no multiplicación general de grandes enteros. Números/intermedios hasta unos 2n campos ocupan O(n) palabras; desplazamiento, suma, empaquetado y división por divisor de longitud constante cuestan O(n) por fila. Tiempo O(n²+I) en ese modelo, memoria O(n+B), sin tratar enteros grandes como O(1); el número entero completo no necesita caber en 64 bits.

## Notas por lenguaje

Go y Rust procesan las entradas con dos arreglos de diferencias de 64 bits con signo. Go usa búferes fijos y Rust usa getchar y putchar. Tiempo O(n²+I) y espacio O(n). En Go se revisó el algoritmo por falta de envíos comparables.

La suma de las cifras de R está acotada por la suma de toda la fila. En los registros Go ahorra memoria con E/S especializada a igual tiempo. Rust en flujo mejora ambos indicadores frente a los prefijos que guardan la entrada. Python empaquetado supera en tiempo a ambas bases y consume menos memoria que la lista de tokens, pero más que la simulación directa.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1869_simulation.cpp](1869_simulation.cpp) | G++ 13.2 x64 | simulation | O(n³+I) time; O(1) space | AC | 0.015 s | 108 KB | 11308691 |
| [1869_simulation.go](1869_simulation.go) | Go 1.14 x64 | simulation | O(n³+I) time; O(n) space | AC | 0.015 s | 1228 KB | 11308696 |
| [1869_simulation.java](1869_simulation.java) | Java 1.8 | simulation | O(n³+I) time; O(n) space | AC | 0.093 s | 388 KB | 11308693 |
| [1869_simulation.py](1869_simulation.py) | Python 3.12 x64 | simulation | O(n³+I) time; O(n+B) space | AC | 0.093 s | 396 KB | 11308701 |
| [1869_simulation.rs](1869_simulation.rs) | Rust 1.75 x64 | simulation | O(n³+I) time; O(n+I) space | AC | 0.046 s | 320 KB | 11308699 |
| [1869_prefix_sums.cpp](1869_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 184 KB | 11333862 |
| [1869_prefix_sums.go](1869_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 1232 KB | 11333037 |
| [1869_prefix_sums.java](1869_prefix_sums.java) | Java 1.8 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.093 s | 456 KB | 11333865 |
| [1869_prefix_sums.py](1869_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(n²+I) time; O(n²+I) space | AC | 0.093 s | 1460 KB | 11333861 |
| [1869_prefix_sums.rs](1869_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(n²+I) time; O(n+I) space | AC | 0.046 s | 340 KB | 11333950 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1869_prefix_sums_optimized.py](1869_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(n²+I) time; O(n+B) space | AC | 0.062 s | 468 KB | 11310099 |
| [1869_prefix_sums_optimized.go](1869_prefix_sums_optimized.go) | Go 1.14 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 816 KB | 11328315 |
| [1869_prefix_sums_optimized.rs](1869_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 64 KB | 11325130 |
