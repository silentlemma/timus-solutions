# 1071. La menor base en la que tachar cifras convierte x en y

[Timus 1071](https://acm.timus.ru/problem.aspx?space=1&num=1071) · dificultad 626 · math

Problema original de Dmitry Filimonenkov, del Ural State University Personal Contest Online, febrero de 2001, Students Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan dos enteros `1 ≤ y < x ≤ 1 000 000`. Halla la menor base `b ≥ 2`
en la que las cifras de `y` se pueden obtener de las cifras de `x` tachando
algunas, o imprime `No solution` si no existe tal base.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`x` e `y` en una línea.

## Salida

La base, o `No solution`.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
127 16
```

Salida:

```
3
```

## Solución

Las bases se dividen en tres rangos.

- `b > x`: `x` es una sola cifra e `y` es otra distinta, así que nada
  funciona.
- `b² ≤ x`: como mucho mil bases. Se escriben ambos números en base `b` y
  se comprueba de forma voraz que las cifras de `y` aparecen en orden entre
  las de `x`.
- `b² > x` y `b ≤ x`: `x` tiene exactamente dos cifras, `x div b` y
  `x mod b`, e `y < x` debe ser una de ellas.
  - `x div b = y` para `b` desde `⌊x/(y+1)⌋ + 1` hasta `⌊x/y⌋`, así que la
    menor base así en este rango se conoce enseguida.
  - `x mod b = y` significa que `b` divide a `x − y` y `b > y`, así que se
    toma el menor divisor de `x − y` suficientemente grande; los divisores
    se recorren por parejas hasta `√(x − y)`.

Las bases pequeñas se prueban primero, así que la primera coincidencia ahí
es la respuesta; si no, la respuesta es el menor de los dos candidatos del
último rango. `O(√x · log x)`.

Las bases con vectores de cifras almacenan O(log x) cifras a la vez.
Los comparadores optimizados de derecha a izquierda usan O(1) palabras
aritméticas sin vectores; divisores y cocientes también usan estado
constante. La entrada conservada completa se cuenta aparte. Se emplea
el modelo de palabras para los enteros acotados de este problema.

Detalles a tener en cuenta:

- la respuesta puede ser enorme, por ejemplo 465379 para `932318 1560`,
  así que una búsqueda que se detiene en la base 10 o 36 es incorrecta;
- probar todas las bases hasta `x` con una conversión completa es bastante
  rápido en un lenguaje compilado, pero casi todas caen en el rango de dos
  cifras, y tratarlo con aritmética hace rápido a cualquier lenguaje;
- una cifra es menor que la base: para la cifra baja es la condición
  `b > y`, y para la alta se cumple sola porque `b² > x`.

Las respuestas se comprobaron con una fuerza bruta sobre todas las bases y
una prueba general de subsecuencia, para todos los pares con `x < 700` y
para pares grandes aleatorios.

## Notas por lenguaje

- C++/Java didácticos amplían el cuadrado del bucle a 64 bits; Java
  optimizado usa int y Go usa int nativo. En la frontera b <= 1001,
  luego b*b <= 1002001 cabe en 32 bits con signo. Rust usa u64 y Python
  enteros sin límite. Son diferencias de implementación, no un
  requisito algorítmico de multiplicar en 64 bits.
- Python comprueba la subsecuencia con el modismo `d in it` sobre un solo
  iterador, que avanza por las cifras de `x`.

## Soluciones optimizadas

Para las bases pequeñas se comparan los dígitos de derecha a izquierda. Para las grandes se acota el cociente y se buscan divisores de la diferencia para encontrar la menor base candidata.

El envío 11317873 en Python tardó 0.078 s y usó 516 KB. La versión sencilla tardó 0.078 s y usó 524 KB.

El envío 11317892 en Java tardó 0.093 s y usó 388 KB. La versión sencilla tardó 0.109 s y usó 1652 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322392 · Go 1.14 x64 №11322458 · Rust 1.75 x64 №11322435 · Java 1.8 №11322459 · Python 3.12 x64 №11322460.

Go omite intervalos de bases en los que ambos números tienen la misma cantidad de dígitos. En las demás bases pequeñas compara los dígitos de derecha a izquierda y obtiene las bases mayores mediante divisiones. Go 1.14 x64, envío 11322927. Tiempo 0,015 → 0,015 s, memoria 1172 → 336 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1071_math.cpp](1071_math.cpp) | G++ 13.2 x64 | math | O(√x · log x) | AC | 0.015 s | 172 KB | 11322392 |
| [1071_math.go](1071_math.go) | Go 1.14 x64 | math | O(√x · log x) | AC | 0.015 s | 1172 KB | 11322458 |
| [1071_math.java](1071_math.java) | Java 1.8 | math | O(√x · log x) | AC | 0.109 s | 1652 KB | 11322459 |
| [1071_math.py](1071_math.py) | Python 3.12 x64 | math | O(√x · log x) | AC | 0.078 s | 524 KB | 11322460 |
| [1071_math.rs](1071_math.rs) | Rust 1.75 x64 | math | O(√x · log x) | AC | 0.031 s | 216 KB | 11322435 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1071_math_optimized.py](1071_math_optimized.py) | Python 3.12 x64 | math | O(√x · log x) | AC | 0.078 s | 516 KB | 11317873 |
| [1071_math_optimized.java](1071_math_optimized.java) | Java 1.8 | math | O(√x · log x) | AC | 0.093 s | 388 KB | 11317892 |
| [1071_math_optimized.go](1071_math_optimized.go) | Go 1.14 x64 | math | O(√x · log x) | AC | 0.015 s | 336 KB | 11322927 |
