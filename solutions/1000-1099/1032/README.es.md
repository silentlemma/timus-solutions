# 1032. Elegir números cuya suma sea múltiplo de N

[Timus 1032](https://acm.timus.ru/problem.aspx?space=1&num=1032) · dificultad 302 · prefix_sums, math

Problema original del III Campeonato Universitario por Equipos de Programación de los Urales, 1999.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados `N` enteros positivos (`1 ≤ N ≤ 10 000`, cada uno como mucho 15 000,
con repeticiones posibles), elige uno o más cuya suma sea divisible entre
`N`. Si no hay tal elección, imprime 0.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego los `N` números, uno por línea.

## Salida

Imprima la cantidad elegida en la primera línea y cada valor en una línea aparte, en cualquier orden. Si no hay solución, imprima 0.

## Evaluación

El verificador exige un entero decimal por línea. Comprueba que la cantidad sea positiva, que coincida con el número de valores, que se respeten las multiplicidades disponibles y que la suma sea divisible por N. El argumento de los prefijos garantiza una solución.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
3
8
6
1
```

Salida:

```
1
8
```

### Ejemplo 2

Entrada:

```
1
15000
```

Salida:

```
1
15000
```

## Solución

**Siempre existe una elección**, e incluso puede ser un bloque de números
consecutivos. Mira las `N + 1` sumas prefijas `S_0 = 0, S_1, ..., S_N`
módulo `N`. Toman como mucho `N` valores distintos, así que por el
**principio del palomar** dos coinciden, `S_i ≡ S_j (mod N)` con `i < j`;
entonces `a_{i+1} + ... + a_j = S_j - S_i` es múltiplo de `N`.

Se recorren los números manteniendo la suma prefija módulo `N` y la primera
posición en que apareció cada resto (el resto 0 en la posición 0). El primer
resto repetido da el bloque. `O(N)`.

En Python básico el tiempo lineal supone un coste amortizado esperado constante por operación de diccionario. Con un número lineal de sondeos por operación la cota conservadora es O(N²). La versión optimizada de Python usa el resto como índice de un arreglo.

Las bases guardan `O(N)` valores y primeras posiciones de restos,
incluidas copias del testigo o salida acumulada. Python y Rust también
leen toda la entrada, añadiendo `O(I)` para prepararla, siendo `I` su
longitud en bytes. Leer en flujo no elimina los `O(N)` valores necesarios
para imprimir el testigo.

Así que la respuesta 0 nunca hace falta.

Detalles a tener en cuenta:

- el resto 0 debe darse por «visto» en la posición 0, para encontrar un
  prefijo que ya sea múltiplo de `N`;
- en la salida van los valores, no sus posiciones;
- `N = 1`: cualquier número sirve.

## Soluciones optimizadas

Se guarda la primera posición de cada resto de prefijo. Al repetirse, el tramo desde la posición siguiente a la guardada hasta la actual es no vacío. Python guarda posiciones y valores en enteros de 16 bits sin signo. Con N≤10000 y valores de hasta 15000 caben incluso las posiciones desplazadas. Cero indica ausencia y uno el prefijo vacío. La salida en bloques de hasta 512 valores limita las cadenas temporales.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Python** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

Java usa E/S numérica con búfer. Rust analiza dígitos ASCII directamente y acumula el resultado en una cadena. Ambos usan O(N) entradas de arreglos. Rust conserva además el texto de entrada y Python divide una línea cada vez.

La versión optimizada de Python vacía explícitamente el búfer de salida antes de llamar a `os._exit(0)`. Así se reduce el trabajo al terminar, pero se omiten la limpieza normal y los manejadores de salida. El tiempo refleja todos los cambios juntos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1032_prefix_sums.cpp](1032_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N) | AC | 0.015 s | 232 KB | 11278431 |
| [1032_prefix_sums.go](1032_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(N) | AC | 0.031 s | 1368 KB | 11278432 |
| [1032_prefix_sums.java](1032_prefix_sums.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.156 s | 944 KB | 11278435 |
| [1032_prefix_sums.py](1032_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(N) expected, O(N²) worst case | AC | 0.093 s | 2608 KB | 11278433 |
| [1032_prefix_sums.rs](1032_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N) | AC | 0.046 s | 464 KB | 11278437 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1032_prefix_sums_optimized.py](1032_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N) time; O(N) storage + bounded output chunk | AC | 0.078 s | 824 KB | 11344049 |
| [1032_prefix_sums_optimized.java](1032_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.109 s | 592 KB | 11325005 |
| [1032_prefix_sums_optimized.rs](1032_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(N) | AC | 0.031 s | 456 KB | 11328489 |
