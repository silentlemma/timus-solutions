# 1427. Mínimo de mensajes con dos límites de longitud

[Timus 1427](https://acm.timus.ru/problem.aspx?space=1&num=1427) · dificultad 364 · greedy

Problema original de Dmitry Kovalioff, Nikita Rybak e Ilya Grebnov, de Timus Top Coders: First Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un texto de hasta 100 000 caracteres (letras latinas, espacios, cifras
y los signos . , ; : ! ? - ") se corta en mensajes SMS consecutivos. Un
mensaje de solo letras y espacios puede tener hasta M caracteres;
cualquier otro, solo hasta N (1 ≤ N ≤ M ≤ 10 000). Hay que hallar el
menor número de mensajes.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

Línea 1: N y M con 1≤N≤M≤10000. Línea 2: texto de longitud 1≤L≤100000 y salto final. Los espacios iniciales y finales son significativos y se conservan.

## Salida

El menor número de mensajes.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 6
Hello 12!
```

Salida:

```
2
```

## Solución

Sea L la longitud del texto y run(i) la cantidad de letras y espacios consecutivos desde la posición i, numerada desde cero. El máximo extremo derecho exclusivo de un mensaje es min(L, i + max(N, min(M, run(i)))). El índice puede sobrepasar L en el último paso porque el mensaje parcial ya se ha contado y el bucle termina. Al aumentar i, ni i + N, ni i + M, ni i + run(i) disminuyen. Los mínimos y máximos conservan esta propiedad. Por inducción, tras el mismo número de mensajes, elegir siempre el más largo posible permite avanzar al menos tanto como cualquier otro plan. Calcular las rachas desde el final y recorrer el texto lleva O(L) tiempo.

Detalles a tener en cuenta:

- el texto puede empezar con espacios, así que la segunda línea debe
  leerse entera y no tras saltar blancos (prueba 04);
- las cifras no cuentan como letras (pruebas 03, 06);
- el formato largo solo puede ayudar si M > N y hay más de N caracteres consecutivos que sean letras o espacios (pruebas 01 y 07). En la prueba 05 los límites coinciden.

## Soluciones optimizadas

C++ amplía cada mensaje al leer y empieza otro si el siguiente carácter supera el límite aplicable. Python marca letras y espacios con un byte por carácter. Si N = M basta dividir la longitud redondeando hacia arriba. En otro caso busca la primera racha de al menos N+1 marcas. Antes de ella los pasos voraces miden N. Redondear la distancia hacia arriba a un múltiplo de N deja la posición dentro de la racha porque el exceso es como máximo N−1. Se toman mensajes completos de M caracteres y, si queda un resto, uno más que avanza al menos N si hay texto suficiente. Sin tal racha se termina en bloques de N. Las rachas son disjuntas y cada coincidencia cubre el tamaño del patrón, así que las búsquedas lineales en bytes dan O(L) trabajo total.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

El C++ básico guarda el texto y un vector de longitudes de rachas. La versión optimizada procesa el flujo con búferes fijos. Go y Rust conservan el texto y reducen las longitudes de 64 a 32 bits en x64. Go optimizado usa un lector de 8 KiB en vez de 1 MiB y sustituye la E/S con formato por conversiones directas. Rust optimizado analiza los bytes y usa funciones nativas de lectura y escritura. Python optimizado sustituye el arreglo de longitudes por una máscara de bytes y vacía la salida antes de terminar de inmediato. Todas las versiones cuentan los espacios iniciales y finales.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1427_greedy.cpp](1427_greedy.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.031 s | 924 KB | 11286185 |
| [1427_greedy.go](1427_greedy.go) | Go 1.14 x64 | greedy | O(L) | AC | 0.031 s | 3196 KB | 11286186 |
| [1427_greedy.java](1427_greedy.java) | Java 1.8 | greedy | O(L) | AC | 0.093 s | 1612 KB | 11286188 |
| [1427_greedy.py](1427_greedy.py) | Python 3.12 x64 | greedy | O(L) | AC | 0.093 s | 4392 KB | 11286187 |
| [1427_greedy.rs](1427_greedy.rs) | Rust 1.75 x64 | greedy | O(L) | AC | 0.031 s | 1252 KB | 11286189 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1427_greedy_optimized.cpp](1427_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.015 s | 88 KB | 11344257 |
| [1427_greedy_optimized.py](1427_greedy_optimized.py) | Python 3.12 x64 | greedy | O(L) time; O(L) input space | AC | 0.078 s | 972 KB | 11344161 |
| [1427_greedy_implementation_optimized.go](1427_greedy_implementation_optimized.go) | Go 1.14 x64 | greedy, implementation | O(L) | AC | 0.015 s | 1668 KB | 11329094 |
| [1427_greedy_implementation_parsing_optimized.rs](1427_greedy_implementation_parsing_optimized.rs) | Rust 1.75 x64 | greedy, implementation, parsing | O(L) | AC | 0.015 s | 708 KB | 11329172 |
