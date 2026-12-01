# 1410. Grieta

[Timus 1410](https://acm.timus.ru/problem.aspx?space=1&num=1410) · dificultad 384 · dp

Problema original de Den Raskovalov (idea de Magaz Asanov), del Campeonato de la Universidad Estatal de los Urales, 29 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se da una frase: las palabras son tramos de letras latinas y cualquier
otro carácter las separa; ninguna palabra se repite sin contar
mayúsculas. Arthur responde con la misma frase tras borrar algunas
palabras, sin cambiar el orden. Una palabra puede durar como mucho
tantos segundos como letras tiene, y dos palabras que estaban juntas en
la frase no pueden quedar ambas. ¿Cuántos segundos puede durar la
respuesta como máximo?

Hasta 10 000 palabras de hasta 100 letras, como mucho 512 KB de
entrada.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

La frase.

## Salida

La duración máxima de la respuesta, en segundos.

## Comprobación

Las pruebas comparan exactamente la salida completa tras quitar sólo el espacio en blanco final. Imprime el entero máximo en forma decimal habitual; espacios iniciales/interiores y tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
You have come a long way
```

Salida:

```
11
```

En el ejemplo la respuesta es «You come long».

## Solución

Dos palabras forman un par prohibido en la respuesta justo cuando
estaban juntas en la frase, así que hay que elegir palabras sin dos
vecinas y con la mayor longitud total. Se recorren las palabras
guardando dos números: el mejor total con la última palabra conservada
y con ella borrada. Una palabra nueva de longitud w da
kept' = dropped + w y dropped' = max(kept, dropped). C++ y Java separan
las palabras al leer; Go y Rust leen primero toda la entrada, y Python
también guarda la lista de palabras. La DP usa dos totales en todas las
versiones. Tiempo `O(L)`, donde L es el tamaño de la entrada.

Detalles a tener en cuenta:

- las palabras deben ser distintas sin contar mayúsculas en toda la
  frase, también en las entradas generadas (gen3, seed 6);
- la frase puede ocupar varias líneas (prueba 02);
- cualquier carácter que no sea letra separa palabras, incluidos
  apóstrofos, dígitos y `=`, y varios separadores seguidos no dan
  palabras vacías (pruebas 04, 05, gen4);
- puede que la entrada no tenga ninguna palabra, y entonces la respuesta
  es 0 (pruebas 03 y 06);
- tomar primero la palabra más larga es un error: en «tiny Enormous
  small» ganan las dos cortas (prueba 08).

## Soluciones optimizadas

La aprobación cualitativa anterior de `1410_dp_optimized.rs` se ha revalidado individualmente frente a `1410_dp.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

La versión optimizada en Rust lee la frase en bloques de tamaño acotado. Conserva la longitud de la palabra actual entre bloques y actualiza los dos estados de programación dinámica al encontrar un separador. También procesa la última palabra si la entrada termina sin separador. El tiempo es O(L) y el espacio adicional es O(1). El envío aceptado usó 208 KB en lugar de 1240 KB y tardó 0,031 s en lugar de 0,046 s.

El conjunto rápido reutiliza las bases C++, Go, Java y Python sin copias idénticas según los [criterios comunes](../../RATING_CRITERIA.md), no una exigencia de primer puesto en ambas métricas. Memoria se ignora sólo estrictamente bajo 1024 KB. Cumplen C++ tiempo 1/60 y Java tiempo 4/23 en la caché. Go cumple límites 0.046 s / 7134.60 KB del único rival exacto. Python 0.078 s / 2012 KB cumple ambos límites de la tercera referencia entre cinco rivales exactos, 0.093 s / 2714.00 KB, así que se elimina su viejo asterisco. Se excluyen rivales menores de 0.015 s y sólo nuestros tiempos usan suelo.

## Notas por lenguaje

Los dos totales DP usan O(1) estado, pero el espacio auxiliar total varía: C++ sencillo transmite caracteres en O(1), Java usa bloques fijos de 64 KiB en O(1), Go y Rust sencillo conservan O(L) bytes de entrada, y Python tiene pico O(L) por entrada completa y lista de palabras de la expresión regular. Rust optimizado usa el bloqueo de entrada estándar con búfer y conserva la palabra incompleta entre bloques fill_buf acotados, con espacio adicional total O(1). Todos recorren O(L) bytes; el DP en sí no necesita lista de palabras.

Rust no tiene rivales elegibles: admisión numérica desconocida, no fallo medido; el asterisco optimizado conserva ese significado. Su revisión previa de lote asistida por modelo está vinculada a `1410_dp_optimized.rs` y al enunciado inglés anterior. Añadir Checking obligatorio cambia esa vinculación; hace falta revalidación antes de reutilizar la aprobación en el auditor.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1410_dp.cpp](1410_dp.cpp) | G++ 13.2 x64 | dp | O(L) | AC | 0.015 s | 108 KB | 11286073 |
| [1410_dp.go](1410_dp.go) | Go 1.14 x64 | dp | O(L) | AC | 0.031 s | 3180 KB | 11286075 |
| [1410_dp.java](1410_dp.java) | Java 1.8 | dp | O(L) | AC | 0.109 s | 568 KB | 11286078 |
| [1410_dp.py](1410_dp.py) | Python 3.12 x64 | dp | O(L) | AC | 0.078 s | 2012 KB | 11286077 |
| [1410_dp.rs](1410_dp.rs) | Rust 1.75 x64 | dp | O(L) | AC | 0.046 s | 1240 KB | 11286079 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1410_dp_optimized.rs](1410_dp_optimized.rs) \* | Rust 1.75 x64 | dp | O(L) | AC | 0.031 s | 208 KB | 11310350 |

\* Accepted; Rust optimizado no tiene clasificación rival elegible.
