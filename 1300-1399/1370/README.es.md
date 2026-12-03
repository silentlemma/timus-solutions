# 1370. Leer una ventana circular de dígitos

[Timus 1370](https://acm.timus.ru/problem.aspx?space=1&num=1370) · dificultad 89 · implementation

Problema original de Stanislav Vasiliev, del Noveno Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 19–24 de abril de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1370_implementation_optimized.py` — #11335769, 0.062 s / 732 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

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

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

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

## Soluciones optimizadas

La solución optimizada en Java analiza los números a mano en lugar de
`Scanner`, guarda las cifras como bytes y escribe las diez cifras de la
ventana como un solo arreglo de bytes: 0.093 s en lugar de 0.125 s y
340 KB en lugar de 1892 KB.

La solución optimizada en C++ lee las cifras como caracteres en un
arreglo fijo e imprime diez de ellas con `putchar`, sin convertirlas en
números y sin `std::string`: 120 KB en lugar de 196 KB, con el mismo
tiempo.

`1370_implementation_optimized.py`. Reduce el giro a start=M mod N. Al leer el dígito i lo guarda solo si offset=(i-start) mod N es menor que diez, en esa posición de salida. Con N>=11 los diez índices son distintos y se rellenan una vez. Mantiene vueltas y ceros iniciales sin guardar la rueda. Tiempo O(N) y diez bytes de salida. Usa un bytearray de diez posiciones y el analizador por bloques de 65536 bytes. Conserva almacenamiento de bloque y tokens, pero no una lista de N dígitos; solo decodifica los diez bytes de respuesta. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. El Accepted CPython actual #11335769 usa 732 KB frente a 404 KB de la base CPython #11285597: 328 KB más, ambos a 0.062 s. No almacenar la rueda no garantiza una menor medición del proceso completo; el analizador conserva su bloque y tokens. La observación anterior PyPy de 244 KB que sigue es histórica. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

**Mediciones históricas anteriores al reenvío de comentarios.** Frente a `1370_implementation.py`: tiempo 0.062 s → 0.14 s; memoria 404 KB → 244 KB.

`1370_implementation_optimized.rs`. Reduce el giro a start=M mod N. Al leer el dígito i lo guarda solo si offset=(i-start) mod N es menor que diez, en esa posición de salida. Con N>=11 los diez índices son distintos y se rellenan una vez. Mantiene vueltas y ceros iniciales sin guardar la rueda. Tiempo O(N) y diez bytes de salida. Usa un arreglo fijo de diez bytes y estado numérico O(1); emite dígitos ASCII sin String de salida. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

**Mediciones históricas anteriores al reenvío de comentarios.** Frente a `1370_implementation.rs`: tiempo 0.015 s → 0.015 s; memoria 244 KB → 52 KB.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md), sin primer puesto separado ni admisión por mejora del 30%. Sólo memoria estrictamente menor que 1024 KB excluye su comparación; exactamente 1024 KB requiere ambas. Se excluyen rivales bajo 0.015 s y sólo nuestro tiempo usa suelo. C++ base/rápido cumple tiempo 1/133. Go tiene dos rivales exactos: la segunda referencia da límites 0.046 s / 1628.40 KB, requeridos y cumplidos por 0.015 s / 1108 KB. Java rápido cumple tiempo 14/165 con corte del 15% de 25; su base incumple ambas métricas 92/165 y 42/165. Python base cumple tiempo 5/179. El resultado anterior PyPy (puesto de tiempo 170/179, corte 27) es histórico. El envío actual CPython de lectura por bloques #11335769 cumple el objetivo; sus mediciones emparejadas y la marca vigente figuran en la tabla. Rust tiene dos rivales antiguos elegibles del mismo lenguaje: ambas versiones cumplen tiempo 1/3, sin muestra vacía ni admisión por mejora. Se conservan medidas emparejadas de cada runtime y fuentes sencillas útiles.

Leer todos los dígitos cuesta O(N), u O(I+N) incluyendo I bytes de entrada; sólo las diez consultas posteriores son O(1). C++/Go/Java sencillos retienen O(N) datos de rueda más búferes acotados; Python/Rust retienen entrada completa y referencias, O(I+N). Java rápido conserva O(N) bytes y búferes fijos. C++ rápido tiene arreglo fijo de 1000 bytes, O(MAX_N), constante para este límite. Rust rápido guarda diez bytes de respuesta y estado numérico constante, O(1). Python rápido guarda diez bytes, un bloque de 65536 bytes, sus tokens divididos y un token incompleto: O(B+L), bloque B y longitud parcial L, sin retener la rueda.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1370_implementation.cpp](1370_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11285595 |
| [1370_implementation.go](1370_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1108 KB | 11285596 |
| [1370_implementation.java](1370_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 1892 KB | 11285599 |
| [1370_implementation.py](1370_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 404 KB | 11285597 |
| [1370_implementation.rs](1370_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 244 KB | 11285600 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1370_implementation_optimized.cpp](1370_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 120 KB | 11303744 |
| [1370_implementation_optimized.java](1370_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 340 KB | 11303603 |
| [1370_implementation_optimized.py](1370_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 732 KB | 11335769 |
| [1370_implementation_optimized.rs](1370_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 52 KB | 11324865 |