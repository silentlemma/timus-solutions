# 1219. Un millón de letras sin letra, par ni trío demasiado frecuente

[Timus 1219](https://acm.timus.ru/problem.aspx?space=1&num=1219) · dificultad 121 · constructive

Problema original de Pavel Atnashev y Leonid Volkov, del séptimo concurso universitario de programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que imprimir 1.000.000 de letras latinas minúsculas de modo que cada
letra aparezca como mucho 40.000 veces, cada dos letras consecutivas como
mucho 2.000 veces y cada tres letras consecutivas como mucho 100 veces.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

No hay entrada.

## Salida

Una línea con las letras.

## Evaluación

Se acepta cualquier secuencia que cumpla los tres límites.

## Ejemplos

No hay entrada, y el enunciado no da ninguna salida de ejemplo.

## Solución

Se reparten el millón de letras de la forma más uniforme posible. Hay 26
letras, `26² = 676` pares y `26³ = 17.576` tríos, así que un reparto
perfecto da unas 38.462, 1.479 y 57 apariciones, todo dentro de los
límites.

Un ciclo de de Bruijn de orden 3 sobre 26 letras tiene C=26³=17576 posiciones y cada triple aparece una vez en los inicios cíclicos. Se repite y se toman las primeras L=1000000 letras. Todo inicio de ventana lineal está en los primeros 57 periodos completos de la repetición infinita. Por tanto cada triple aparece como máximo 57 veces, cada pareja 57×26=1482 y cada letra 57×676=38532, bajo todos los límites. Las proporciones exactas solo corresponden a periodos cíclicos completos, no necesariamente al tramo final. El ciclo se construye en ejecución concatenando palabras de Lyndon en orden lexicográfico cuya longitud divide 3; no se carga una respuesta pregenerada.

Sean C=26³=17576 la longitud del ciclo y L=1000000 las letras requeridas. Generar ciclo y salida cuesta `O(C + L)` tiempo en todas las versiones. C++/Go/Python/Rust sencillos retienen salida completa y ciclo, `O(L + C)` espacio vivo; Python puede mantener cadenas repetidas/cortadas temporales. Java sencillo reserva array int de L entradas para el ciclo aunque solo use C, más L+1 bytes de salida: también `O(L + C)`, con mayor constante. C++/Java/Python optimizados guardan ciclo de bytes; Go/Rust optimizados conservan ciclo entero y bloque de bytes. Todos estos escriben un flujo con `O(C + B)` espacio, B búfer de biblioteca, sin asignar el millón de letras. Profundidad recursiva máxima ORDER+1=4; arrays pequeños y bloques parciales finales se incluyen en las cotas.

Detalles a tener en cuenta:

- las ventanas que pasan de una copia a la siguiente son ventanas
  cíclicas de la secuencia, así que no rompen el equilibrio;
- una secuencia aleatoria probablemente también pasaría, pero su trío más
  frecuente rondaría las 90 apariciones, cerca del límite.

La salida se comprobó con los tres límites, y las cifras de arriba son
sus máximos reales.

## Soluciones optimizadas

La solución optimizada en C++ construye el ciclo directamente como
17.576 bytes de letras y lo escribe 56 veces con `fwrite`, seguido de
sus primeras 15.744 letras, en lugar de llenar una cadena de un millón
de letras; la salida es la misma.

La solución optimizada en Go convierte el ciclo en un bloque de
17.576 bytes de letras y lo escribe 56 veces con `bufio`, seguido de sus
primeras 15.744 letras, en lugar de llenar un slice de un millón de
bytes; la salida es la misma.

La solución optimizada en Java construye el ciclo directamente como
17.576 bytes de letras y lo escribe 56 veces, seguido de sus primeras
15.744 letras, en lugar de usar un arreglo `int` y un arreglo de bytes
de un millón de elementos cada uno; la salida es la misma.

La solución optimizada en Python construye el ciclo directamente en un
`bytearray` de 17.576 letras y lo escribe 56 veces, seguido de sus
primeras 15.744 letras, en lugar de crear una lista de números y una
cadena de un millón de letras; la salida es la misma.

La solución optimizada en Rust convierte el ciclo en un bloque de
17.576 bytes de letras y lo escribe 56 veces con un `BufWriter`, seguido
de sus primeras 15.744 letras, en lugar de reunir un vector de un millón
de bytes; la salida es la misma.

## Notas por lenguaje

Todas usan la misma construcción recursiva y añaden salto final. Las bases materializan el millón de letras y lo pasan a una llamada de salida de alto nivel. Las optimizadas escriben bloques repetidos: 56 ciclos de 17576 bytes y prefijo de 15744, luego salto final. Una llamada con búfer o de alto nivel no implica una única llamada al sistema. Ambas formas generan la misma secuencia.

La caché exacta y los [criterios compartidos](../../RATING_CRITERIA.md) confirman C++/Java optimizados y ambos Go/Python. C++/Java sencillos quedan didácticos sin estrella. Bajo 1024 KB solo cuenta tiempo; los Go y Python base que cumplen por encima exigen ambas y referencias exactas aplicables.

La instantánea completa guardada de Rust no contiene envíos ajenos admisibles. La fuente básica conserva su aprobación anterior vinculada al código y asistida por modelo con adjudicación manual. La fuente Rust optimizada tiene ahora su propia aprobación directa: se comparó todo el código con C++ optimizado, pasaron pruebas Docker recientes, las salidas de un millón de letras coinciden byte a byte y se contaron independientemente todas las frecuencias de letras, pares y triples. Estas decisiones cualitativas no asignan un puesto numérico.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1219_constructive.cpp](1219_constructive.cpp) | G++ 13.2 x64 | constructive | O(C + L) time; O(C + L) space | AC | 0.001 s | 1184 KB | 11283683 |
| [1219_constructive.go](1219_constructive.go) | Go 1.14 x64 | constructive | O(C + L) time; O(C + L) space | AC | 0.015 s | 2624 KB | 11283684 |
| [1219_constructive.java](1219_constructive.java) | Java 1.8 | constructive | O(C + L) time; O(C + L) space | AC | 0.062 s | 8868 KB | 11283687 |
| [1219_constructive.py](1219_constructive.py) | Python 3.12 x64 | constructive | O(C + L) time; O(C + L) space | AC | 0.078 s | 3224 KB | 11283686 |
| [1219_constructive.rs](1219_constructive.rs) | Rust 1.75 x64 | constructive | O(C + L) time; O(C + L) space | AC | 0.001 s | 2404 KB | 11283688 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1219_constructive_optimized.cpp](1219_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(C + L) time; O(C + B) space | AC | 0.001 s | 96 KB | 11304363 |
| [1219_constructive_optimized.go](1219_constructive_optimized.go) | Go 1.14 x64 | constructive | O(C + L) time; O(C + B) space | AC | 0.001 s | 1624 KB | 11304367 |
| [1219_constructive_optimized.java](1219_constructive_optimized.java) | Java 1.8 | constructive | O(C + L) time; O(C + B) space | AC | 0.001 s | 392 KB | 11304365 |
| [1219_constructive_optimized.py](1219_constructive_optimized.py) | Python 3.12 x64 | constructive | O(C + L) time; O(C + B) space | AC | 0.031 s | 420 KB | 11304366 |
| [1219_constructive_optimized.rs](1219_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(C + L) time; O(C + B) space | AC | 0.015 s | 468 KB | 11304368 |
