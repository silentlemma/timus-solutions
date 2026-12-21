# 1121. Los tipos de las sucursales más cercanas en una cuadrícula de calles

[Timus 1121](https://acm.timus.ru/problem.aspx?space=1&num=1121) · dificultad 354 · bruteforce

Problema original de Leonid Volkov y Alexander Somov, del USU Open Collegiate Programming Contest, octubre de 2001, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una cuadrícula de `H × W` cruces (`1 ≤ H, W ≤ 150`) guarda en cada cruce
una máscara de bits con los tipos de sucursales que hay allí (los tipos
son potencias de dos, como mucho 11; 0 significa ninguna sucursal). La
distancia es el número de tramos de calle recorridos, es decir, la
distancia Manhattan. Para cada cruce con sucursales imprime `-1`; para
cada cruce vacío imprime la unión bit a bit de los tipos de sus sucursales
más cercanas, o `0` si no hay ninguna a distancia 5 o menos.

Los tipos de sucursal usan los bits del 0 al 10, con códigos 1, 2, 4, …, 1024. Cada máscara de entrada es un entero de 0 a 2047.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`H W` y luego `H` líneas de `W` máscaras.

## Salida

`H` líneas de `W` números.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 3
1 0 2
0 0 0
0 4 0
```

Salida:

```
-1 3 -1
1 4 2
4 -1 4
```

## Solución

Solo importan las distancias de 1 a 5, así que para cada cruce vacío se
miran los cruces a distancia 1, luego 2, y así sucesivamente: el anillo a
distancia `d` tiene `4d` celdas, 60 hasta la distancia 5. En la primera
distancia donde aparece alguna sucursal, la respuesta es el «o» bit a bit
de las máscaras de ese anillo; ahí se para. Los desplazamientos de cada
anillo se listan una vez de antemano. `O(H · W · 60)`, unos 1,4 millones
de comprobaciones.

Las bases retienen H*W máscaras y 60 desplazamientos: O(HW) palabras
con radio cinco fijo. C++/Java/Python/Rust acumulan P bytes de salida;
Rust además una fila de cadenas. Go emite con búfer fijo. Rust conserva los I bytes de entrada. En Python básico el búfer completo es temporal durante la separación. El iterador conserva los tokens de bytes y la cuadrícula guarda los enteros convertidos. Cuando corresponda se añade O(I+P) al espacio máximo por entrada y salida. BFS Python guarda HW etiquetas, HW bytes de distancia y
hasta HW índices de cola más texto de fila: aún O(HW), sin representación
por anillos de offsets.

Detalles a tener en cuenta:

- los tipos se combinan con «o», no se suman: dos sucursales del mismo
  tipo a la distancia mínima cuentan una vez (en `3 0 6` el centro recibe
  `7`, no `9`);
- solo cuenta la distancia mínima, aunque sucursales más lejanas añadirían
  tipos;
- las sucursales a seis calles o más dan `0`, no sus tipos.

Las respuestas se comprobaron con una búsqueda en anchura desde todas las
sucursales a la vez hasta la distancia 5, donde los tipos más cercanos de
un cruce son la unión de los de sus vecinos una capa más cerca, en todas
las pruebas y 40 mapas aleatorios.

## Soluciones optimizadas

C++ y Go usan un arreglo plano de máscaras de 16 bits con un borde de cinco celdas a cero. Los desplazamientos precalculados permiten explorar anillos de Manhattan sin comprobar los límites. Se detienen en el primero cuya unión no es cero.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — mismo tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.

## Notas por lenguaje

Python hace una BFS multiorigen hasta distancia cinco y une las máscaras en empates. La cola FIFO completa cada capa antes de expandir la siguiente. Cada distancia ocupa un byte y cada máscara dos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1121_bruteforce.cpp](1121_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(H·W·60) | AC | 0.031 s | 256 KB | 11279278 |
| [1121_bruteforce.go](1121_bruteforce.go) | Go 1.14 x64 | bruteforce | O(H·W·60) | AC | 0.031 s | 1376 KB | 11279279 |
| [1121_bruteforce.java](1121_bruteforce.java) | Java 1.8 | bruteforce | O(H·W·60) | AC | 0.109 s | 3664 KB | 11279282 |
| [1121_bruteforce.py](1121_bruteforce.py) | Python 3.12 x64 | bruteforce | O(H·W·60) | AC | 0.406 s | 2512 KB | 11279280 |
| [1121_bruteforce.rs](1121_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(H·W·60) | AC | 0.015 s | 628 KB | 11279284 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1121_bruteforce_optimized.cpp](1121_bruteforce_optimized.cpp) | G++ 13.2 x64 | bruteforce | O(H·W·60) | AC | 0.015 s | 160 KB | 11311133 |
| [1121_bruteforce_optimized.go](1121_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(H·W·60) | AC | 0.031 s | 848 KB | 11344195 |
| [1121_bfs_optimized.py](1121_bfs_optimized.py) | Python 3.12 x64 | bfs | O(nm) time and space | AC | 0.109 s | 944 KB | 11331072 |
