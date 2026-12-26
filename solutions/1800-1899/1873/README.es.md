# 1873. Recuento de participaciones en competiciones

[Timus 1873](https://acm.timus.ru/problem.aspx?space=1&num=1873) · dificultad 365 · implementation

Problema original de Mikhail Rubinchik, del Concurso Regional por Equipos de Programación de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

El enunciado cuenta la larga historia del equipo Alarm, luego
Team.GOV, concurso a concurso, con cada cambio de alineación. Los
jugadores están numerados de 0 a 13. Dado el número de un jugador, hay
que escribir en cuántos concursos jugó con el equipo. La ronda de
calentamiento del último campeonato de los Urales no cuenta.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Un entero de 0 a 13: el identificador del jugador.

## Salida

El número de concursos que el jugador jugó con el equipo.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
```

Salida:

```
12
```

### Ejemplo 2

Entrada:

```
7
```

Salida:

```
1
```

## Solución

Todo el trabajo está en leer la historia con cuidado; el programa solo
consulta una tabla. Los concursos y sus alineaciones, en orden:

| Concursos | Jugadores |
| --- | --- |
| Alarm: universidad, cuartos de final, semifinal, Urales, Tartaristán | 0, 1, 2 |
| universidad, otoño de 2008 | 1, 2 |
| cuartos de final | 1, 2, 3 |
| semifinal | 1, 2, 4 |
| selección para el campeonato de los Urales | 1, 2, 5 |
| campeonato de los Urales | 1, 5 |
| cuartos de final, universidad, semifinal | 1, 2, 6 |
| Batalla de generaciones | 1, 6, 7 |
| selección para el campeonato de los Urales | 5, 6 |
| campeonato de los Urales | 1, 5, 6 |
| universidad, cuartos de final, olimpiada de toda Siberia, semifinal | 1, 8, 9 |
| el último campeonato de los Urales | 1, 3, 10 |
| SWERC | 1, 12, 13 |

Al sumar salen 5, 21, 12, 2, 1, 4, 6, 1, 4, 4, 1, 0, 1, 1 concursos
para los jugadores 0 a 13. `O(1)`.

Trampas:

- el jugador 11 solo participó en la ronda de calentamiento, así que la
  respuesta es 0;
- algunos concursos los jugaron dos personas: el campeonato
  universitario de 2008 sin el jugador 3, un campeonato de los Urales
  sin el jugador 2 y una selección sin el jugador 1;
- el SWERC del final de la historia también cuenta.

Las trece filas agrupadas se expanden a 22 concursos contados. Contar cada aparición da 63 participaciones y la tabla de catorce respuestas; el jugador 11 no tiene apariciones contadas. Se incluye SWERC y se excluye la última ronda de calentamiento. Las pruebas enumeran todos los identificadores 0..13, de modo que los identificadores originales también aparecen inevitablemente dentro del dominio completo, no como ejemplos mostrados. Nuestros ejemplos propios son 2 (12 concursos) y 7 (uno).

La consulta, la tabla y la salida requieren O(1) tiempo y espacio. Analizar I bytes de entrada cuesta O(I). Python básico lee una línea completa, Rust toda la entrada y Scanner de Java puede conservar un búfer del tamaño del token, de modo que estas versiones pueden necesitar O(I) espacio de entrada. C++ y Go usan estado de análisis acotado. Go optimizado reutiliza 16 bytes y Java optimizado tiene un búfer de 1024 bytes. Las respuestas se obtienen contando los concursos del enunciado, sin búsqueda previa.

## Soluciones optimizadas

Todas las versiones usan la misma tabla de catorce respuestas. Java optimizado sustituye Scanner por un búfer de 1024 bytes y analiza el identificador directamente. Esta tarea solo llama a nextInt y nextLong; los demás auxiliares del analizador general no se usan. Go optimizado lee mediante syscall.Read en 16 bytes, conserva cifras entre lecturas parciales y reintenta después de EINTR. Reutiliza el búfer para la salida y completa escrituras parciales e interrumpidas. Los envíos indicados de Go y Java mejoran tiempo y memoria frente a sus versiones básicas. Una ejecución del juez no demuestra una aceleración reproducible.

## Notas por lenguaje

C++, Go, Python y Rust básicos ya cubren sus familias. Java básico se conserva por claridad y Java optimizado aporta el resultado admisible. Go optimizado ofrece otra implementación más rápida. Compare las mediciones emparejadas de las tablas con los [criterios comunes](../../../docs/RATING_CRITERIA.md), incluido el tick de tiempo y la excepción de memoria estrictamente por debajo de 1024 KB. La alternativa PyPy más lenta se conserva en el archivo privado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1873_implementation.cpp](1873_implementation.cpp) | G++ 13.2 x64 | implementation | O(I) | AC | 0.015 s | 112 KB | 11325583 |
| [1873_implementation.go](1873_implementation.go) | Go 1.14 x64 | implementation | O(I) | AC | 0.031 s | 1072 KB | 11290961 |
| [1873_implementation.java](1873_implementation.java) | Java 1.8 | implementation | O(I) | AC | 0.109 s | 1584 KB | 11290964 |
| [1873_implementation.py](1873_implementation.py) | Python 3.12 x64 | implementation | O(I) | AC | 0.078 s | 388 KB | 11290962 |
| [1873_implementation.rs](1873_implementation.rs) | Rust 1.75 x64 | implementation | O(I) | AC | 0.015 s | 240 KB | 11290966 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1873_implementation_optimized.go](1873_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I) | AC | 0.015 s | 288 KB | 11311200 |
| [1873_implementation_optimized.java](1873_implementation_optimized.java) | Java 1.8 | implementation | O(I) | AC | 0.093 s | 460 KB | 11324804 |
