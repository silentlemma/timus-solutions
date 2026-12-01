# 1289. Billete de ida

[Timus 1289](https://acm.timus.ru/problem.aspx?space=1&num=1289) · dificultad 399 · math

Problema original de Leonid Volkov, del Concurso Individual de la Universidad Estatal de los Urales 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los compartimentos de una nave están numerados de 0 a 10^N − 1, cada
número escrito con exactamente N cifras, ceros a la izquierda incluidos;
N es par y como mucho 200 000. Un compartimento vuelve libre de mineral
cuando la raíz digital de la primera mitad de su número es igual a la de
la segunda mitad. Hay que contar esos compartimentos.

La raíz digital de un número se obtiene sumando sus cifras una y otra
vez hasta que queda una sola cifra; la raíz digital de 0 es 0.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El número par N.

## Salida

La cantidad, completa.

## Comprobación

Como en `tests.json`, se compara un único entero decimal no negativo
completo y canónico. Los blancos alrededor no importan; ceros iniciales,
tokens extra o cifras omitidas no coinciden. Se compara todo el número,
incluso cuando tiene 200000 cifras.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
```

Salida:

```
11108890
```

## Solución

Sea m = N / 2 y tomemos una mitad, un número de 0 a 10^m − 1. Su raíz
digital es 0 solo para el número 0. Para los positivos la raíz digital
recorre 1, 2, …, 9, 1, 2, … y 10^m − 1 es múltiplo de 9, así que cada
raíz de 1 a 9 la tienen exactamente k = (10^m − 1) / 9 números, donde
k = 11…1 se escribe con m unos. La cantidad es, por tanto,

1 + 9 · k².

Tiene hasta 200 000 cifras, pero no hace falta aritmética de enteros
grandes. Como 9 · k = 10^m − 1, resulta 9 · k² = k · 10^m − k: m unos
seguidos de m ceros, menos m unos. Para m ≥ 2 esa resta da
1…1 0 8…8 9 (m − 1 unos, m − 1 ochos), y sumar 1 convierte el 89 final
en 90:

- m = 0: 1;
- m = 1: 10;
- m ≥ 2: m − 1 unos, un 0, m − 2 ochos y luego 90.

Por ejemplo, N = 6 da 110890. La respuesta se imprime como texto,
`O(N+1)` de tiempo y espacio auxiliar: los cinco fuentes sencillos
construyen la respuesta completa, incluidas cadenas repetidas temporales
o builders. El `+1` incluye el resultado de una cifra con `N=0`. Texto
de entrada y búferes de E/S se cuentan aparte: Python y Rust leen toda
la entrada, Java su línea. Se construye texto, sin una operación sobre
enteros gigantes que exija desactivar el límite de conversión de cifras.

Detalles a tener en cuenta:

- con N = 0 hay un compartimento, y cuenta (prueba 02);
- N = 2 no sigue el patrón general (prueba gen4);
- la respuesta para N = 200 000 tiene 200 000 cifras (prueba gen3).

## Soluciones optimizadas

La aprobación cualitativa anterior de `1289_math_optimized.go` se ha revalidado individualmente frente a `1289_math.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Go y Rust optimizados emiten las mismas secuencias en flujo: para
`h=N/2`, `h=0` da 1 y `h=1` da 10; en otro caso son `h−1` unos,
un cero, `h−2` ochos y 90. Tiempo `O(N+1)`, proporcional a la salida.
Cada bloque repetido tiene hasta 1024 bytes: espacio de salida `O(B)`
independiente de `N`, incluidos búferes fijos de E/S. Rust guarda además
la línea de entrada de longitud `L`, total `O(B+L)`; el formato normal
solo contiene un entero acotado. No almacenan toda la respuesta.

Los fuentes base [1289_math.cpp](1289_math.cpp), [1289_math.java](1289_math.java)
y [1289_math.py](1289_math.py) ya cubren posiciones rápidas sin duplicados.
La auditoría guardada admite Java (`0.093 s / 1272 KB`) por ranking
ordinario en ambas métricas; C++ (`0.001 s / 396 KB`), Python
(`0.078 s / 648 KB`) y ambos Rust por ranking ordinario de tiempo.
Por debajo de 1024 KB solo se exige tiempo. Se conservan las medidas
crudas de 0.001 segundos: los [criterios compartidos](../../RATING_CRITERIA.md)
elevan solo nuestro tiempo a 0.015 segundos para comparar, excluyendo
los registros rivales más rápidos.

Go no tiene referencia numérica. Su fuente optimizado intacto tiene una
revisión cualitativa previa asistida por modelo; añadir Comprobación cambia
su vínculo con el enunciado y requiere seguimiento explícito. Se conserva
la marca Go, distinguiendo ranking desconocido de fallo. Las versiones
sencillas significativas se conservan sin asteriscos de meta. Ningún
fuente ni par de mediciones Accepted cambia.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Python: desde la 3.11, convertir a texto un entero de más de 4300
  cifras da error si no se levanta el límite, otra razón para construir
  las cifras directamente.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1289_math.cpp](1289_math.cpp) | G++ 13.2 x64 | math | O(N+1) | AC | 0.001 s | 396 KB | 11284549 |
| [1289_math.go](1289_math.go) | Go 1.14 x64 | math | O(N+1) | AC | 0.015 s | 1688 KB | 11284552 |
| [1289_math.java](1289_math.java) | Java 1.8 | math | O(N+1) | AC | 0.093 s | 1272 KB | 11284557 |
| [1289_math.py](1289_math.py) | Python 3.12 x64 | math | O(N+1) | AC | 0.078 s | 648 KB | 11284553 |
| [1289_math.rs](1289_math.rs) | Rust 1.75 x64 | math | O(N+1) | AC | 0.001 s | 596 KB | 11284561 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1289_math_optimized.go](1289_math_optimized.go) \* | Go 1.14 x64 | math | O(N+1) | AC | 0.015 s | 904 KB | 11311103 |
| [1289_math_optimized.rs](1289_math_optimized.rs) | Rust 1.75 x64 | math | O(N+1) | AC | 0.015 s | 180 KB | 11310566 |

\* Go tiene Accepted, sin referencia numérica de ranking. La revisión cualitativa previa requiere la comprobación de su vínculo con el enunciado indicada arriba; la marca no afirma un fallo medido.
