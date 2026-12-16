# 1491. Totales tras sumas en intervalos inclusivos

[Timus 1491](https://acm.timus.ru/problem.aspx?space=1&num=1491) · dificultad 203 · prefix_sums

Problema original de Alexander Toropov, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `2 ≤ N ≤ 100000` posiciones con total inicial cero. La operación
0 da `c` monedas a cada posición `a..b`, inclusive; después hay otra
operación por cada `i = 1..N`. Siempre `1 ≤ a ≤ b ≤ N`, `1 ≤ c ≤ 10000`.
La operación `i` excluye su posición (`a_i > i` o `b_i < i`); la operación
0 no tiene esa restricción. Obtenga los totales finales. No se descuenta
ningún coste a las posiciones. Tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

`N`, la terna inicial `a b c`, y después las otras `N` ternas en orden.

## Salida

Los `N` totales en orden de posición, separados por espacios.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
2 3 4
2 2 7
1 1 5
1 2 1
```

Salida:

```
6 12 4
```

### Ejemplo 2

Entrada:

```
5
1 5 2
2 4 7
3 5 3
1 2 8
1 3 1
2 4 4
```

Salida:

```
11 22 17 16 5
```

## Solución

Inicializamos un arreglo de diferencias de `N + 2` celdas.
En cada una de las `N + 1` operaciones sumamos `c` en `a` y restamos
`c` en `b + 1`; las sumas prefijas de `1..N` dan los totales.

Una operación aporta `+c` al prefijo `j` cuando `j ≥ a`, y después
`−c` cuando `j ≥ b + 1`: exactamente `c` dentro de `a ≤ j ≤ b` y cero
fuera. Sumar estas identidades prueba el algoritmo. La celda `N + 1`
permite terminar un intervalo en `N`, pero no se imprime. Hay que incluir
la operación inicial; excluir el regalo propio no cambia las sumas.

## Soluciones optimizadas

Cada operación cambia una celda de diferencias como máximo en c en valor absoluto. Incluso durante las actualizaciones, el valor absoluto no supera la suma de todos los importes, a lo sumo (N+1)·10000 ≤ 1000010000. Cada total corriente suma un subconjunto de los importes. Ambos caben en enteros de 32 bits con signo.

Las celdas más pequeñas ahorran espacio. C++ y Java procesan bytes y gestionan la salida en bloques de 4 y 16 KiB respectivamente. Java reserva once bytes por campo para diez dígitos y un separador. Go reduce el búfer de entrada a 4 KiB. Python usa un arreglo compacto de enteros con signo, lee por líneas y escribe grupos de 1024 totales. Si quedan más valores después de un grupo completo, añade un espacio.

## Notas por lenguaje

Todas las versiones usan O(N) tiempo y O(N) espacio. En Rust basta la versión básica. Las cuatro alternativas reducen la memoria medida. C++, Go y Python también reducen el tiempo registrado, mientras que Java empata con su versión básica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1491_prefix_sums.cpp](1491_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N) | AC | 0.187 s | 980 KB | 11287189 |
| [1491_prefix_sums.go](1491_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(N) | AC | 0.031 s | 4540 KB | 11287190 |
| [1491_prefix_sums.java](1491_prefix_sums.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.109 s | 8872 KB | 11287195 |
| [1491_prefix_sums.py](1491_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(N) | AC | 0.328 s | 35944 KB | 11287194 |
| [1491_prefix_sums.rs](1491_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N) | AC | 0.046 s | 9428 KB | 11287196 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1491_prefix_sums_optimized.cpp](1491_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(N) | AC | 0.031 s | 516 KB | 11341565 |
| [1491_prefix_sums_optimized.go](1491_prefix_sums_optimized.go) | Go 1.14 x64 | prefix_sums | O(N) | AC | 0.015 s | 2964 KB | 11341587 |
| [1491_prefix_sums_optimized.java](1491_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.109 s | 824 KB | 11341564 |
| [1491_prefix_sums_optimized.py](1491_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N) | AC | 0.25 s | 1124 KB | 11341567 |
