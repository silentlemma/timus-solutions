# 1712. Rejilla de cifrado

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

Manifiesto `judging: tokens`: un único token de 16 letras con mayúsculas exactas. Ignora blancos exteriores; separar contraseña, cambiar caso o añadir token falla. Pruebas independientes plantan contraseñas mediante giros inversos y verifican todas las rejillas legales de papel conexo; generador también exige papel conexo. Ejemplo propio con huecos en esquina y letras mixtas distintas; anterior conservado 11.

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

Validación independiente planta textos conocidos y prueba todas las rejillas válidas conexas; no afirma nueva ejecución de un Accepted archivado.

## Soluciones optimizadas

`1712_implementation_optimized.java`. Guarda agujeros en una máscara de 16 bits. Cada orientación recorre las dieciséis celdas en orden de lectura y construye la máscara rotada en el mismo paso, usando (r,c)->(c,3-r). La entrada omite blancos sin crear filas de texto; la salida es un arreglo de diecisiete bytes con salto, vaciado antes de terminar. Sin tabla de respuestas ni formato general. Tiempo/espacio O(1) para 4x4; recorrido didáctico separado.

Java históricas #11327758 (0.093 s / 384KB) y #11303503 (0.109 s / 348KB) corresponden a revisiones previas. El nuevo recorrido y E/S tienen Accepted propio #11334244: 0.093 s / 332 KB. Pasaron trece casos locales y las 184 rejillas legales conectadas; solo el resultado del juez acredita rendimiento.

Accepted del código actual exacto #11334244: 0.093 s / 332 KB. Cumple la política común; con memoria menor de 1024KB solo se compara tiempo. Se conserva la base didáctica.

`1712_implementation_optimized.py`. Conserva cuatro giros horarios, rotando solo coordenadas de huecos (r,c)->(c,3-r), sin reconstruir cuatro cadenas por giro. Ordena huecos antes de leer para mantener orden por filas y reúne bytes en bytearray. Con cuadrícula fija 4×4 tiempo y espacio son constantes; mantiene la garantía de rejilla válida. La fila Accepted indica el runtime real y sus medidas emparejadas. Vacía salida antes de os._exit(0), que omite cierre del intérprete; la mejora medida de memoria depende del runtime y no implica aceleración asintótica.

Frente a `1712_implementation.py`: tiempo 0.078 s → 0.14 s; memoria 492 KB → 256 KB.

Descripción y mediciones históricas de la revisión anterior: Las soluciones optimizadas (C++, Java) leen los dos cuadrados carácter a
carácter en arreglos fijos de 4 × 4 en lugar de leer palabras, e
imprimen las letras de la contraseña según las encuentran (C++) o las
reúnen en un arreglo de 17 bytes (Java). Java además reutiliza un
arreglo para la rejilla girada en lugar de crear uno nuevo en cada giro.
C++: 84 KB en lugar de 348 KB, con el mismo tiempo; Java: 0.109 s en
lugar de 0.140 s y 348 KB en lugar de 1568 KB.

`1712_implementation_optimized.rs`. Representa la rejilla y la hoja con arreglos fijos de 4×4. Lee bytes directamente, emite las celdas visibles por filas en cada orientación y gira la máscara con otro arreglo fijo. Las cuatro orientaciones del tablero fijo cuestan O(1) tiempo y espacio auxiliar, sin Vec anidados ni una respuesta acumulada. Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `1712_implementation.rs`: tiempo 0.031 s → 0.046 s; memoria 236 KB → 52 KB.

## Notas por lenguaje

Todas las familias siguen [RATING_CRITERIA.md](../../RATING_CRITERIA.md): top 10 o top 15% de métricas necesarias, sustituido por referencia con 1–10 envíos rivales de versión exacta. Se excluyen todos nuestros envíos antes de contar; varios envíos de otro autor cuentan separados, no se cuentan personas únicas. Se excluyen rivales bajo 0.015 s; nuestro tiempo tiene ese mínimo. Bajo 1024 KB solo tiempo. N envíos rivales dan denominador N+1 con candidato, empates comparten puesto. Sin regla del 30% ni primer puesto separado.

Ambos C++ bajo 1024 KB pasan tiempo 1/107 con 106 envíos rivales actuales aptos. Go 3 rivales exactos, tercero #9181645 (0.046 s /980 KB), límites 0.062 s /1127 KB; nuestro 0.031 s /1076 KB cumple ambas. Accepted del código actual exacto #11334244: 0.093 s / 332 KB. Cumple la política común; con memoria menor de 1024KB solo se compara tiempo. Se conserva la base didáctica.

Base CPython 0.078 s /492 KB cubre Python, tiempo 1/43. PyPy distinta 0.140 s /256 KB tiempo 36/43 falla y mantiene asterisco; memoria 1/43 no rescata. Son pares de runtimes distintos, no prueba controlada del mismo intérprete. Rust sin rivales actuales tiene 3 envíos antiguos aptos del mismo lenguaje: 2 Rust 1.25 y 1 Rust 1.58. Fallback documentado da tiempo ordinario 3/4 a ambos Rust bajo 1024 KB, pasando top 10. Regla pequeña exacta no aplica a versiones antiguas. Rust pasa numéricamente por fallback, no por excepción de mejora sin rivales. Base apta no requiere copia.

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
