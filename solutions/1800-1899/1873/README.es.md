# 1873. Crónicas de GOV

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

La consulta, la tabla y como mucho dos dígitos de salida requieren O(1) trabajo y almacenamiento. Contando I bytes de entrada, analizarla cuesta O(I), que se indica en las tablas. Python básico lee la línea completa, Rust básico toda la entrada y PyPy compacto todos los bytes: cada uno puede usar O(I) memoria de entrada. C++/Go usan estado de conversión acotado; Go compacto reutiliza 16 bytes y Java compacto 1024 bytes, espacio O(1) para este token acotado. Scanner puede retener un búfer de separadores/token del tamaño de la entrada; para Java básico una cota segura es O(I). No hay búsqueda fuera de línea ni valores desconocidos inferidos: los comentarios identifican la historia del enunciado como fuente de datos.

## Soluciones optimizadas

Todos usan la misma tabla de catorce valores. Java compacto cambia Scanner por FastInput con 1024 bytes. Main solo llama nextInt→nextLong: omite blancos y acumula directamente el entero acotado. Los métodos UTF-8/cadenas/decimales/anticipación existen, pero esta tarea no los llama. La salida sigue usando System.out.println del valor elegido. Par histórico 0.109 s/1584 KB→0.093 s/460 KB.

Go compacto lee con syscall.Read en 16 bytes, conserva el identificador entre lecturas parciales, reintenta EINTR y reutiliza el array para como mucho dos dígitos y un salto. writeAll termina escrituras parciales y maneja interrupciones. Par 0.031 s/1072 KB→0.015 s/288 KB. PyPy compacto abre descriptores estándar como flujos binarios sin búfer, lee toda la entrada y elige la respuesta precodificada, con O(I) bytes retenidos. Su Accepted 0.140 s/208 KB es menor pero más lento que CPython básico 0.078 s/388 KB; no prueba aceleración entre intérpretes.

C++, Go, Python y Rust básicos ya cumplen sus criterios actuales: los mismos archivos cubren esas familias sin duplicados idénticos. Java básico se conserva para claridad; Java compacto distinto aporta la versión admisible. PyPy compacto opcional queda como alternativa histórica menor con fallo de tiempo conocido. Java didáctico no requiere optimización, se elimina su asterisco; Rust combina función básica y admisible, cumple su regla de compilador exacto y también pierde el marcador obsoleto.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% para todas las familias, solo tiempo estrictamente por debajo de 1024 KB. Con 1–10 rivales exactos se usa la referencia primera/segunda/tercera indicada,15% y al menos un tick de tiempo mostrado. Se excluyen resultados ajenos inferiores a 0.015 s antes de elegir cohortes y se declara fallback antiguo. El antiguo primer puesto para no-C++ y 30% de mejora pertenecía a un perfil histórico, no actual; pares Accepted e IDs permanecen.

En caché C++ tiene 34 rivales actuales, tiempo 1/35 a 112 KB pasa solo tiempo. Go tiene 0 actuales y uno Go 1.3: fallback ordinario base tiempo 2/2 memoria 1/2 a 1072 KB, compacto tiempo 1/2 a 288 KB, ambos pasan. Java tiene 27 actuales: base tiempo 15/28 y memoria 22/28 a 1584 KB falla; compacto tiempo 4/28 a 460 KB pasa. Su memoria 1/28 es descriptiva, no necesaria bajo 1024 KB.

CPython tiene siete rivales exactos; tercero 11230519 a 0.078 s/380 KB da límite por tick 0.093 s, base 0.078 s/388 KB pasa solo tiempo. PyPy tiene 17 exactos: regla ordinaria, compacto tiempo 21/25 en la instantánea familiar actual combinada falla top 10 y 15%, memoria 1/25 no lo exime. Rust tiene dos exactos Rust 1.75, segundo 10823345 a 0.015 s/240 KB da 0.031 s; base 0.015 s/240 KB pasa solo tiempo, memoria 2/3 no lo invalida y no precisa copia aparte. Son cohortes guardadas, no una nueva consulta de un corte calendario preciso del 18 noviembre.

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
| [1873_implementation_optimized.py](1873_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(I) | AC | 0.14 s | 208 KB | 11311240 |
| [1873_implementation_optimized.java](1873_implementation_optimized.java) | Java 1.8 | implementation | O(I) | AC | 0.093 s | 460 KB | 11324804 |

\* PyPy compacto opcional es Accepted pero falla el objetivo numérico de tiempo. CPython básico ya cubre la familia; Java básico se conserva para enseñanza y Java compacto cumple.
