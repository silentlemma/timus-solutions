# 1712. Leer una rejilla giratoria

[Timus 1712](https://acm.timus.ru/problem.aspx?space=1&num=1712) · dificultad 86 · implementation

Problema original de Alex Samsonov, preparado por Alexander Ipatov, de la subregión oriental del NEERC 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0,5 segundos. Memoria: 64 MB.

Una rejilla de 4 × 4 tiene cuatro ventanas. Puesta sobre una hoja de
4 × 4, deja ver cuatro casillas, y en ellas se escriben en orden de
lectura las cuatro letras siguientes de una contraseña de 16 letras.
Luego la rejilla gira 90° en sentido horario, y esto se repite cuatro
veces, así que cada casilla recibe exactamente una letra. Dada la
rejilla en su posición inicial y la hoja llena, recuperar la
contraseña.

## Entrada

Cuatro líneas de la rejilla, con X para una ventana y . para el papel,
y luego cuatro líneas de la hoja: letras latinas de ambos tipos.

Cada fila tiene cuatro caracteres sin espacios internos. Se garantiza rejilla válida: las cuatro orientaciones exponen cada celda exactamente una vez. El papel restante forma una sola pieza conexa por lados. Son garantías de entrada, no casos que el programa deba rechazar o reparar.

## Salida

La contraseña, 16 letras.

## Evaluación

El manifiesto compara tokens: una contraseña de16 letras sensible a mayúsculas. Ignora blancos externos; dividirla, cambiar caso o añadir tokens falla. Casos fijos usan respuestas guardadas y generados el recorrido C++ básico. El generador comprueba papel conectado. Una validación independiente puede plantar contraseñas mediante rotaciones inversas y enumerar rejillas legales conectadas; no es oráculo extra del runner. El ejemplo propio usa esquina conectada y letras distintas de ambos casos.

## Ejemplos

### Ejemplo 1

Entrada:

```
XX..
XX..
....
....
AbEf
CdGh
MnIj
OpKl
```

Salida:

```
AbCdEfGhIjKlMnOp
```

## Solución

Se repite la escritura. En cada una de las cuatro posiciones se juntan
las letras bajo las ventanas fila por fila y de izquierda a derecha, y
luego se gira la rejilla. Un giro horario lleva la casilla (r, c) a
(c, 3 − r), así que la rejilla girada tiene en (r, c) lo que la antigua
tenía en (3 − c, r). `O(1)`.

Trampas:

- dentro de una posición las letras siguen el orden de lectura de las
  ventanas, no el orden en que se hallaron en la posición anterior;
- el giro es horario: girar al revés lee las mismas casillas en otro
  orden (en el test 04 las cuatro ventanas están en una esquina);
- la entrada no tiene espacios, así que leer por palabras funciona en
  cualquier lenguaje.

## Soluciones optimizadas

versión optimizada en Java. Guarda agujeros en una máscara de 16 bits. Cada orientación recorre las dieciséis celdas en orden de lectura y construye la máscara rotada en el mismo paso, usando (r,c)->(c,3-r). La entrada omite blancos sin crear filas de texto; la salida es un arreglo de diecisiete bytes con salto, vaciado antes de terminar. Sin tabla de respuestas ni formato general. Tiempo/espacio O(1) para 4x4; recorrido didáctico separado.

La cobertura actual usa Accepted exactos y los [criterios comunes](../../RATING_CRITERIA.md). Cumplen ambos C++; Go pasa ambas métricas frente a referencia exacta pequeña; Java optimizado cubre rapidez junto a su base legible. CPython básico cubre Python y la alternativa PyPy por coordenadas sigue marcada. Rust recurre explícitamente a versiones antiguas de su familia y ambos fuentes pasan rango temporal ordinario, sin aplicar referencia exacta pequeña. Métricas y registros quedan en tablas.

Python alternativo gira solo coordenadas(r,c)->(c,3-r), ordenándolas antes de leer para mantener orden por filas, sin construir nuevas cadenas de rejilla. Reúne bytes en bytearray. Para4x4 el trabajo y espacio son constantes. Vacía salida antes de os._exit(0); la finalización no garantiza mejoras portables. Se conserva recorrido legible.

La alternativa C++ lee ambos cuadros4x4 por caracteres en arreglos fijos y emite letras visibles con putchar al recorrer orientaciones. La versión Java actual por máscara se explica aparte arriba.

versión optimizada en Rust. Representa la rejilla y la hoja con arreglos fijos de 4×4. Lee bytes directamente, emite las celdas visibles por filas en cada orientación y gira la máscara con otro arreglo fijo. Las cuatro orientaciones del tablero fijo cuestan O(1) tiempo y espacio auxiliar, sin Vec anidados ni una respuesta acumulada. Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

## Notas por lenguaje

Todas las familias siguen [RATING_CRITERIA.md](../../RATING_CRITERIA.md): top 10 o top 15% de métricas necesarias, sustituido por referencia con 1–10 envíos rivales de versión exacta. Se excluyen todos nuestros envíos antes de contar; varios envíos de otro autor cuentan separados, no se cuentan personas únicas. Se excluyen rivales bajo 0.015 s; nuestro tiempo tiene ese mínimo. Bajo 1024 KB solo tiempo. N envíos rivales dan denominador N+1 con candidato, empates comparten puesto. Sin regla del 30% ni primer puesto separado.

PyPy alternativo y CPython básico son observaciones de runtimes distintos, no comparación controlada del mismo intérprete. El respaldo Rust incluye dos envíos1.25 y uno1.58: grupo numérico, no aprobación cualitativa sin rivales. Una base conforme no necesita copia optimizada idéntica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1712_implementation.cpp](1712_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 348 KB | 11303500 |
| [1712_implementation.go](1712_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1076 KB | 11289216 |
| [1712_implementation.java](1712_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.140 s | 1568 KB | 11289222 |
| [1712_implementation.py](1712_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 492 KB | 11303501 |
| [1712_implementation.rs](1712_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 236 KB | 11303502 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1712_implementation_optimized.cpp](1712_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 84 KB | 11303634 |
| [1712_implementation_optimized.java](1712_implementation_optimized.java) | Java 1.8 | implementation | O(1), fixed 4x4 grille | AC | 0.093 s | 332 KB | 11334244 |
| [1712_implementation_optimized.rs](1712_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.046 s | 52 KB | 11324863 |
| [1712_implementation_optimized.py](1712_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(1), fixed 4×4 grid | AC | 0.14 s | 256 KB | 11325478 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.
