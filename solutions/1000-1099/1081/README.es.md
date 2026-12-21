# 1081. La K-ésima cadena binaria sin dos unos seguidos

[Timus 1081](https://acm.timus.ru/problem.aspx?space=1&num=1081) · dificultad 271 · dp

Problema original de Emil Kelevedzhiev, del Torneo de Informática del Festival Matemático de Invierno, Varna 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Considera todas las cadenas de longitud `N` (`0 < N < 44`) formadas por 0
y 1 sin dos unos seguidos, ordenadas lexicográficamente. Imprime la
`K`-ésima (`0 < K < 10^9`), o `-1` si hay menos de `K`.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y `K`.

## Salida

La cadena, o `-1`.

## Evaluación

Se compara exactamente un token y se ignoran los espacios en blanco que lo rodean. Debe contener los N bits, incluidos los ceros iniciales, o ser `-1` si no existe ese rango.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 1
```

Salida:

```
00000
```

## Solución

Sea `count[r]` el número de cadenas válidas de longitud `r`: una cadena
empieza o bien con 0 y cualquier resto válido, o bien con `10` y
cualquier resto válido, así que `count[r] = count[r − 1] + count[r − 2]`
con `count[0] = 1` y `count[1] = 2`, los números de Fibonacci.

La respuesta se construye de izquierda a derecha. Si el carácter anterior
es 1, este debe ser 0. Si no, las cadenas con 0 aquí van primero en el
orden, y hay `count[rest]` de ellas, donde `rest` es el número de
posiciones después de esta (el 0 no restringe el siguiente carácter). Si
`K ≤ count[rest]`, se escribe 0; si no, se resta `count[rest]` a `K` y se
escribe 1. Si desde el principio `K > count[N]`, se imprime `-1`. `O(N)`.

Las bases usan O(N) palabras de conteo y O(N) caracteres de respuesta.
Java compacto usa O(1) palabras de conteo pero conserva O(N) caracteres.
Python compacto usa O(1) variables de conteo y O(N) bits de respuesta
empaquetada más su cadena; no es O(1) espacio total en bits. Rust
optimizado usa 44 celdas fijas y emite bits directamente. Son iterativos;
búferes se cuentan aparte. Con N<=43 el conteo cabe en 32 bits con signo,
aunque las bases nativas usan tipos más amplios y Python enteros sin límite.

Detalles a tener en cuenta:

- count[43] = 1 134 903 170 supera cualquier K permitido: N=43
  siempre tiene respuesta. El mayor conteo cabe en 32 bits con signo;
  se conservan los tipos didácticos más amplios.
- tras un 1 el siguiente carácter es forzoso y `K` no cambia;
- las cadenas se cuentan desde `K = 1`, la cadena de solo ceros.

Las respuestas se comprobaron con la lista ordenada de todas las cadenas
válidas para `N ≤ 20`, y para cadenas más largas calculando de vuelta la
posición de la respuesta con un conteo memorizado.

## Soluciones optimizadas

Java y Python guardan dos conteos consecutivos y recuperan el anterior por resta. Con rangos desde cero, se elige uno al alcanzar el tamaño del bloque que empieza por cero. Tras restar ese tamaño, el rango restante impide elegir otro uno inmediatamente.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Java** — menos tiempo, menos memoria.
- **Python** — menos tiempo, más memoria.
- **Rust** — mismo tiempo, menos memoria.

## Notas por lenguaje

C++ y Go usan la tabla básica. Java llena un arreglo de caracteres. Python empaqueta los bits en un entero y completa la salida hasta N cifras. La versión compacta de Rust guarda 44 conteos de 32 bits sin signo y emite los bits en orden.

La versión optimizada de Python vacía explícitamente el búfer de salida antes de llamar a `os._exit(0)`. Así se omiten la limpieza normal del intérprete y los manejadores de salida. La diferencia de un solo intervalo del reloj no permite separar su efecto del empaquetado de bits y del recuento en sentido inverso.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1081_dp.cpp](1081_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 184 KB | 11343994 |
| [1081_dp.go](1081_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1080 KB | 11344034 |
| [1081_dp.java](1081_dp.java) | Java 1.8 | dp | O(N) | AC | 0.093 s | 1608 KB | 11344036 |
| [1081_dp.py](1081_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.078 s | 372 KB | 11343995 |
| [1081_dp.rs](1081_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 216 KB | 11344037 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1081_dp_optimized.java](1081_dp_optimized.java) | Java 1.8 | dp | O(N) | AC | 0.078 s | 372 KB | 11309292 |
| [1081_dp_optimized.py](1081_dp_optimized.py) | Python 3.12 x64 | dp | O(N) | AC | 0.062 s | 652 KB | 11343980 |
| [1081_dp_optimized.rs](1081_dp_optimized.rs) | Rust 1.75 x64 | dp | O(n) time; O(n) counts | AC | 0.015 s | 60 KB | 11344038 |
