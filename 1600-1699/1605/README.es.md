# 1605. La sucesión diabólica

[Timus 1605](https://acm.timus.ru/problem.aspx?space=1&num=1605) · dificultad 606 · math

Problema original de Alexander Ipatov, del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

x₀ = 0, x₁ = 1 y xₙ = (xₙ₋₁ + xₙ₋₂)/2. Para 2 ≤ n ≤ 100000, ¿con cuántos
seises empieza la expansión decimal de xₙ tras la coma? Por ejemplo,
x₆ = 0.65625 empieza con uno.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Un entero n, 2 ≤ n ≤ 100000.

## Salida

El número de seises iniciales.

## Comprobación

Las pruebas locales usan `judging: exact`: comparan los textos real y esperado tras quitar los blancos finales con `rstrip()`. Se rechazan espacios iniciales, tokens extra, ceros iniciales u otro número; se ignoran espacios y saltos finales. Se imprime el recuento entero, incluido 0 cuando la primera cifra fraccionaria no es 6. No se usa tolerancia de coma flotante ni un testigo alternativo.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
1
```

## Solución

La recurrencia tiene raíces características 1 y −1/2, y los valores
iniciales dan xₙ = 2/3 − (−1)ⁿ·(2/3)·2⁻ⁿ. Como 2/3 = 0.666…, todo depende
de lo lejos que esté xₙ de ese valor y de qué lado.

Un número empieza con al menos k seises cuando está en
[0.6…6, 0.6…6 + 10⁻ᵏ) con k seises, es decir, entre 2/3 − (2/3)·10⁻ᵏ y
2/3 + (1/3)·10⁻ᵏ. Para n par, xₙ queda por debajo de 2/3 en (2/3)·2⁻ⁿ,
así que conserva k seises mientras 10ᵏ ≤ 2ⁿ. Para n impar queda por
encima en lo mismo, así que los conserva mientras 2·10ᵏ < 2ⁿ, es decir,
10ᵏ ≤ 2ⁿ⁻¹ (la igualdad es imposible para n ≥ 2). En ambos casos la
respuesta es ⌊m·log₁₀ 2⌋ con m = n o n − 1, uno menos que el número de
cifras decimales de 2ᵐ: `O(1)`.

La fórmula se contrastó con la expansión decimal de las fracciones
exactas para n < 200 y con el número de cifras de 2ᵐ.

Detalles a tener en cuenta:

- el lado importa: x₃ = 0.75 no tiene seises iniciales y x₄ = 0.625 tiene
  uno, así que los n impares usan 2ⁿ⁻¹ en vez de 2ⁿ;
- m·log₁₀ 2 puede acercarse a un entero, pero para n hasta 10⁵ nunca a
  menos de 1,5·10⁻⁵ (n = 28738), mucho más que el error de redondeo de un
  double (pruebas 08 a 10);
- simular xₙ en coma flotante pierde la diferencia con 2/3 tras unos 50
  pasos, mucho antes de n = 100000.

## Soluciones optimizadas

Java usa aritmética entera y una aproximación de punto fijo de log₁₀ 2. La aproximación da el redondeo hacia abajo exacto para todas las entradas válidas. El envío 11318297 tardó 0,109 s y usó 316 KB.

La aproximación trunca log₁₀ 2 a 12 decimales. Al multiplicar por m ≤ 10⁵, el error es menor que 10⁻⁷ y queda por debajo de la distancia al entero más cercano indicada arriba.

Python usa aritmética entera y una aproximación de punto fijo de log₁₀ 2. La aproximación da el redondeo hacia abajo exacto para todas las entradas válidas. El envío 11318410 tardó 0,078 s y usó 404 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321853 · Go 1.14 x64 №11322280 · Java 1.8 №11322281 · Python 3.12 x64 №11322282 · Rust 1.75 x64 №11322283.

Go usa una aproximación del logaritmo en punto fijo que conserva el redondeo hacia abajo en todo el rango de entrada. Reutiliza el búfer de entrada para escribir la respuesta. Go 1.14 x64, envío 11322854. Tiempo 0,031 → 0,031 s, memoria 1060 → 284 KB.

Rust lee el entero ordinario n cifra a cifra en un u64 mediante un búfer de 64 bytes del runtime de C. Borra el bit inferior para obtener m, multiplica por la constante almacenada 301029995663 y divide entre 1000000000000. La entrada no contiene un decimal escalado: la escala de punto fijo pertenece solo a la constante del logaritmo. La entrada de C y un array de salida de seis bytes evitan inicializar la E/S estándar de Rust. Rust 1.75 x64, envío 11323310. Tiempo 0,015 → 0,031 s, memoria 244 → 48 KB.

## Notas de lenguaje

Las cinco versiones didácticas usan la misma fórmula cerrada y log 10 en coma flotante; C++, Go, Python y Rust ya cumplen los criterios actuales según la caché. La versión didáctica de Java se conserva por claridad; su variante entera aporta la cobertura válida de Java. Los cuatro archivos optimizados cumplen. Se aplica la política común a todos los lenguajes: con memoria medida estrictamente menor que 1024 KB solo cuenta el tiempo; Go didáctico usa 1060 KB y compara ambas métricas. Los pares de tiempo y memoria anteriores son observaciones Accepted, no una garantía de que menos memoria implique mayor velocidad.

Java lee cifras ASCII con System.in.read(); Go usa syscall.Read y un array de 16 bytes reutilizado para salida; Python lee bytes de fd 0; Rust emplea las llamadas de C descritas arriba. Todos analizan el entero n. Cada archivo optimizado calcula `(n & ~1) * 301029995663 / 1000000000000` mediante división entera y la sintaxis de borrado de bit de su lenguaje. El producto máximo 30102999566300000 cabe en un entero con signo de 64 bits, y la respuesta máxima 30102 tiene cinco cifras.

La aritmética tarda O(1) y usa espacio auxiliar O(1) con los límites dados y valores de tamaño fijo. Para texto de longitud I, la lectura tarda O(I); Python y Rust didáctico conservan O(I) entrada, mientras que los búferes de Go/Rust optimizados y el bucle de lectura de Java usan espacio fijo. O(1) en las tablas describe el cálculo matemático, no un flujo de entrada ilimitado. Se verificó el suelo de forma independiente con potencias exactas de dos para los 50000 exponentes pares válidos y con fracciones exactas de la recurrencia para 2 ≤ n < 200. Los nueve archivos fuente y sus vínculos con Accepted se conservan.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1605_math.cpp](1605_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11321853 |
| [1605_math.go](1605_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11322280 |
| [1605_math.java](1605_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1572 KB | 11322281 |
| [1605_math.py](1605_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 444 KB | 11322282 |
| [1605_math.rs](1605_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 244 KB | 11322283 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1605_math_optimized.java](1605_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 316 KB | 11318297 |
| [1605_math_optimized.py](1605_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 404 KB | 11318410 |
| [1605_math_optimized.go](1605_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 284 KB | 11322854 |
| [1605_math_optimized.rs](1605_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 48 KB | 11323310 |
