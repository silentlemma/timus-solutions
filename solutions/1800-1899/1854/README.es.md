# 1854. Negociaciones con los partos

[Timus 1854](https://acm.timus.ru/problem.aspx?space=1&num=1854) · dificultad 424 · number_theory

Problema original de Grigoriy Nazarov, del Ural SU Team.GOV Contest en la sesión de verano de Petrozavodsk, agosto de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dado un entero positivo impar n, hallar su mayor divisor impar que tenga una cantidad impar de divisores positivos. Tiempo límite: 0.5 segundos. Memoria límite: 64 MB.

## Entrada

Un entero impar n (1 ≤ n ≤ 10¹⁸ − 1).

## Salida

El mayor número de dioses que sirve.

## Evaluación

Se compara exactamente un token entero. Otro entero, notación decimal, tokens extra o falta de respuesta fallan; puede variar blanco alrededor. No hay tolerancia flotante en la respuesta.

## Ejemplos

### Ejemplo 1

Entrada:

```
42525
```

Salida:

```
2025
```

## Solución

Los divisores de d se emparejan k con d/k. Cantidad impar equivale a una pareja coincidente: d es cuadrado perfecto. Todo divisor de n impar es impar; buscamos el mayor divisor cuadrado, producto de p^(2 floor(e/2)) según exponentes primos.

Sea N la entrada original y m el resto decreciente. Probar candidatos impares p mientras p³≤m, extraer toda su potencia y conservar el mayor exponente par. Un compuesto no divide m después de quitar sus factores primos menores. Al terminar, m no puede tener tres factores primos con multiplicidad: el menor sería≤raíz cúbica y ya se habría quitado. Queda 1, un primo, dos primos distintos o un primo al cuadrado. Solo cuadrado no trivial contribuye; el test exacto también acepta m=1 sin problema. No hace falta factorizar hasta sqrt(N).

C++/Go/Java/Rust didácticos prueban O(N^(1/3)) candidatos y estado aritmético constante con N<10¹⁸. Corrigen el tanteo flotante de raíz con comparaciones enteras. Leer I bytes cuesta O(I); formato ordinario tiene como máximo dieciocho dígitos y salto de línea, no una colección creciente.

Python didáctico tiene coste incondicional aparte: R=10⁶, bytearray de R+1 banderas y criba O(R log log R), memoria O(R), incluso para n=1. Después recorre impares y prueba divisibilidad solo si la bandera es prima; no itera una lista preconstruida de primos. Total O(R log log R+N^(1/3)), espacio O(R), más entrada. isqrt exacto evita tanteos flotantes.

Ejemplo propio: 42525=3⁵·5²·7; partes pares dan 3⁴·5²=2025. Un gran primo al cuadrado puede quedar al final y debe reconocerse; comparar enteros evita aceptar como cuadrado un vecino que solo redondea igual en flotante.

## Soluciones optimizadas

Go y Rust comprueban el resto cuadrado inicialmente y después de extraer cada factor primo con éxito. Un resto cuadrado ya es su mayor divisor cuadrado y puede multiplicarse y devolverse. Siguen probando impares, no la rueda Python. Sus raíces binarias enteras tienen cota alta 10⁹+1; con t factores distintos extraídos añaden O((t+1) log(N+1)) a O(N^(1/3)) candidatos, t≤log₃ N. Espacio aritmético constante.

Python compacto quita primero 3 y prueba solo 6k−1/6k+1 con salidas tempranas por isqrt exacto. No construye criba millonaria ni tabla de respuestas. O(N^(1/3)) candidatos y estado aritmético constante en el dominio de hasta 60 bits; se conserva la criba didáctica.

El siguiente cubo impar es≤1000001³<2⁶³, y productos hasta (10⁹+1)² caben en 64 bits firmados. El factor acumulado divide N y es cuadrado; multiplicar el resto cuadrado final no excede N. Go usa manejadores estándar y búferes acotados, Rust entrada C/getchar/putchar con veinte bytes de salida, suficientes para dieciocho dígitos y salto.

Pares: Go 0.031 s/1160 KB→0.031 s/280 KB; Rust 0.062 s/224 KB→0.031 s/48 KB; CPython 3.12 didáctico 0.171 s/1928 KB→PyPy 3.10 compacto 0.125 s/1068 KB. Python cambia fuente e intérprete, sin aislar efecto de algoritmo o runtime. Se conservan sencillos; C++ y Java ya cubren sin copias compactas idénticas.

## Notas por lenguaje

C++/Go/Java/Rust didácticos usan tanteo flotante de raíz con corrección entera e impares. Python base siempre reserva criba fija; el compacto usa 6k±1/isqrt. Raíces binarias Go/Rust compactas requieren unas treinta iteraciones inicialmente, tras factor exitoso y al final. Búferes constantes; Rust sencillo retiene un String. Se distinguen N, longitud de entrada, ancho aritmético y parámetro fijo de criba en las celdas.

Rigen [criterios comunes](../../RATING_CRITERIA.md), sin meta separada de primer puesto. C++ tiene 50 rivales actuales, tiempo didáctico 1/51 con 112 KB pasa solo por tiempo. Java tiene 14, tiempo 7/15 con 488 KB pasa diez primeros; se quita marcador sencillo sobrante, los sencillos conservados no son objetivos de optimización.

PyPy compacto tiene doce rivales exactos: puestos ordinarios de familia actual tiempo 2/23 y memoria 7/23 pasan ambos diez primeros. Sus 1068 KB exigen memoria, fila sin asterisco correcta. CPython didáctico tiene diez exactos: tercera referencia 11125224 mide 0.156 s/1200 KB, límites 0.17940 s/1380 KB. Didáctico 0.171 s/1928 KB pasa tiempo pero falla memoria; queda por claridad y PyPy cubre la familia.

Go y Rust no tienen envíos ajenos elegibles en ninguna versión, puestos numéricos desconocidos. Se conservan marcadores históricos compactos y revisiones individuales frente al C++ aceptado dan cobertura cualitativa, sin afirmar fallo medido ni primer puesto. Se mantienen fuentes, ID Accepted y parejas de métricas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1854_number_theory.cpp](1854_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.015 s | 112 KB | 11327561 |
| [1854_number_theory.go](1854_number_theory.go) | Go 1.14 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.031 s | 1160 KB | 11290776 |
| [1854_number_theory.java](1854_number_theory.java) | Java 1.8 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.125 s | 488 KB | 11327560 |
| [1854_number_theory.py](1854_number_theory.py) | Python 3.12 x64 | number_theory | O(R log log R + N^(1/3)) time; O(R) space | AC | 0.171 s | 1928 KB | 11327562 |
| [1854_number_theory.rs](1854_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.062 s | 224 KB | 11290781 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1854_number_theory_optimized.go](1854_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(N^(1/3)+(t+1) log(N+1)) time; O(1) state | AC | 0.031 s | 280 KB | 11314959 |
| [1854_number_theory_optimized.py](1854_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.125 s | 1068 KB | 11327061 |
| [1854_number_theory_optimized.rs](1854_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(N^(1/3)+(t+1) log(N+1)) time; O(1) state | AC | 0.031 s | 48 KB | 11314970 |

\* Alternativas Go/Rust aceptadas con puestos desconocidos por falta de rivales. Conservan marcadores históricos; revisiones del algoritmo ligadas a fuentes cierran cobertura cualitativa.
