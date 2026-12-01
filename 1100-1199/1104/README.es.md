# 1104. La menor base en la que un número es divisible por la base menos uno

[Timus 1104](https://acm.timus.ru/problem.aspx?space=1&num=1104) · dificultad 95 · number_theory

Problema original de Igor Goldberg, del Tetrahedron Team Contest, mayo de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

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
A1A
```

Salida:

```
22
```

## Solución

Como `k ≡ 1 (mod k − 1)`, toda potencia de `k` da resto 1 módulo
`k − 1`, y un número en base `k` tiene el mismo resto que la suma de sus
dígitos: la misma regla que la divisibilidad por 9 en decimal. Así que se
calculan una vez la suma de dígitos `S` y el dígito mayor `m`, y se
prueba `k` desde `max(m + 1, 2)` hasta 36, imprimiendo el primero para el
que `k − 1` divide a `S`. `O(L)` para `L` dígitos.

Las bases conservan O(L) caracteres de entrada; Python/Rust además
materializan O(L) valores de cifras. Suma y búsqueda de base solo
necesitan O(1) palabras. Versiones optimizadas por flujo usan búferes
fijos de 4 KB (64-KB bloques Python): O(1) espacio según L. translate/sum
Python puede crear otro temporal del tamaño de bloque, no del número
entero. La salida es una base acotada o texto fijo.

La revisión actual de 1104_number_theory_optimized.go solo corrige
comentarios: el token calcula suma no negativa de cifras; tratar magnitud
con signo corresponde a writeNumber. La nota de escrituras parciales
queda junto al escritor con búfer. Accepted #11328265
(0.031 s / 812 KB) pertenece a los comentarios anteriores; la revisión
actual espera su propio Accepted exacto. Se conservan algoritmo y base.

Detalles a tener en cuenta:

- la base tiene que superar todos los dígitos, así que la búsqueda empieza
  en `m + 1`;
- en base 2 todo es divisible por 1, así que un número de ceros y unos
  siempre tiene respuesta 2, incluido un `0` solo;
- la suma de dígitos es como mucho `35 · 10^6` y cabe en 32 bits.

Las respuestas se comprobaron convirtiendo la cadena entera en cada base
con los enteros grandes de Python y tomando el resto directamente.

## Soluciones optimizadas

`1104_number_theory_optimized.go`. Conserva la divisibilidad por suma de dígitos: en base b el número coincide con ella módulo b-1. Recorre el token una vez para suma y dígito mayor, inicializado en uno para empezar al menos en base dos. Prueba greatest+1..36 en orden y emite la primera válida o exactamente No solution. Ambas versiones leen bytes sin guardar el número; Rust elimina también el vector de dígitos. L<=10^6 acota la suma a35·10^6, segura en32 bits con signo. Tiempo O(L+36), estado auxiliar O(1) más búferes fijos. os.Stdin.Read/os.Stdout.Write portables y conversión entera directa usan búferes fijos de entrada y salida de 4096 bytes. Se atienden escrituras parciales antes de reutilizar el búfer de salida. Se conserva la fuente sencilla original con Accepted.

Frente a `1104_number_theory.go`: tiempo 0.031 s → 0.031 s; memoria 6608 KB → 812 KB.

`1104_number_theory_optimized.rs`. Conserva la divisibilidad por suma de dígitos: en base b el número coincide con ella módulo b-1. Recorre el token una vez para suma y dígito mayor, inicializado en uno para empezar al menos en base dos. Prueba greatest+1..36 en orden y emite la primera válida o exactamente No solution. Ambas versiones leen bytes sin guardar el número; Rust elimina también el vector de dígitos. L<=10^6 acota la suma a35·10^6, segura en32 bits con signo. Tiempo O(L+36), estado auxiliar O(1) más búferes fijos. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1104_number_theory.rs`: tiempo 0.015 s → 0.031 s; memoria 7048 KB → 60 KB.

Las soluciones optimizadas (C++, Java, Python) nunca guardan la línea de
hasta `10^6` cifras: leen la entrada en trozos de 4 KB (64 KB en Python) y
suman las cifras sobre la marcha, así que la memoria se mantiene pequeña sea
cual sea la longitud. Python convierte un trozo entero en valores de cifras
de una vez con `bytes.translate` y lo suma con `sum`, sin un bucle en Python
sobre los caracteres. C++: 0.015 s en lugar de 0.093 s y 96 KB en lugar
de 2640 KB; Java: 372 KB en lugar de 5448 KB, con el mismo tiempo;
Python: 0.109 s en lugar de 0.265 s y 588 KB en lugar de 17808 KB.

## Notas por lenguaje

Las notas del 18 de noviembre de 2026 son una instantánea histórica.
Hoy se excluyen tiempos rivales bajo 0.015 s antes de elegir cohorte;
nuestros tiempos menores solo se elevan para comparar. Se conservan
pares Accepted originales y se usa la política común actual.

`1104_number_theory_optimized.go`: la caché actual sí tiene rivales y
confirma admisión por puesto temporal ordinario bajo 1 MiB para el
Accepted anterior. Ahorrar memoria es una medición, no otra regla.
La revisión de comentarios actual aún necesita su propio Accepted.

`1104_number_theory_optimized.rs`: ahora hay rivales elegibles que
confirman puesto temporal ordinario bajo 1 MiB. La reducción medida
de memoria no es otra regla de admisión.

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md):
puestos top diez/top 15% o referencia pequeña del compilador exacto
cuando corresponde; bajo 1 MiB solo tiempo. Mejorar 30% o una meta
aparte de primer puesto no da admisión. Se conservan bases significativas
sin asteriscos de objetivos de optimización.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1104_number_theory.cpp](1104_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(L) | AC | 0.093 s | 2640 KB | 11279172 |
| [1104_number_theory.go](1104_number_theory.go) | Go 1.14 x64 | number_theory | O(L) | AC | 0.031 s | 6608 KB | 11279173 |
| [1104_number_theory.java](1104_number_theory.java) | Java 1.8 | number_theory | O(L) | AC | 0.109 s | 5448 KB | 11279175 |
| [1104_number_theory.py](1104_number_theory.py) | Python 3.12 x64 | number_theory | O(L) | AC | 0.265 s | 17808 KB | 11279174 |
| [1104_number_theory.rs](1104_number_theory.rs) | Rust 1.75 x64 | number_theory | O(L) | AC | 0.015 s | 7048 KB | 11279176 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1104_number_theory_optimized.cpp](1104_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(L) | AC | 0.015 s | 96 KB | 11303551 |
| [1104_number_theory_optimized.java](1104_number_theory_optimized.java) | Java 1.8 | number_theory | O(L) | AC | 0.109 s | 372 KB | 11303552 |
| [1104_number_theory_optimized.py](1104_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(L) | AC | 0.109 s | 588 KB | 11303553 |
| [1104_number_theory_optimized.go](1104_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(L+36) | AC | 0.031 s | 808 KB | 11330995 |
| [1104_number_theory_optimized.rs](1104_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(L+36) | AC | 0.031 s | 60 KB | 11325127 |
