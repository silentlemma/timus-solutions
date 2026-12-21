# 1141. Descifrar mensajes RSA pequeños factorizando el módulo

[Timus 1141](https://acm.timus.ru/problem.aspx?space=1&num=1141) · dificultad 364 · number_theory

Problema original de Mikhail Medvedev.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Para hasta `K ≤ 2000` consultas `e, n, c ≤ 32000`, donde `n = p·q` con dos
primos impares distintos y `1 ≤ e < (p − 1)(q − 1)` es coprimo con
`(p − 1)(q − 1)`, halla el mensaje `m` con `m^e ≡ c (mod n)`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`K` y luego `K` líneas con `e`, `n` y `c`.

## Salida

Un `m` por línea.

## Evaluación

Las pruebas comparan tokens exactamente (`tests/tests.json`). Cada
consulta produce un entero igual al descifrado de referencia; espacios
irrelevantes. No se comprueba solo igualdad modular ni se admite un
representante congruente arbitrario.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
9 187 129
11 221 56
7 391 204
```

Salida:

```
7
23
17
```

## Solución

Es RSA con un módulo diminuto, así que basta con romperlo. La división
por impares desde 3 encuentra `p` en como mucho `√n < 179` pasos, y
entonces `φ = (p − 1)(q − 1)`. Como `e` es coprimo con `φ`, tiene un
inverso `d` módulo `φ`, que da el algoritmo de Euclides extendido.
Entonces `c^d ≡ m^(e·d) ≡ m (mod n)`: módulo cada primo `r` que divide a
`n`, `e·d = 1 + t·φ` es `1` más un múltiplo de `r − 1`, así que el pequeño
teorema de Fermat da `m^(e·d) ≡ m (mod r)`, también cuando `r` divide a
`m`, y el teorema chino del resto une los dos primos. Por tanto
`m = c^d mod n`, calculado por exponenciación rápida.
`O(√n + log n)` por consulta.

Factorización, Euclides extendido iterativo y potencia modular usan
O(1) palabras enteras acotadas por consulta, sin recursión. Go simple
emite con búfer fijo. C++/Java/Rust simples guardan respuesta textual
completa, O(K) caracteres con n<=32000; Python guarda K enteros y su
texto. Python/Rust retienen también I bytes de entrada, Python tokens
split: pico de E/S O(I+K), pese al estado aritmético constante. Los
Go/Rust optimizados guardan búferes fijos y criba/primos hasta178:
O(1) espacio bajo el límite de módulo, independiente de K. Leer/
escribir bytes añade su coste temporal.

Detalles a tener en cuenta:

- `c` puede ser mayor que `n` o negativo; la exponenciación primero lo reduce al residuo canónico en `[0, n)`;
- el mensaje puede compartir un factor con `n`; el descifrado sigue
  funcionando porque `n` no tiene factores cuadrados;
- el inverso del algoritmo de Euclides extendido puede salir negativo,
  así que se lleva a `[0, φ)`;
- todos los productos quedan por debajo de `32000²`, que cabe en enteros
  de 64 bits.

Las respuestas se compararon en todas las pruebas con probar cada `m` de
`0` a `n − 1`, lo que además confirmó que la respuesta es única.

## Soluciones optimizadas

Go y Rust criban una vez los primos impares hasta 178 y usan solo esos primos para factorizar cada módulo n ≤ 32000. Después calculan el exponente inverso con Euclides extendido y descifran por exponenciación binaria. Go usa búferes fijos de bytes y escribe las cifras directamente; Rust procesa la entrada y salida de forma incremental. La tabla de primos usa vectores de tamaño fijo.

La caché exacta confirma los C++/Java/Python actuales y ambos Rust
por puestos temporales ordinarios bajo 1 MiB; no comparan memoria.
Go no tiene rivales elegibles tras excluir tiempos bajo0.015 s: meta
numérica desconocida, sin fallo ni aprobación automática. Las revisiones
cualitativas guardadas de ambas implementaciones Go son distintas de la evidencia de ranking.
Rigen los [criterios compartidos](../../../docs/RATING_CRITERIA.md); bases
didácticas sin asteriscos y aptas reutilizadas sin copias idénticas.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes factorizan, invierten y elevan igual; Python usa el
  `pow(e, -1, phi)` incorporado para el inverso.

## Soluciones

Ambas implementaciones Go se revalidaron individualmente frente a la referencia C++ Accepted actual tras normalizar los ciphertext con signo. El registro privado vincula los hashes Accepted actuales y las 14 pruebas del repositorio. Son evaluaciones cualitativas de los algoritmos, no puestos numéricos.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1141_number_theory.cpp](1141_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(K (√n + log n)) | AC | 0.015 s | 208 KB | 11344368 |
| [1141_number_theory.go](1141_number_theory.go) | Go 1.14 x64 | number_theory | O(K (√n + log n)) | AC | 0.031 s | 1168 KB | 11344369 |
| [1141_number_theory.java](1141_number_theory.java) | Java 1.8 | number_theory | O(K (√n + log n)) | AC | 0.078 s | 592 KB | 11344370 |
| [1141_number_theory.py](1141_number_theory.py) | Python 3.12 x64 | number_theory | O(K (√n + log n)) | AC | 0.046 s | 992 KB | 11279446 |
| [1141_number_theory.rs](1141_number_theory.rs) | Rust 1.75 x64 | number_theory | O(K (√n + log n)) | AC | 0.015 s | 344 KB | 11344371 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1141_number_theory_optimized.go](1141_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(K (√n + log n)) | AC | 0.001 s | 796 KB | 11344372 |
| [1141_number_theory_optimized.rs](1141_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(K (√n + log n)) | AC | 0.001 s | 208 KB | 11344373 |
