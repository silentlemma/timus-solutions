# 1000. Suma de dos enteros

[Timus 1000](https://acm.timus.ru/problem.aspx?space=1&num=1000) · dificultad 16 · math

Problema original de Pavel Atnashev.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan dos enteros `a` y `b`. Imprime su suma `a + b`.

El problema original no indica cotas para `a` y `b`; en las soluciones con
enteros de tamaño fijo, ambos operandos y su suma deben caber en un entero
con signo de 64 bits.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Dos enteros `a` y `b`, separados por espacios en blanco (un espacio o un salto
de línea).

## Salida

Un entero: `a + b`.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 3
```

Salida:

```
5
```

### Ejemplo 2

Entrada:

```
2000000000 2000000000
```

Salida:

```
4000000000
```

## Solución

Leer los dos números e imprimir su suma. Para operandos de 64 bits, la suma
usa tiempo y espacio `O(1)`; esta es la cota aritmética de las tablas.

Incluyendo la entrada, sea `L` su longitud. Para operandos de 64 bits, leer
e imprimir requiere tiempo `O(L)`. Ambas versiones de Python y la versión
sencilla de Rust conservan toda la entrada y usan espacio `O(L)`; las
versiones que procesan el flujo usan almacenamiento de tamaño constante.
Python también admite enteros mayores: sumar operandos de hasta `D` dígitos
requiere tiempo y espacio `O(D)`, y la conversión decimal añade un coste
que depende del tamaño de los números.

Detalles a tener en cuenta:

- la suma de dos valores que caben en 32 bits puede no caber en 32 bits, por eso
  se usa un tipo de 64 bits para los operandos y el resultado;
- los números se leen como tokens separados por espacios en blanco, así que da
  igual si están en una línea o en dos.

## Soluciones optimizadas

Go mantiene dos operandos int64 y estado numérico constante. Búferes fijos de entrada de 256 bytes y salida de 64 usan syscall.Read/Write, reintentan EINTR, tratan escrituras parciales y reconocen EOF de cero bytes. Se evita la inicialización de fmt/bufio/os.File.

Java analiza los dos números byte a byte desde `System.in` en lugar de `Scanner`.

La variante adicional de Python lee bytes sin decodificar toda la entrada, vacía explícitamente la respuesta y llama a os._exit(0) para omitir la limpieza normal del intérprete. La versión legible conserva E/S habitual y finalización normal.

Rust analiza e imprime enteros con signo mediante el entorno C, evitando cadenas de E/S y formato genérico de Rust. Todas suman los mismos dos enteros; el almacenamiento de entrada se cuenta aparte del estado aritmético constante. Los cambios de entorno y finalización no garantizan una aceleración portable.

En la pareja de Python de las tablas, la entrega optimizada registra menos tiempo, pero más memoria que la básica. Son observaciones de dos ejecuciones reales: no demuestran que los cambios de entrada/salida o terminación causaran esas diferencias ni garantizan una aceleración reproducible.

Las dos implementaciones de Rust tienen el mismo tiempo de comparación tras aplicar el mínimo compartido de 0,015 segundos. La ventaja registrada de la optimizada es la menor memoria; los valores mostrados inferiores a un tic no demuestran por sí solos una aceleración.

## Notas por lenguaje

- **C++**: `long long` y `scanf("%lld %lld")`.
- **Go**: `int64` con `fmt.Scan`, que omite cualquier espacio en blanco.
- **Python**: los enteros tienen precisión arbitraria; leer todos los tokens con `sys.stdin.read().split()` funciona con cualquier distribución en líneas.
- **Java**: la solución sencilla usa `long` y `Scanner`.
- **Rust**: leer toda la entrada en un `String`, dividirla por espacios en blanco y convertir a `i64`.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1000_math.cpp](1000_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 124 KB | 11303840 |
| [1000_math.go](1000_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1060 KB | 11277409 |
| [1000_math.java](1000_math.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 1548 KB | 11277412 |
| [1000_math.py](1000_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 132 KB | 11277410 |
| [1000_math.rs](1000_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.001 s | 228 KB | 11303841 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1000_math_optimized.java](1000_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.046 s | 336 KB | 11303693 |
| [1000_math_optimized.py](1000_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.031 s | 496 KB | 11334930 |
| [1000_math_optimized.rs](1000_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 44 KB | 11334936 |
| [1000_math_optimized.go](1000_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 284 KB | 11334922 |
