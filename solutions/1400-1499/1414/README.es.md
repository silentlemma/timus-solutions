# 1414. Base de datos astronómica

[Timus 1414](https://acm.timus.ru/problem.aspx?space=1&num=1414) · dificultad 430 · sorting, binary_search

Problema original de Pavel Egorov, del Campeonato de la Universidad Estatal de los Urales, 29 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una base de nombres de estrellas empieza con el único nombre «sun».
Siguen hasta 10 000 operaciones, una por línea: «+name» añade un nombre
(puede añadirse de nuevo más tarde) y «?prefix» pide los nombres que
empiezan por el prefijo. Los argumentos son de 1 a 20 letras latinas
minúsculas o cifras. Para cada consulta hay que imprimir el prefijo y
luego los nombres que coinciden en orden de diccionario, sin
repeticiones, cada uno con una sangría de dos espacios, como mucho los
20 primeros.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

Las operaciones.

## Salida

Las respuestas a las consultas.

## Comprobación

Las pruebas comparan exactamente la salida completa quitando sólo espacio en blanco final. Las líneas de prefijos, el orden léxico, dos espacios reales de sangría y saltos de línea interiores importan; respuestas o tokens extra fallan.

## Ejemplos

### Ejemplo 1

Entrada:

```
?e
+earth
+egg
?e
+eagle
+earth
?ea
```

Salida:

```
e
e
  earth
  egg
ea
  eagle
  earth
```

## Solución

Se guardan los nombres en un conjunto ordenado. Los nombres con un
prefijo dado forman un tramo contiguo en orden de diccionario que
empieza donde se insertaría el propio prefijo, así que cada consulta
encuentra ese sitio por búsqueda binaria y avanza mientras el nombre
tenga el prefijo y se hayan impreso menos de 20. C++, Java y Rust usan
sus conjuntos de árbol; Go y Python mantienen un arreglo ordenado e
insertan en él, moviendo como mucho 10 000 referencias por inserción.
`O(Q log Q)` con conjuntos de árbol.

Detalles a tener en cuenta:

- «sun» está en la base desde el principio (prueba 02);
- los nombres añadidos varias veces no se repiten en la respuesta
  (prueba 03);
- solo se imprimen los 20 primeros nombres (prueba 04);
- los nombres tienen cifras, que van antes que las letras (prueba 12);
- se usan dos espacios reales de sangría, como en los ejemplos del repositorio;
  los puntos sólo eran la notación del enunciado original.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1414_sorting.rs` se ha revalidado individualmente frente a `1414_sorting_optimized.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

La revisión C++ mantiene std::set, lower_bound y el límite de veinte nombres. Lee tokens y emite respuestas con búferes fijos de 16 KB, evitando llamadas de C stdio por nombre. No cambian la sangría ni el orden lexicográfico, y no se acumula toda la salida.

Accepted del fuente exacto (G++ 13.2 x64, #11326651: 0.015 s / 900 KB); base didáctica `1414_sorting.cpp`: 0.031 s / 5748 KB. La medición optimizada anterior era 0.125 s / 924 KB. En la comparación guardada del 20 de noviembre de 2026, el puesto de tiempo es 1/58 y de memoria 2/58; por debajo de 1 MiB la regla evalúa solo el puesto de tiempo.

C++ y Rust conservan los conjuntos ordenados y la búsqueda del inicio del prefijo, con veinte nombres distintos como máximo. Escriben salida acotada sin acumular respuestas. C++ actual acumula bloques acotados de 16 KiB y los vacía con fwrite, sin llamadas C stdio por línea. Rust rellena cada nombre hasta veinte bytes con ceros y guarda los arreglos en BTreeSet: cero precede a cualquier carácter válido, preservando el orden léxico y de prefijos propios. Solo se compara la longitud del prefijo consultado. Una respuesta ocupa como máximo 21+20·23=481 bytes, dentro del búfer de 512. El espacio depende de los nombres, no de toda la salida. Se conservan las bases; Go/Python reutilizan bases válidas y Java usa su archivo separado de salida con búfer.

El envío aceptado en Rust 1.75 x64 tarda 0.062 s frente a 0.031 s de la base y usa 292 KB frente a 6144 KB.

El conjunto rápido actual reutiliza Go y Python sencillos y usa C++ y Java optimizados. Java sencilla se conserva para enseñanza, no como objetivo separado: incumple memoria 13/21, mientras la optimizada cumple tiempo 1/21 y memoria 2/21. Python cumple ambos límites de muestra pequeña y se elimina su viejo asterisco sencillo. Rust no tiene clasificación rival elegible; su asterisco optimizado indica admisión numérica desconocida, no fallo medido. Los pares históricos siguen en las tablas.

Escribir cada consulta de prefijo y sus coincidencias al procesarlas con un búfer de salida, sin acumular toda la salida en memoria. El envío aceptado 11324233 tardó 0.125 s y usó 2 896 KB. La versión sencilla tardó 0.156 s y usó 24264 KB.

## Notas por lenguaje

Sean U los nombres distintos, M≤20 su longitud máxima, I bytes de entrada y B bytes acumulados de salida. C++/Java sencillos conservan O(U·M+B), Go sencillo transmite con búfer y usa O(U·M), Python/Rust sencillo retienen entrada y respuestas, O(I+U·M+B). C++/Rust/Java optimizados acotan búferes y guardan O(U·M) nombres. Rust usa nombres de veinte bytes con relleno cero y hasta 481 bytes por consulta en 512 bytes. C++ usa búferes fread/fwrite separados de 16 KiB, no C stdio por línea. Con M y veinte resultados acotados, los conjuntos ordenados tardan O(Q log(U+1)+B); inserciones en arreglos Go/Python pueden costar O(Q·U+B), peor caso O(Q²+B).

Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB. C++ optimizado cumple tiempo 1/58 en la caché. Go tiene dos rivales exactos y límites 0.39445 s / 7429 KB; Python siete, con tercera referencia 0.79005 s / 51938.60 KB; ambas bases cumplen. Java optimizada cumple ambas 1/21 y 2/21. Se excluyen rivales menores de 0.015 s y sólo nuestros tiempos usan suelo; la comparación antigua no es admisión actual.

Rust tiene clasificación numérica desconocida. La revisión previa de lote asistida por modelo cubre sólo `1414_sorting.rs`, no `1414_sorting_optimized.rs`. Añadir Checking cambia la vinculación inglesa; hace falta revalidación antes de reutilizar la aprobación. Bytes de candidato/referencia intactos, sin renovar aprobación ni editar el registro privado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1414_sorting.cpp](1414_sorting.cpp) | G++ 13.2 x64 | sorting | O(Q log Q) | AC | 0.031 s | 5748 KB | 11286098 |
| [1414_sorting.go](1414_sorting.go) | Go 1.14 x64 | sorting | O(Q^2) | AC | 0.031 s | 1868 KB | 11286100 |
| [1414_sorting.java](1414_sorting.java) | Java 1.8 | sorting | O(Q log Q) | AC | 0.156 s | 24264 KB | 11286104 |
| [1414_sorting.py](1414_sorting.py) | Python 3.12 x64 | sorting | O(Q^2) | AC | 0.156 s | 19372 KB | 11286103 |
| [1414_sorting.rs](1414_sorting.rs) | Rust 1.75 x64 | sorting | O(Q log Q) | AC | 0.031 s | 6144 KB | 11286105 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1414_sorting_optimized.cpp](1414_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(Q log Q + output) | AC | 0.015 s | 900 KB | 11326651 |
| [1414_sorting_optimized.rs](1414_sorting_optimized.rs) \* | Rust 1.75 x64 | sorting | O(Q log Q + output) | AC | 0.062 s | 292 KB | 11314990 |
| [1414_sorting_optimized.java](1414_sorting_optimized.java) | Java 1.8 | sorting | O(Q log Q) | AC | 0.125 s | 2 896 KB | 11324233 |

\* Accepted; Rust optimizado no tiene clasificación rival elegible.
