# 1127. La torre de cubos más alta con cada uno de sus cuatro lados de un solo color

[Timus 1127](https://acm.timus.ru/problem.aspx?space=1&num=1127) · dificultad 323 · bruteforce

Problema original de Ekaterina Vasilyeva, del sexto concurso universitario de programación de la Universidad Estatal de los Urales, 21 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `N` cubos (`1 < N ≤ 1000`); cada cara de un cubo tiene un color (una
de 10 letras), y las seis caras de un cubo son todas distintas. Las caras
se dan como delantera, derecha, izquierda, trasera, superior e inferior.
Apila tantos cubos como sea posible, girando cada uno como se quiera, de
modo que cada una de las cuatro caras laterales de la torre sea de un solo
color. Imprime la altura.

Límite de tiempo: 0,4 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas de seis letras mayúsculas distintas de color de
`A B C G O R S V W Y` (azur, azul, cian, verde, naranja, rojo, escarlata,
violeta, blanco, amarillo), en el orden de caras indicado.

## Salida

La mayor altura.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
ABCGOR
BGACSV
GCBAWY
CAGBRO
ORSVWY
```

Salida:

```
4
```

## Solución

Una torre queda determinada por el anillo de colores de sus lados:
delantero, derecho, trasero, izquierdo. Un cubo encaja en un anillo si
una de sus 24 orientaciones muestra exactamente ese anillo. Como sus seis
colores son distintos, un cubo muestra cada anillo en como mucho una
orientación, así que contar para cada anillo los cubos que pueden
mostrarlo da la altura de la torre más alta con ese anillo. Las 24
orientaciones se generan una vez a partir de dos cuartos de vuelta, uno
alrededor del eje vertical y otro alrededor del eje izquierda-derecha,
como permutaciones de las seis posiciones de las caras. `O(24·N)`.

Sea R la cantidad de anillos laterales ordenados observados. Sus
cuatro colores son distintos: R <= min(24N, C(C-1)(C-2)(C-3)), C=10.
Las bases guardan O(R) contadores y las 24 rotaciones fijas. Python
añade O(N) tokens de cubos e I bytes de entrada en el pico de split;
Rust conserva I bytes de entrada. Las demás procesan cubos uno a uno
con búferes acotados. El hash cuesta O(1) esperado por actualización;
el mapa ordenado C++ cuesta O(log(R+1)). Con diez colores fijos esto
está acotado, convención de las tablas O(24N). Java optimizado usa O(C⁴) contadores y un búfer de entrada acotado. Solo la versión rápida de Rust procesa tres anillos canónicos por cubo y retiene la entrada, con espacio O(C⁴ + I). Go cuenta las 24 orientaciones.

Detalles a tener en cuenta:

- los giros deben ser rotaciones, no reflexiones: un cuarto de vuelta
  lleva la cara delantera a la derecha, la derecha atrás, y así
  sucesivamente, conservando la orientación;
- la imagen especular de un cubo también encaja: volteada alrededor del
  eje delante-detrás muestra el mismo anillo de lados, solo con arriba y
  abajo intercambiados, y esos no importan;
- en una orientación fija, los colores superior e inferior no importan.

Las respuestas se comprobaron con una construcción aparte de las 24
rotaciones como matrices de permutación con signo y determinante +1 que
actúan sobre las normales de las caras, en todas las pruebas.

## Soluciones optimizadas

Se codifican cuatro colores en base diez para indexar 10 000 contadores. Java cuenta los 24 anillos ordenados, distintos en cada cubo porque sus colores son diferentes. Rust recorre tres pares de caras opuestas e identifica anillos salvo rotación e inversión. Voltear el cubo invierte el anillo.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Rust** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Java precalcula las permutaciones de las caras. Rust coloca primero el menor color y después el menor de sus vecinos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1127_bruteforce.cpp](1127_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(24·N) | AC | 0.015 s | 300 KB | 11279333 |
| [1127_bruteforce.go](1127_bruteforce.go) | Go 1.14 x64 | bruteforce | O(24·N) | AC | 0.031 s | 1344 KB | 11279335 |
| [1127_bruteforce.java](1127_bruteforce.java) | Java 1.8 | bruteforce | O(24·N) | AC | 0.171 s | 6664 KB | 11279344 |
| [1127_bruteforce.py](1127_bruteforce.py) | Python 3.12 x64 | bruteforce | O(24·N) | AC | 0.093 s | 768 KB | 11279338 |
| [1127_bruteforce.rs](1127_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(24·N) | AC | 0.031 s | 440 KB | 11279345 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1127_bruteforce_optimized.rs](1127_bruteforce_optimized.rs) | Rust 1.75 x64 | bruteforce | O(N + C⁴) | AC | 0.015 s | 220 KB | 11311098 |
| [1127_bruteforce_optimized.java](1127_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(24·N+10000) | AC | 0.093 s | 576 KB | 11325009 |
