# 1068. La suma de todos los enteros entre 1 y N

[Timus 1068](https://acm.timus.ru/problem.aspx?space=1&num=1068) · dificultad 37 · math

Problema original de la ronda de prueba del concurso regional ACM ICPC del noreste de Europa 2000–2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se da un entero `N` con `|N| ≤ 10000`. Imprime la suma de todos los
enteros entre 1 y `N`, ambos incluidos.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

`N`.

## Salida

La suma.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
-4
```

Salida:

```
-9
```

## Solución

Los números entre 1 y `N` forman un intervalo de `|N − 1| + 1` números,
esté `N` al lado que esté de 1. La suma de un intervalo es su longitud por
la media de sus extremos, `(1 + N) / 2`. El producto
`(1 + N) · (|N − 1| + 1)` siempre es par: si `N ≤ 0` sus dos factores suman
un número impar, y si no son `N + 1` y `N`, así que la división es exacta.
`O(1)`.

Detalles a tener en cuenta:

- `N` puede ser cero o negativo: entonces el intervalo va de `N` hasta 1, y
  `N(N + 1)/2` da una respuesta errónea, por ejemplo 0 en lugar de 1 para
  `N = 0`;
- la suma, de magnitud cercana a 5·10^7, cabe en 32 bits con signo.
  Java optimizado también multiplica en int: producto intermedio de
  magnitud menor que 1.01·10^8. Se conserva la aritmética didáctica más
  amplia; Python usa enteros sin límite.

Las respuestas se comprobaron sumando los números uno a uno.

## Soluciones optimizadas

**Java.** Conserva la suma inclusiva (1+N)*(abs(N-1)+1)/2, también con cero y N negativo. Para |N|<=10000 el producto intermedio cabe en int. El analizador decimal sustituye Scanner.nextInt() de la versión didáctica y recarga bloques de 256 bytes. Un búfer de salida de 128 bytes y un arreglo de dígitos reutilizable sustituyen el formato decimal general. Trabajo aritmético y espacio auxiliar O(1); conserva la base legible.

**Go.** Mantiene progresión inclusiva de 1 a N: (abs(N−1)+1)(N+1)/2 en int64 cubre N positivo, cero y negativo sin bucle. Buffers acotados de entrada de 256 bytes y salida de 64 usan syscall.Read/Write de Go 1.14, reintentan EINTR/escrituras parciales y tratan EOF de cero bytes. Sustituye la lectura y escritura con formato de la versión didáctica basada en fmt por llamadas al sistema y búferes de bytes fijos. Pruebas Linux y compilación cruzada Windows validan funcionamiento y compatibilidad de construcción. Se conserva fuente didáctica legible.

**Python.** Conserva (1+N)*(abs(N-1)+1)//2 para la progresión, incluidos cero y N negativos. Lee el entero acotado de bytes crudos en vez de input(), sin llamada envolvente. Con |N|<=10000 el tiempo y espacio aritméticos siguen siendo O(1). El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

## Notas por lenguaje

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md),
sin meta propia de primer puesto ni regla de mejora del 30%. Bajo 1 MiB
solo se compara tiempo. La caché confirma Java/Go optimizados y Python
simple; PyPy optimizado aún falla su tiempo y conserva asterisco.
Ahorrar memoria por sí solo no basta.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1068_math.cpp](1068_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11278883 |
| [1068_math.go](1068_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1072 KB | 11278886 |
| [1068_math.java](1068_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1568 KB | 11278891 |
| [1068_math.py](1068_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 448 KB | 11278889 |
| [1068_math.rs](1068_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 240 KB | 11278892 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1068_math_optimized.java](1068_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 380 KB | 11335544 |
| [1068_math_optimized.py](1068_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.109 s | 196 KB | 11324832 |
| [1068_math_optimized.go](1068_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 260 KB | 11325649 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.
