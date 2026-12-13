# 1209. Las cifras de 1, 10, 100, 1000 escritos seguidos

[Timus 1209](https://acm.timus.ru/problem.aspx?space=1&num=1209) · dificultad 34 · math

Problema original de Alexey Lakhtin, del USU Open Collegiate Programming Contest, octubre de 2002, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se escriben las potencias de diez una tras otra: `110100100010000…`.
Para hasta 65535 posiciones `1 ≤ K < 2³¹`, hay que imprimir la cifra de
cada posición.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero `1 ≤ N ≤ 65535`. Cada una de las siguientes `N` líneas contiene una posición entera `1 ≤ K ≤ 2³¹ − 1`.

## Salida

Las `N` cifras separadas por espacios.

## Evaluación

`tests/tests.json` usa `tokens`: compara los N dígitos en orden ignorando espacios y saltos de línea; fallan tokens extra o ausentes. El ejemplo propio incluye ambos dígitos e inicios de bloques adyacentes. Los demás casos cubren máximo de consultas, discriminantes grandes, repeticiones, todas las posiciones pequeñas y tramos largos de ceros.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
1
2
3
4
10
11
15
16
```

Salida:

```
1 1 0 1 0 1 0 1
```

## Solución

La `m`-ésima potencia escrita es `10^(m−1)`, que ocupa `m` cifras, así
que empieza en la posición `1 + (1 + 2 + … + (m − 1)) = 1 + m(m − 1)/2`,
y ahí está su único 1. La posición `K` tiene un 1 exactamente cuando
`K − 1 = m(m − 1)/2` para algún `m`, es decir, cuando
`8(K − 1) + 1 = (2m − 1)²` es un cuadrado perfecto. `O(1)` por posición.

Para todas las consultas, la aritmética requiere `O(N)` tiempo con los enteros acotados. Sea `I` la longitud de entrada en bytes. C++ y Java sencillos guardan `O(N)` caracteres de respuesta; Go sencillo procesa un flujo con búferes de biblioteca acotados. Python y Rust sencillos retienen toda la entrada y usan `O(I + N)` espacio. C++ y Rust optimizados usan búferes acotados; Python optimizado usa bloques de entrada/salida de 4096 bytes y un token incompleto, también acotado para posiciones válidas. Esta memoria se cuenta aparte de la aritmética `O(1)` por consulta.

Detalles a tener en cuenta:

- `8(K − 1) + 1` llega a unos `1.7·10¹⁰`, más de 32 bits;
- el discriminante es menor que `2^34` y se representa exactamente en binary64;
  una raíz correctamente redondeada no cruza una frontera entera en este rango.
  La corrección entera conservada es defensiva; la prueba exacta del cuadrado decide.

Las respuestas se compararon con una solución escrita aparte en todas
las posiciones de 1 a 65535, en posiciones aleatorias y en posiciones
junto a los unos.

## Soluciones optimizadas

**Python.** Conserva la prueba exacta isqrt: K se selecciona si 8*(K-1)+1 es cuadrado perfecto. Lee bloques de 4096 bytes conservando el token incompleto. Añade dígito y separador juntos a bytearray y vacía a los 4096 bytes, sin acumular consultas ni respuestas completas. Añade el salto final incluso con un bloque exactamente lleno. Enteros acotados dan O(N) trabajo aritmético y búferes limitados, sin redondeo flotante ni tabla de respuestas. Escritura directa y os._exit(0) dentro de main.

El fuente C++ optimizado conserva la raíz flotante corregida y las comparaciones enteras exactas. Ahora analiza mediante un búfer `fread` de 16 KB y emite pares cifra/separador con un búfer `fwrite` de 4 KB, en lugar de la entrada con `scanf` y la cadena completa de respuesta impresa con `fputs` de la versión básica conservada. Los tokens pueden cruzar recargas; no se guarda toda la respuesta. Aritmética y orden no cambian: O(N) para posiciones de longitud acotada y O(B) para búferes fijos. Las ejecuciones individuales no aíslan una aceleración causal. Rust conserva su entrada de 1 KB y `BufWriter`.

## Notas por lenguaje

- Python usa `math.isqrt`, que es exacta; los demás lenguajes corrigen la raíz en coma flotante con comparaciones enteras.

Las implementaciones sencillas de Go y Java ya cumplen los criterios de rendimiento y sirven para ambos papeles. C++, Python y Rust conservan versiones optimizadas distintas junto a sus bases legibles.

Comparaciones de pares con el mínimo de tiempo compartido: C++: menores tiempo y memoria registrados; Python: menores tiempo y memoria registrados; Rust: igual tiempo de comparación y menor memoria registrada. Estas observaciones justifican los papeles conservados; el análisis y salida especializados añaden detalles de implementación, y ejecuciones aisladas no demuestran una aceleración causal reproducible.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1209_math.cpp](1209_math.cpp) | G++ 13.2 x64 | math | O(N) time; O(N) output | AC | 0.062 s | 388 KB | 11283621 |
| [1209_math.go](1209_math.go) | Go 1.14 x64 | math | O(N) time; bounded I/O buffers | AC | 0.062 s | 2664 KB | 11283625 |
| [1209_math.java](1209_math.java) | Java 1.8 | math | O(N) time; O(N) output | AC | 0.062 s | 1372 KB | 11283627 |
| [1209_math.py](1209_math.py) | Python 3.12 x64 | math | O(N) time; O(I + N) space | AC | 0.125 s | 6556 KB | 11283626 |
| [1209_math.rs](1209_math.rs) | Rust 1.75 x64 | math | O(N) time; O(I + N) space | AC | 0.015 s | 3160 KB | 11283628 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1209_math_optimized.cpp](1209_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) time; bounded I/O buffers | AC | 0.015 s | 96 KB | 11340794 |
| [1209_math_optimized.py](1209_math_optimized.py) | Python 3.12 x64 | math | O(N) time; bounded I/O buffers | AC | 0.078 s | 780 KB | 11335137 |
| [1209_math_optimized.rs](1209_math_optimized.rs) | Rust 1.75 x64 | math | O(N) time; bounded I/O buffers | AC | 0.015 s | 188 KB | 11303961 |
