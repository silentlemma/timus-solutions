# 1104. La menor base en la que un número es divisible por la base menos uno

[Timus 1104](https://acm.timus.ru/problem.aspx?space=1&num=1104) · dificultad 95 · number_theory

Problema original de Igor Goldberg, del Tetrahedron Team Contest, mayo de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un número está escrito con los dígitos `0`–`9` y las letras `A`–`Z`
(`A` = 10, …, `Z` = 35), como mucho `10^6` de ellos. Halla la menor base
`k`, `2 ≤ k ≤ 36`, en la que esta cadena es un número válido divisible
por `k − 1`. Imprime `No solution.` si no la hay.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea con los dígitos.

## Salida

`k` en decimal, o `No solution.`

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
B2B
```

Salida:

```
13
```

## Solución

Como `k ≡ 1 (mod k − 1)`, toda potencia de `k` es congruente con 1 módulo
`k − 1`, y un número en base `k` tiene el mismo resto que la suma de sus
dígitos: la misma regla que la divisibilidad por 9 en decimal. Así que se
calculan una vez la suma de dígitos `S` y el dígito mayor `m`, y se
prueba `k` desde `max(m + 1, 2)` hasta 36, imprimiendo el primero para el
que `k − 1` divide a `S`. `O(L)` para `L` dígitos.

Las bases guardan O(L) entrada; Python/Rust materializan dígitos. Suma y búsqueda de base necesitan O(1) palabras aritméticas. Las alternativas C++/Go/Java usan búferes fijos de4KB; Python bloques de64KB y posibles temporales translate/sum del tamaño del bloque. No guardan el número completo: O(1) estado/búferes respecto a L, salida acotada.

El lector Go optimizado suma valores de dígitos no negativos. La conversión de magnitud con signo pertenece al auxiliar genérico de salida; el escritor maneja escrituras parciales. La tabla identifica el Accepted del código actual. Se conservan el algoritmo y la base legible.

Detalles a tener en cuenta:

- la base tiene que superar todos los dígitos, así que la búsqueda empieza
  en `max(m + 1, 2)`;
- en base 2 todo es divisible por 1, así que un número de ceros y unos
  siempre tiene respuesta 2, incluido un `0` solo;
- la suma de dígitos es como mucho `35 · 10^6` y cabe en 32 bits.

Las respuestas se comprobaron convirtiendo la cadena entera en cada base
con los enteros grandes de Python y tomando el resto directamente.

## Soluciones optimizadas

Go obtiene suma y máximo en un recorrido y prueba bases desde `max(2, m + 1)` hasta 36, donde `m` es el dígito máximo; cada base se comprueba por la divisibilidad de la suma de dígitos entre base-1. Usa E/S portable y búferes fijos de4096 bytes, completando escrituras parciales. Para L<=10^6 la suma no supera35*10^6: O(L+36) tiempo y O(1) estado. Rust legible conserva entrada completa y vector de dígitos.

Las soluciones optimizadas (C++, Java, Python) nunca guardan la línea de
hasta `10^6` cifras: leen la entrada en trozos de 4 KB (64 KB en Python) y
suman las cifras sobre la marcha, así que la memoria se mantiene pequeña sea
cual sea la longitud. Python convierte un trozo entero en valores de cifras
de una vez con `bytes.translate` y lo suma con `sum`, sin un bucle en Python
sobre los caracteres..

## Notas por lenguaje

Las notas del 18 de noviembre de 2026 son una instantánea histórica.
Hoy se excluyen tiempos rivales bajo 0.015 s antes de elegir cohorte;
nuestros tiempos menores solo se elevan para comparar. Se conservan
pares Accepted originales y se usa la política común actual.

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md): puestos top diez/top 15% o referencia pequeña del compilador exacto cuando corresponde; bajo 1 MiB solo tiempo. Se conservan bases significativas sin asteriscos de objetivos de optimización.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1104_number_theory.cpp](1104_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(L) | AC | 0.093 s | 2640 KB | 11279172 |
| [1104_number_theory.go](1104_number_theory.go) | Go 1.14 x64 | number_theory | O(L) | AC | 0.031 s | 6608 KB | 11279173 |
| [1104_number_theory.java](1104_number_theory.java) | Java 1.8 | number_theory | O(L) | AC | 0.109 s | 5448 KB | 11279175 |
| [1104_number_theory.py](1104_number_theory.py) | Python 3.12 x64 | number_theory | O(L) | AC | 0.265 s | 17808 KB | 11279174 |
| [1104_number_theory.rs](1104_number_theory.rs) | Rust 1.75 x64 | number_theory | O(L) | AC | 0.015 s | 7048 KB | 11279176 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1104_number_theory_optimized.cpp](1104_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(L) | AC | 0.015 s | 96 KB | 11303551 |
| [1104_number_theory_optimized.java](1104_number_theory_optimized.java) | Java 1.8 | number_theory | O(L) | AC | 0.109 s | 372 KB | 11303552 |
| [1104_number_theory_optimized.py](1104_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(L) | AC | 0.109 s | 588 KB | 11303553 |
| [1104_number_theory_optimized.go](1104_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(L+36) | AC | 0.031 s | 808 KB | 11340107 |
