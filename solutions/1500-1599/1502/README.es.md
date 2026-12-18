# 1502. Sumar valores de todas las fichas

[Timus 1502](https://acm.timus.ru/problem.aspx?space=1&num=1502) · dificultad 74 · math

Problema original del folclore, preparado por Stanislav Vasiliev, del cuarto de final de Ekaterimburgo del XXXI ACM ICPC, 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un juego de dominó tiene una ficha por cada par no ordenado de números
de puntos de 0 a N (1 ≤ N ≤ 10000), dobles incluidos. Hay que hallar el
total de puntos del juego.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

N.

## Salida

El total de puntos.

## Comprobación

El ejecutor exact normaliza CRLF y CR a LF al leer salida esperada y real, elimina blancos finales de cada texto completo y compara literalmente el resto. Blancos iniciales, espacios internos y tokens extra siguen siendo significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
```

Salida:

```
60
```

## Solución

Se cuenta cuántas veces aparece cada valor en un extremo. Un valor v
está en un extremo de cada ficha v–w con w ≠ v, que son N fichas, y en
los dos extremos del doble v–v: N + 2 extremos en total. Así que los
puntos suman (N + 2)·(0 + 1 + … + N) = (N + 2)·N·(N + 1)/2. `O(1)`.

Detalles a tener en cuenta:

- el doble cuenta su valor dos veces (prueba 02);
- para N = 10⁴ la respuesta ronda 5·10¹¹ y necesita 64 bits
  (prueba 04).

## Soluciones optimizadas

versión optimizada en Python. Conserva fórmula exacta N(N+1)(N+2)/2, divide producto par N(N+1) antes de multiplicar. Lee/escribe descriptores binarios directamente al nivel de módulo, sin imports ni salida anticipada explícita. Sin tabla ni flotantes. N≤10000 implica trabajo aritmético constante y enteros acotados; conserva fórmula didáctica.

La alternativa Java conserva la fórmula y analiza dígitos directamente de System.in en vez de Scanner. Su aritmética entera amplia cubre todo el rango.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

versión optimizada en Rust evalúa la misma fórmula cerrada N(N+1)(N+2)/2 con aritmética acotada de 64 bits. Lee bytes, analiza el entero y escribe un resultado decimal en un búfer fijo. Tiempo y estado aritmético O(1) con N<=10000; los bytes retenidos se cuentan aparte. Se conserva la fórmula Rust sencilla.

## Notas por lenguaje

Todas usan la misma fórmula. Las docentes nativas usan aritmética de 64 bits y Python enteros de tamaño acotado en este dominio. El análisis Java, I/O especializado Go y salida decimal Rust cambian costes constantes, no la matemática. Python optimizado evalúa la fórmula al nivel de módulo con descriptores binarios.

Tras aplicar el mínimo compartido de 0,015 segundos, ambas entregas Rust tienen el mismo tiempo de comparación. La optimizada registra menos memoria, lo que justifica su papel; el tiempo bruto inferior a un tic no demuestra aceleración.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1502_math.cpp](1502_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11333860 |
| [1502_math.go](1502_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11333024 |
| [1502_math.java](1502_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1564 KB | 11333864 |
| [1502_math.py](1502_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 448 KB | 11333859 |
| [1502_math.rs](1502_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 228 KB | 11333940 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1502_math_optimized.java](1502_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 308 KB | 11333863 |
| [1502_math_optimized.py](1502_math_optimized.py) | Python 3.12 x64 | math | O(1) bounded arithmetic | AC | 0.062 s | 284 KB | 11327845 |
| [1502_math_optimized.go](1502_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 940 KB | 11333858 |
| [1502_math_optimized.rs](1502_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.001 s | 200 KB | 11335730 |
