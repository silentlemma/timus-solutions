# 1433. Tetraedros

[Timus 1433](https://acm.timus.ru/problem.aspx?space=1&num=1433) · dificultad 264 · bruteforce, math

Problema original de Pavel Egorov y Stanislav Vasiliev, del Séptimo Campeonato Personal Abierto de la Universidad Estatal de los Urales, 25 de febrero de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos tetraedros regulares del mismo tamaño tienen cada cara pintada de
R, G, B o Y. Los colores se dan en el mismo orden para ambos: la base,
la cara delantera izquierda, la delantera derecha y la trasera. Hay que
imprimir «equal» si un tetraedro puede girarse hasta verse exactamente
como el otro, y «different» si no.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Dos líneas de cuatro letras.

## Salida

«equal» o «different».

## Evaluación

Las pruebas comparan exactamente la salida completa tras quitar sólo espacio en blanco final. El resultado es equal o different en minúsculas; espacios iniciales, tokens extra y otros caracteres fallan. Es modo exacto, no comparación de tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
RGRB
GRRB
```

Salida:

```
equal
```

## Solución

Un giro del tetraedro permuta sus cuatro caras, y los giros dan
exactamente las 12 permutaciones pares: un giro sobre un eje que pasa
por un vértice mueve tres caras en ciclo, medio giro sobre un eje que
pasa por dos aristas opuestas intercambia dos pares, y una permutación
impar, como un solo intercambio, sería una imagen especular. Así que se
prueban los 24 órdenes de las caras, se conservan los que tienen un
número par de inversiones y se mira si alguno convierte la primera
coloración en la segunda. `O(1)`.

Detalles a tener en cuenta:

- las imágenes especulares son distintas: con cuatro colores distintos,
  intercambiar dos caras no es un giro (pruebas 03, 11);
- con un color repetido, cualquier disposición de los mismos colores es
  igual, porque intercambiar las dos caras iguales corrige la paridad
  (pruebas 05, 07, 08, 12).

## Soluciones optimizadas

La aprobación cualitativa anterior de `1433_bruteforce.rs` se ha revalidado individualmente frente a `1433_math.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

`1433_combinatorics.rs`. Sustituye enumeración de permutaciones por prueba directa de rotación tetraédrica. Ordena cuatro colores para comparar multiconjuntos; repetición permite intercambiar caras indistinguibles y corregir paridad; si no, exige paridad par de la única permutación. Arrays de cuatro: tiempo/espacio constantes. Conserva búsqueda sencilla como otro algoritmo.

Frente a `1433_bruteforce.rs`: tiempo 0.031 s → 0.046 s; memoria 224 KB → 60 KB.

Las bases siguen enumerando las doce rotaciones propias. Las variantes matemáticas comparan los multiconjuntos de colores. Si se repite un color, intercambiar dos caras indistinguibles cambia la paridad sin cambiar la coloración: siempre existe un representante par. Con cuatro colores distintos la permutación es única y corresponde a una rotación propia si su número de inversiones es par. Se evita construir todas las coloraciones rotadas. Son cuatro caras y comparaciones exactas. Python también usa flujos de texto existentes.

- `1433_math.cpp`: 0.015 s / 104 KB; base `1433_bruteforce.cpp`: 0.015 s / 360 KB; cambio respecto a la base: tiempo -0.0%, memoria -71.1%.
- `1433_math.java`: 0.093 s / 348 KB; base `1433_bruteforce.java`: 0.125 s / 1568 KB; cambio respecto a la base: tiempo -25.6%, memoria -77.8%.
- `1433_math.py`: 0.109 s / 284 KB; base `1433_bruteforce.py`: 0.078 s / 440 KB; cambio respecto a la base: tiempo +39.7%, memoria -35.5%.

## Notas por lenguaje

Los [criterios comunes](../../RATING_CRITERIA.md) no usan corte de ID/fecha ni límite de memoria a las primeras 1000 filas. Se excluyen rivales menores de 0.015 s y sólo nuestros tiempos usan suelo; memoria se ignora sólo estrictamente bajo 1024 KB. Cohortes normales usan los diez primeros o el 15%, empates y corte redondeado arriba; pequeñas del compilador exacto usan referencia y fluctuación. Muestras vacías implican ranking numérico desconocido, no admisión automática.

Comparaciones actuales guardadas: C++ base/matemático cumplen tiempo 1/49. El único rival Go da 0.046 s / 1196 KB, cumplidos por 0.031 s / 1084 KB. Java matemática de 348 KB cumple tiempo 2/20; Java didáctica incumple tiempo 13/20 y memoria 12/20. CPython sencilla cumple tiempo 0.078 s de nueve rivales; PyPy matemática cumple su límite independiente 0.12535 s de nueve rivales. Ambas ignoran memoria bajo 1024 KB. Los pares originales anteriores son observaciones históricas. La validación previa citó doce pruebas PyPy y 1600 pares de colores independientes; es un estudio anterior, no un nuevo ensayo de todos los lenguajes ni regla de clasificación.

Rust no tiene ranking rival elegible, por lo que la estrella significa admisión numérica desconocida, no fallo. La revisión previa de lote asistida por modelo cubre sólo `1433_bruteforce.rs`, no `1433_combinatorics.rs`. Corregir Checking cambia la vinculación inglesa; hace falta revalidación antes de reutilizar la aprobación. Bytes de candidato/referencia intactos, sin renovar aprobación ni editar el registro privado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1433_bruteforce.cpp](1433_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 360 KB | 11286216 |
| [1433_bruteforce.go](1433_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1084 KB | 11286217 |
| [1433_bruteforce.java](1433_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.125 s | 1568 KB | 11286219 |
| [1433_bruteforce.py](1433_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.078 s | 440 KB | 11286218 |
| [1433_bruteforce.rs](1433_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.031 s | 224 KB | 11286220 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1433_math.cpp](1433_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 104 KB | 11309265 |
| [1433_math.java](1433_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 348 KB | 11309266 |
| [1433_math.py](1433_math.py) | PyPy 3.10 x64 | math | O(1) | AC | 0.109 s | 284 KB | 11309683 |
| [1433_combinatorics.rs](1433_combinatorics.rs) \* | Rust 1.75 x64 | combinatorics | O(1), four faces | AC | 0.046 s | 60 KB | 11325505 |

\* Accepted; Rust optimizado no tiene ranking rival elegible.
