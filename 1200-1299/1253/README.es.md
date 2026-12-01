# 1253. Desplegar plantillas de necrológicas

[Timus 1253](https://acm.timus.ru/problem.aspx?space=1&num=1253) · dificultad 690 · strings

Problema original de Leonid Volkov, del Concurso Abierto por Equipos de la Universidad Estatal de los Urales, 15 de marzo de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `1 ≤ N ≤ 9` plantillas numeradas en orden de entrada. Cada una tiene hasta 1000 caracteres contando saltos internos: letras latinas mayúsculas/minúsculas, dígitos, puntuación y espacios. Hasta 10 referencias `*M`, `1 ≤ M ≤ N`; `*` solo marca referencias. Expandir desde plantilla 1: imprimir texto finito de longitud como máximo 10^6, con espacios/saltos incluidos, o `#`. Los ciclos inalcanzables desde 1 no afectan.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N en primera línea, luego N plantillas, cada una empieza en línea nueva y termina en delimitador `#`, fuera del texto. El salto entre delimitador y plantilla siguiente no pertenece al texto; saltos internos sí. Puede ser vacía. La referencia consume solo `*` y un dígito: `*21` es referencia 2 y carácter 1.

## Salida

El texto desplegado, o `#`.

## Evaluación

`tests/tests.json` usa `exact`: runner elimina blancos finales de la salida/esperada completa antes de comparar, conservando espacios/saltos internos. Es más débil que texto íntegro; el certificado adicional compara todos los bytes de expansión más un salto final del programa, incluidos blancos finales literales. Ciclo alcanzable o longitud mayor que 10^6 exige `#`; exactamente 10^6 y texto vacío valen, ciclo inalcanzable no afecta.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
Start: *2
Again: *3.#
red *3#
leaf#
*4#
```

Salida:

```
Start: red leaf
Again: leaf.
```

## Solución

Desplegar la plantilla 1 no termina nunca justo cuando desde ella se
alcanza un ciclo de referencias; si no, su longitud queda fijada por
`size(i) = caracteres normales + Σ size(plantillas referidas)`. Una
búsqueda en profundidad desde la plantilla 1 calcula esas longitudes y
marca las plantillas que se están desplegando; volver a encontrar una así
es un ciclo. Las longitudes se cortan justo por encima de 10⁶, porque
ocho niveles de diez referencias llegan a 10⁸ · 1000 caracteres. Si no
hay ciclo y `size(1)` ≤ 10⁶, el texto se escribe con la misma recursión.
Tiempo: `O(S + L + 10^N)`, o `O(N(S + L))` en Python, con tamaño de entrada S
y longitud de salida L.

Detalles a tener en cuenta:

- un ciclo entre plantillas a las que la plantilla 1 no llega es
  inofensivo (prueba 03);
- el límite es inclusivo: exactamente 10⁶ caracteres se imprimen, uno
  más ya es `#` (gen1 y gen2);
- el salto de línea justo después de cada `#` separa las plantillas, pero
  los saltos de línea dentro de una plantilla son parte de su texto, y una
  plantilla puede estar vacía;
- los números de plantilla tienen una cifra, así que `*21` es una
  referencia a la plantilla 2 seguida de la cifra 1 (prueba 08).

S es entrada/plantillas retenidas, L longitud finita y B búferes; tras detectar ciclos, profundidad≤N. C++/Java/Rust sencillos guardan resultado completo O(S+L+N+B); Go sencillo guarda entrada/slices y emite en flujo O(S+N+B), sin búfer O(L). Python sencillo memoriza expansiones completas alcanzables O(N·L+S+N). Rápidos C++/Java/Rust emiten spans y saltan vacíos, O(S+N+B), Rust toma prestados spans. Python rápido cachea hasta 4096 bytes por plantilla, O(S+N·4096+N+B). Go rápido tiene arrays fijos, bloque de salida 4096 y un único caché compartido 4096, no por plantilla; también se reservan con entrada corta. Las versiones antiguas sin saltar vacíos pueden efectuar muchas llamadas con salida pequeña; las cotas conservadoras de tiempo lo incluyen.

Modo 3 conserva cuerpos aleatorios con referencias adelante y reserva un enlace por plantilla para formar 1→2→…→N→1, bucle propio si N=1. Tokens completos se limitan a 1000 caracteres y diez referencias. Antes solo añadía *1 al último cuerpo:0 3 2 0 producía plantilla 1 vacía y plantilla 2 *1, sin ciclo alcanzable desde 1. Ahora el modo garantiza rechazo sin invalidar entradas.

## Notas por lenguaje

- Python parte cada plantilla por `*` una sola vez y guarda los
  despliegues ya hechos; los demás lenguajes recorren los caracteres y
  escriben el texto directamente en un búfer.

La caché exacta admite rápidos C++/Python/Rust y ambos Java; evidencia cualitativa Go separada. Go no tiene rivales numéricos, su estrella antigua indica desconocido, no fallo probado. Fuentes de soluciones y pares Accepted intactos.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1253_strings_optimized.go` se ha revalidado individualmente frente a `1253_strings_optimized.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

La versión en C++ calcula primero la longitud de la expansión y luego escribe los tramos literales en el búfer de salida. Omite las referencias cuya expansión es vacía y evita guardar el resultado completo. Con S caracteres de entrada, L de salida y N plantillas, el tiempo es O(S + NL) y el espacio adicional es O(S + N). Las métricas corresponden al envío 11317000.

La versión para Java 1.8 guarda las plantillas en arreglos de bytes, mide la expansión y escribe los tramos en un búfer sin construir el resultado completo. El envío 11317131 tardó 0.062 s y usó 432 KB frente a 0.109 s y 6088 KB de la base.

La versión para Rust 1.75 x64 divide las plantillas en tramos y referencias, mide la expansión y escribe los tramos en un búfer sin construir el resultado completo. El envío 11317130 tardó 0.015 s y usó 212 KB frente a 0.015 s y 2032 KB de la base.

La versión para Python 3.12 x64 calcula primero las longitudes, guarda las expansiones de hasta 4096 bytes y escribe las más largas por partes. El envío 11317128 tardó 0.062 s y usó 660 KB frente a 0.078 s y 4356 KB de la base.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322206 · Go 1.14 x64 №11322207 · Java 1.8 №11322208 · Python 3.12 x64 №11322209 · Rust 1.75 x64 №11322210.

Go calcula las longitudes antes de escribir y emite los fragmentos literales y las referencias en un flujo. Para salidas grandes guarda en caché las expansiones que caben en un búfer fijo. Go 1.14 x64, envío 11322833. Tiempo 0,015 → 0,015 s, memoria 940 → 400 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1253_strings.cpp](1253_strings.cpp) | G++ 13.2 x64 | strings | O(S + L + 10^N) | AC | 0.015 s | 2264 KB | 11322206 |
| [1253_strings.go](1253_strings.go) | Go 1.14 x64 | strings | O(S + L + 10^N) | AC | 0.015 s | 940 KB | 11322207 |
| [1253_strings.java](1253_strings.java) | Java 1.8 | strings | O(S + L + 10^N) | AC | 0.109 s | 6088 KB | 11322208 |
| [1253_strings.py](1253_strings.py) | Python 3.12 x64 | strings | O(N(S + L)) | AC | 0.078 s | 4356 KB | 11322209 |
| [1253_strings.rs](1253_strings.rs) | Rust 1.75 x64 | strings | O(S + L + 10^N) | AC | 0.015 s | 2032 KB | 11322210 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1253_strings_optimized.cpp](1253_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(S + NL) | AC | 0.015 s | 172 KB | 11317000 |
| [1253_strings_optimized.py](1253_strings_optimized.py) | Python 3.12 x64 | strings | O(S + NL) | AC | 0.062 s | 660 KB | 11317128 |
| [1253_strings_optimized.rs](1253_strings_optimized.rs) | Rust 1.75 x64 | strings | O(S + NL) | AC | 0.015 s | 212 KB | 11317130 |
| [1253_strings_optimized.java](1253_strings_optimized.java) | Java 1.8 | strings | O(S + NL) | AC | 0.062 s | 432 KB | 11317131 |
| [1253_strings_optimized.go](1253_strings_optimized.go) \* | Go 1.14 x64 | strings | O(S + L + 10^N) | AC | 0.015 s | 400 KB | 11322833 |

\* Las versiones marcadas aún pueden mejorar su clasificación.
