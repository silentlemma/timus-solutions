# 1326. Chapas

[Timus 1326](https://acm.timus.ru/problem.aspx?space=1&num=1326) · dificultad 391 · bitmask

Problema original con idea de Evgeny Kobzev, preparado por Pavel Atnashev y Alexander Mironenko, del Octavo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 11–16 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

A una colección le faltan N ≤ 20 chapas de botella. Cada una se puede
comprar suelta por su propio precio, y hay M ≤ 100 ofertas de lotes de
chapas, cada una con un precio por el lote entero. Todos los precios son
positivos y como mucho 1000. Hay que hallar el menor dinero que compra
todas las chapas de una lista dada.

Límite de tiempo: 3 segundos. Límite de memoria: 64 MB.

## Entrada

N, 1 ≤ N ≤ 20, y N precios individuales; luego M, 0 ≤ M ≤ 100,
y M lotes: precio, cantidad e IDs. Cada ID está en 1..N y no se repite
dentro del lote. Los precios son positivos y como mucho 1000. Al final
K, 0 ≤ K ≤ N, y los IDs deseados; se pueden comprar extras, K=0 cuesta 0.

## Salida

El menor precio total.

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`): un entero
de coste mínimo, ignorando espacio alrededor. Sin chapas deseadas es 0;
no se imprime lista de compras.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
8
9
10
11
2
12 2 1 2
8 3 2 3 4
3 1 3 4
```

Salida:

```
16
```

## Solución

Solo importan las chapas deseadas, así que reciben los bits de una
máscara de como mucho 20 bits, y cada oferta, una chapa suelta o un
lote, se convierte en un precio y la máscara de las chapas deseadas que
contiene. Sea cheapest[s] el menor dinero que compra al menos las chapas
de s. Alguna oferta comprada tiene que contener la chapa más baja de s,
y tras ella solo quedan las chapas de s que no están en esa oferta:

cheapest[s] = mínimo sobre las ofertas o que contienen la chapa más baja
de s de price(o) + cheapest[s sin las chapas de o].

El conjunto restante es un número menor, así que basta recorrer s en
orden creciente, y cheapest[conjunto completo] es la respuesta. Ninguna
oferta hace falta dos veces: el resto ya no contiene ninguna de sus
chapas. `O(2^K · (N + M))` para K chapas deseadas.

Detalles a tener en cuenta:

- un lote puede salir más barato que una sola de sus chapas suelta, y
  puede contener chapas no deseadas (pruebas 03 y 04);
- la lista de chapas deseadas puede estar vacía, y entonces la respuesta
  es 0 (prueba 02);
- puede no haber ningún lote (prueba 05).

Un DP independiente de selección 0/1 guarda máscaras sobre todas
las N chapas, procesa cada oferta una vez y minimiza sobre superconjuntos
de las deseadas, sin bit pendiente mínimo ni poda de dominancia. En 400
casos pequeños con semilla fija coincide con enumerar todos los
subconjuntos de ofertas y con el main Python real. Se verifican los
casos completos guardados/generados, incluidos N=20 y M=100.

## Soluciones optimizadas

Go y Rust restringen cada oferta a las tapas buscadas y descartan una oferta si otra cubre todas sus tapas por el mismo precio o menos. Entre ofertas idénticas conservan una. Las tapas con menos ofertas se colocan en los bits bajos, porque el menor bit pendiente determina las transiciones. Comprar las tapas por separado cuesta como máximo 20 000, así que la tabla de programación dinámica guarda costes de 16 bits.

La comparación normal guardada admite C++ (tiempo/memoria 2/76) y
Java (1/13 ambas) por top-10. Python usa otro criterio: Accepted exacto
PyPy 3.10 #11284978 `0.296 s / 11124 KB`, tres rivales de esa versión.
La tercera referencia seleccionada fija `1.32940 s / 21238.20 KB` y
cumple ambas. El criterio de grupo pequeño sustituye el de puestos;
1/4 es descriptivo, no fundamento de admisión. Se reutilizan bases
útiles sin copias; véanse los [criterios](../../RATING_CRITERIA.md).

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

Python compara máscaras de chapas concretas, no cantidades. Tras
intersectar con las deseadas, máscaras iguales conservan el menor
precio. S se elimina solo si otra T contiene S (`T & S == S`) y no
cuesta más. Conjuntos distintos de igual tamaño no son intercambiables.
En el ejemplo, la chapa 1 suelta por 8 debe quedar junto al lote de dos
chapas deseadas por 8: ese lote no contiene la 1. Las chapas presentes
en menos ofertas originales reciben bits bajos. Python Accepted real
es PyPy 3.10, tiempo 0.296 s, no predicción portable de un ensayo CPython.

Sean L=N+M, K las chapas deseadas, I bytes y B búferes. C++/Go/Java/Rust
sencillos construyen máscaras/transiciones en `O(LN+KL)` y hacen DP
`O(2^K L)`. Python escanea listas por cada frecuencia (`O(KLN)`),
forma máscaras (`O(LN)`) y elimina dominadas (`O(L²)`): total
`O((K+1)NL+L²+2^K L)` más entrada. Go/Rust rápidos caben en
`O(L²+2^K L)` tras leer; el término exponencial cubre ordenación y
remapeo. La precomputación Python queda incluida.

DP guarda `2^K` costes, hasta KL transiciones, ofertas y mapas. Las
sencillas C++/Go/Java en flujo y Go rápido usan `O(2^K+KL+L+N+B)`;
Rust añade entrada I. Python conserva tokens/listas originales:
`O(I+LN+KL+2^K+B)`. Comprar sueltas limita el óptimo a 20000 y todo
candidato precio+DP a 21000; sumar en u16 es seguro.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1326_bitmask.cpp](1326_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(LN + 2^K L) | AC | 0.078 s | 3884 KB | 11284976 |
| [1326_bitmask.go](1326_bitmask.go) | Go 1.14 x64 | bitmask | O(LN + 2^K L) | AC | 0.125 s | 10076 KB | 11284977 |
| [1326_bitmask.java](1326_bitmask.java) | Java 1.8 | bitmask | O(LN + 2^K L) | AC | 0.218 s | 4428 KB | 11284979 |
| [1326_bitmask.py](1326_bitmask.py) | PyPy 3.10 x64 | bitmask | O((K+1)NL + L^2 + 2^K L) | AC | 0.296 s | 11124 KB | 11284978 |
| [1326_bitmask.rs](1326_bitmask.rs) | Rust 1.75 x64 | bitmask | O(LN + 2^K L) | AC | 0.078 s | 8308 KB | 11284980 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1326_bitmask_optimized.go](1326_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O((N + M)^2 + 2^K·(N + M)) | AC | 0.062 s | 3140 KB | 11310415 |
| [1326_bitmask_optimized.rs](1326_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O((N + M)^2 + 2^K·(N + M)) | AC | 0.078 s | 2188 KB | 11310414 |
