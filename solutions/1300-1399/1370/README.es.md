# 1370. Leer una ventana circular de dígitos

[Timus 1370](https://acm.timus.ru/problem.aspx?space=1&num=1370) · dificultad 89 · implementation

Problema original de Stanislav Vasiliev, del Noveno Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 19–24 de abril de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una rueda lleva N cifras en el borde, 11 ≤ N ≤ 1000, y una ventanilla
muestra 10 seguidas, al principio de la 1.ª a la 10.ª. Cada chasquido
gira la rueda una cifra, así que tras un chasquido la ventanilla muestra
de la 2.ª a la 11.ª. Dados M chasquidos (1 ≤ M ≤ 32 767), hay que imprimir las
10 cifras de la ventanilla.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y M, luego las N cifras, una por línea.

## Salida

Las 10 cifras de la ventanilla, con sus ceros a la izquierda.

## Evaluación

El runner exact normaliza CRLF y CR a LF, elimina blancos finales de cada salida completa y compara literalmente el resto. Ceros iniciales, espacios significativos y saltos internos importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
11 9
0
1
2
3
4
5
6
7
8
9
0
```

Salida:

```
9001234567
```

## Solución

Tras M chasquidos la ventanilla empieza en la cifra M (contando desde
0), y la rueda da la vuelta, así que la respuesta son las cifras
(M + i) mod N para i = 0 … 9. `O(1)` tras leer la entrada.

Detalles a tener en cuenta:

- M puede ser muchas veces mayor que N (prueba 05);
- la ventanilla puede pasar de la última cifra a la primera (ejemplo);
- la respuesta se imprime como cifras, con sus ceros a la izquierda
  (prueba 03).

La alternativa básica Python en flujo reduce giro a start=M mod N. Al leer dígito i, lo guarda en offset=(i-start) mod N solo si es menor que diez; N>=11 hace distintos esos diez offsets. Preserva vuelta y ceros iniciales sin lista de rueda. Trabajo O(N), diez bytes de respuesta más bloque acotado de65536 bytes, tokens y token parcial. Solo decodifica respuesta, vacía stdout antes de os._exit(0), sin garantía portable de mejora global. Conserva la base legible.

## Soluciones optimizadas

La alternativa Java analiza números a mano, guarda dígitos en bytes y escribe diez seleccionados en un arreglo. Conserva índices de ventana circular.

La alternativa C++ lee caracteres en un arreglo fijo y emite diez mediante putchar, sin conversión numérica ni std::string de salida.

versión optimizada en Rust. Reduce el giro a start=M mod N. Al leer el dígito i lo guarda solo si offset=(i-start) mod N es menor que diez, en esa posición de salida. Con N>=11 los diez índices son distintos y se rellenan una vez. Mantiene vueltas y ceros iniciales sin guardar la rueda. Tiempo O(N) y diez bytes de salida. Usa un arreglo fijo de diez bytes y estado numérico O(1); emite dígitos ASCII sin String de salida. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

## Notas por lenguaje

Se aplican los [criterios comunes](../../RATING_CRITERIA.md). Cumplen ambos C++ y ambos CPython. Java usa su alternativa y conserva una base didáctica legible. Go cumple ambas métricas frente a referencia exacta pequeña. Rust usa explícitamente versiones antiguas elegibles de su familia y ambos fuentes cumplen rango numérico. Las filas son observaciones pareadas exactas, no evidencia controlada de ganancias de inicio o memoria.

Leer todos los dígitos cuesta O(N), u O(I+N) incluyendo I bytes de entrada; sólo las diez consultas posteriores son O(1). C++/Go/Java sencillos retienen O(N) datos de rueda más búferes acotados; Python/Rust retienen entrada completa y referencias, O(I+N). Java rápido conserva O(N) bytes y búferes fijos. C++ rápido tiene arreglo fijo de 1000 bytes, O(MAX_N), constante para este límite. Rust rápido guarda diez bytes de respuesta y estado numérico constante, O(1). Python en flujo guarda diez bytes, un bloque de 65536 bytes, sus tokens divididos y un token incompleto: O(B+L), bloque B y longitud parcial L, sin un arreglo separado para la rueda. El tokenizador suspendido aún puede retener un bloque y tokens que contienen toda la entrada ordinaria.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1370_implementation.cpp](1370_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11285595 |
| [1370_implementation.go](1370_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1108 KB | 11285596 |
| [1370_implementation.java](1370_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 1892 KB | 11285599 |
| [1370_implementation.py](1370_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 404 KB | 11285597 |
| [1370_implementation.rs](1370_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 244 KB | 11285600 |
| [1370_implementation_parsing.py](1370_implementation_parsing.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 776 KB | 11340809 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1370_implementation_optimized.cpp](1370_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 120 KB | 11303744 |
| [1370_implementation_optimized.java](1370_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 340 KB | 11303603 |
| [1370_implementation_optimized.rs](1370_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 52 KB | 11324865 |
