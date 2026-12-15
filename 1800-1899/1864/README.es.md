# 1864. Reparto del pago por el zumo sobrante

[Timus 1864](https://acm.timus.ru/problem.aspx?space=1&num=1864) · dificultad 177 · math

Problema original del folclore (preparado por Daniil Ayzenshteyn), del Campeonato Abierto de la Universidad Federal de los Urales, 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada uno de n amigos compra aᵢ litros de zumo. Los amigos lo comparten a partes iguales con un anfitrión que no compró nada. El anfitrión distribuye 100 rublos en proporción a lo que cada uno aportó por encima de su consumo. Calcula cada pago redondeado hacia abajo.

Límite de tiempo: 1.0 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero n (2 ≤ n ≤ 100). La segunda contiene n enteros aᵢ (0 ≤ aᵢ ≤ 100) cuya suma es positiva.

## Salida

Imprime los n pagos enteros en orden de entrada en una línea.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
9 6 1 4
```

Salida:

```
71 28 0 0
```

### Ejemplo 2

Entrada:

```
2
6 9
```

Salida:

```
20 80
```

## Solución

Sea S el zumo total y c=S/(n+1) lo que bebe cada persona, incluido el anfitrión. El amigo i aporta para otros max(0,a_i-c) litros; los 100 rublos se reparten proporcionalmente a esas cantidades positivas. Multiplicar por n+1 da créditos enteros e_i=max(0,a_i(n+1)-S), respuesta floor(100 e_i/D), D=sum(e_i). Antes de recortar, los créditos suman S>0, por tanto D≥S>0. No hay división por cero. Redondear cada parte hacia abajo puede dejar dinero; no se fuerza suma 100.

C++/Go/Java/Rust sencillos calculan una vez S, créditos y denominador: tiempo O(n), espacio auxiliar O(n) para arreglos/vectores y salida retenida. Python sencillo recalcula sum(over) para CADA respuesta del generador; n sumas de n créditos cuestan O(n²), almacenando O(n). Se conserva esa versión didáctica correcta. Python y Rust sencillo leen toda la entrada: espacio máximo O(n+I), lectura O(I) para I bytes. Las magnitudes acotadas usan aritmética de palabra fija.

S≤10000, a_i(n+1)≤10100, crédito≤10100, D≤(n+1)S≤1010000; numerador 100 e_i≤1010000. Todo cabe en 32 bits con signo, también en i64. Como e_i≤D, cada salida es 0..100. Compras cero o exactamente iguales al consumo reciben cero.

Primer ejemplo propio: S=20, cinco personas beben 4; excedentes positivos 5 y 2 litros. Pagos floor(500/7)=71 y floor(200/7)=28, dos ceros y sobra un rublo. En el segundo S=15, cada uno bebe 5; excedentes de 1 y 4 dan 20 y 80. El anfitrión también bebe y no se puede omitir.

## Soluciones optimizadas

La versión rápida de Python suma los créditos una sola vez antes de dividir, reduciendo el cálculo de O(n²) a O(n). Vacía los búferes antes de la salida inmediata. Conserva O(n+I) de espacio. C++ emplea dos vectores fijos para un máximo de 100 amigos. Go y Java reutilizan el vector de compras para los créditos y escriben bytes directamente. Cada pago requiere como máximo tres dígitos y un separador. Las tres versiones tardan tiempo lineal. Con esa capacidad C++ usa almacenamiento explícito constante y Go y Java usan O(n).

## Notas por lenguaje

Al comparar, el archivo cuenta los tiempos inferiores a 0,015 s como 0,015 s. Por eso las dos versiones de C++ empatan en tiempo efectivo y la de arreglos fijos usa menos memoria. En Go los tiempos mostrados son iguales y la variante que trabaja con bytes ahorra memoria. Java mejora ambas medidas. Python es más rápido a costa de más memoria. La versión básica de Rust ya cumple los criterios.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math.cpp](1864_math.cpp) | G++ 13.2 x64 | math | O(n) time; O(n) space | AC | 0.001 s | 180 KB | 11341478 |
| [1864_math.go](1864_math.go) | Go 1.14 x64 | math | O(n) time; O(n) space | AC | 0.031 s | 1096 KB | 11341482 |
| [1864_math.java](1864_math.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.156 s | 1680 KB | 11341485 |
| [1864_math.py](1864_math.py) | Python 3.12 x64 | math | O(n²) time; O(n+I) space | AC | 0.078 s | 388 KB | 11341490 |
| [1864_math.rs](1864_math.rs) | Rust 1.75 x64 | math | O(n) time; O(n+I) space | AC | 0.015 s | 228 KB | 11341496 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math_optimized.cpp](1864_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) time; O(1) space | AC | 0.015 s | 112 KB | 11341501 |
| [1864_math_optimized.java](1864_math_optimized.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.078 s | 360 KB | 11341502 |
| [1864_math_parsing_implementation_optimized.py](1864_math_parsing_implementation_optimized.py) | Python 3.12 x64 | math, parsing, implementation | O(n) time; O(n+I) space | AC | 0.062 s | 656 KB | 11341507 |
| [1864_parsing_optimized.go](1864_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(n) space | AC | 0.031 s | 800 KB | 11341511 |
