# 1274. Aritmética de fracciones

[Timus 1274](https://acm.timus.ru/problem.aspx?space=1&num=1274) · dificultad 678 · math

Problema original de Sergey Volchenkov, Vladimir Pinaev y Michael Kopachev, del cuarto de final de la región central de Rusia del ACM ICPC 2003–2004, Rybinsk, 15–16 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Sumar, restar, multiplicar o dividir dos fracciones escritas como
números mixtos, como `-7 3/4`, `8 1/2`, `-7/11`, `0` u `11`. El signo
solo se escribe en los negativos, la parte entera nula se omite si hay
fracción, y la fracción se omite si es nula. Las fracciones de entrada
pueden ser reducibles; la respuesta se escribe igual y totalmente
reducida. Partes enteras y numeradores llegan a 30 000, denominadores
de 1 a 30 000, tanto en la entrada como en la respuesta.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera fracción, el signo de la operación y la segunda fracción,
cada uno en su línea. La operación es `+`, `-`, `*` o `/`. Todo numerador
fraccionario escrito es estrictamente menor que su denominador; el segundo
operando de una división no es cero. La entrada y el resultado cumplen
los límites indicados.

## Salida

El resultado.

## Comprobación

Se comparan tokens, como en `tests.json`. El resultado debe estar totalmente
reducido y en el formato mixto indicado. Un número mixto ocupa dos tokens;
un entero o una fracción propia ocupa uno. Se ignoran los separadores
blancos, pero se rechazan una fracción equivalente sin reducir, un signo
omitido o tokens adicionales.

## Ejemplos

### Ejemplo 1

Entrada:

```
-4 2/6
*
-1 1/2
```

Salida:

```
6 1/2
```

## Solución

Cada operando se convierte en un numerador con signo sobre un
denominador: w n/d pasa a ±(w·d + n)/d. Se aplica la operación con las
fórmulas de siempre, se pasa el signo de un denominador negativo al
numerador y se dividen ambos por su máximo común divisor. Luego se
escriben el signo, la parte entera y el resto sobre el denominador,
omitiendo las partes nulas. Los productos intermedios quedan por debajo
de 10¹⁸ y caben en 64 bits: con `M = 30000`, el valor absoluto de cada
numerador convertido es como máximo `M² + M - 1`, cuyo cuadrado es menor
que 10¹⁸. Sean `I` los bytes de entrada y `B` los búferes fijos de E/S.
El análisis y Euclides necesitan `O(I + log M)` operaciones de palabra.
Las versiones sencillas de C++, Go y Python ocupan `O(I + B)` de espacio
auxiliar para texto y búferes. Java y Rust sencillos añaden una pila
recursiva de Euclides de `O(log M)`, para un total `O(I + B + log M)`.
Con los límites numéricos fijos y el formato normal de tres líneas,
todas estas cantidades de memoria están acotadas por constantes.

Detalles a tener en cuenta:

- un resultado nulo se escribe `0`, sin signo (pruebas 02, 09);
- un resultado entero no lleva fracción, y uno de valor absoluto menor
  que uno no lleva parte entera (pruebas 04, 06);
- dividir entre un negativo lleva el signo al denominador, y hay que
  devolverlo (prueba 04);
- la operación `-` en su propia línea no debe confundirse con el signo
  de una fracción.

Los nueve archivos pasan los 18 casos; sus salidas también se comprueban
independientemente con la aritmética exacta `Fraction` de Python.

## Notas por lenguaje

- Las versiones sencillas separan el signo al analizar los campos del
  operando e imprimen un entero, una fracción propia o un número mixto.
  Las alternativas por bytes usan las mismas reglas aritméticas y de formato.

## Soluciones optimizadas

Go analiza los dígitos directamente desde los bytes del búfer de entrada. Go 1.14 x64, envío 11318448. Tiempo 0,046 → 0,015 s, memoria 1048 → 968 KB.

Python lee cadenas de bytes y simplifica el resto fraccionario después de extraer la parte entera. Python 3.12 x64, envío 11318456. Tiempo 0,078 → 0,093 s, memoria 556 → 540 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321879 · Go 1.14 x64 №11322040 · Java 1.8 №11322043 · Python 3.12 x64 №11322042 · Rust 1.75 x64 №11322044.

Java reutiliza un búfer fijo de bytes para leer cada línea y analiza los dígitos en el búfer. Java 1.8, envío 11321991. Tiempo 0,093 → 0,078 s, memoria 740 → 356 KB.

Rust simplifica la fracción con el algoritmo de Euclides y escribe los enteros en un búfer fijo. Rust 1.75 x64, envío 11323303. Tiempo 0,046 → 0,062 s, memoria 232 → 44 KB.

Go y Java optimizados utilizan búferes fijos y espacio auxiliar `O(B)`
para las líneas cortas indicadas. Python optimizado ocupa `O(I + B)` para
los objetos de línea, campos y búferes de E/S. Rust optimizado utiliza
un array de entrada de 128 bytes y otro de salida de 64 bytes con el
formato normal; para entradas con espacios adicionales tiene una ruta
de reserva en el heap de `O(I + B)`. Sus bucles de Euclides ocupan pila
constante. Todas las versiones toman `O(I + log M)` operaciones de palabra.

Las comparaciones anteriores usan los pares exactos de cada envío de
las tablas, sin combinar mínimos de distintas ejecuciones. En estos
registros Python y Rust usan menos memoria, pero tardan más. La auditoría
guardada admite todas las versiones por la regla ordinaria de ranking:
por debajo de 1024 KB solo compara tiempo; el envío Go sencillo requiere
tanto tiempo como memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1274_math.cpp](1274_math.cpp) | G++ 13.2 x64 | math | O(I + log M) | AC | 0.015 s | 408 KB | 11321879 |
| [1274_math.go](1274_math.go) | Go 1.14 x64 | math | O(I + log M) | AC | 0.046 s | 1048 KB | 11322040 |
| [1274_math.java](1274_math.java) | Java 1.8 | math | O(I + log M) | AC | 0.093 s | 740 KB | 11322043 |
| [1274_math.py](1274_math.py) | Python 3.12 x64 | math | O(I + log M) | AC | 0.078 s | 556 KB | 11322042 |
| [1274_math.rs](1274_math.rs) | Rust 1.75 x64 | math | O(I + log M) | AC | 0.046 s | 232 KB | 11322044 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1274_math_optimized.go](1274_math_optimized.go) | Go 1.14 x64 | math | O(I + log M) | AC | 0.015 s | 968 KB | 11318448 |
| [1274_math_optimized.py](1274_math_optimized.py) | Python 3.12 x64 | math | O(I + log M) | AC | 0.093 s | 540 KB | 11318456 |
| [1274_math_optimized.java](1274_math_optimized.java) | Java 1.8 | math | O(I + log M) | AC | 0.078 s | 356 KB | 11321991 |
| [1274_math_optimized.rs](1274_math_optimized.rs) | Rust 1.75 x64 | math | O(I + log M) | AC | 0.062 s | 44 KB | 11323303 |
