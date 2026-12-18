# 1604. Ordenar letreros repetidos minimizando vecinos iguales

[Timus 1604](https://acm.timus.ru/problem.aspx?space=1&num=1604) · dificultad 139 · greedy

Problema original de Alexander Ipatov (idea de Alexander Toropov), del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay k tipos de señales de límite de velocidad, nᵢ señales del tipo i y
como mucho 10000 señales en total. Hay que colocarlas todas a lo largo
de una carretera para que los conductores cambien de velocidad lo más a
menudo posible: hay un cambio en la primera señal y en cada señal
distinta de la anterior. Vale cualquier orden óptimo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene k, el número de tipos (1 ≤ k ≤ 10000). La segunda contiene k enteros positivos n₁, …, nₖ separados por espacios. Su suma es como máximo 10000.

## Salida

Imprimir exactamente n=Σnᵢ IDs enteros en orden, cada uno en 1..k, usando i exactamente nᵢ veces. Maximizar cambios contando la primera señal como cambio. Se acepta cualquier orden óptimo, no solo el del ejemplo.

## Comprobación

El verificador separa por blancos y exige exactamente n tokens enteros decimales ASCII con signo opcional. Comprueba cada multiplicidad nᵢ; junto con la longitud esto excluye IDs fuera de 1..k. Exige max(0,2 m−n−1) pares adyacentes iguales, con m=max nᵢ: son n−max(0,2 m−n−1) cambios. No compara con el archivo testigo esperado; admite otro orden óptimo y espacios/saltos arbitrarios entre IDs. Rechaza tokens faltantes/extra, cantidades o IDs incorrectos y adyacencias subóptimas.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
3 1 1
```

Salida:

```
1 2 1 3 1
```

Aquí m=3,n=5 y el mínimo de vecinos iguales es 0. El tipo 1 aparece tres veces y los otros una; intercambiar 2 y 3 también es válido.

## Solución

Cambiar de velocidad lo más a menudo posible significa tener los menos
vecinos iguales posibles. Sea m la mayor cantidad y n el total. Las
otras n − m señales parten las m señales del tipo más común en como
mucho n − m + 1 grupos, así que hay al menos max(0, 2 m − n − 1) vecinos
iguales.

Un orden voraz alcanza esa cota: se coloca siempre el tipo con más
señales restantes, salvo que haya sido la señal anterior, y entonces el
tipo con la segunda mayor cantidad. Un montículo da ambos en
`O(log(k+1))`, así que todo el orden cuesta `O(n log(k+1))`.

El voraz alcanza la cota. Si un tipo A tiene M copias y los demás suman K, con M>K+1, el heap alterna A con otro tipo hasta agotar los demás. A sigue siendo el más numeroso después de cada pareja; su sufijo final tiene exactamente M−K−1 adyacencias iguales.

En otro caso, con r señales restantes, mantenemos: el tipo anterior tiene como máximo floor(r/2) copias y cualquier otro, ceil(r/2). Elegimos el tipo más numeroso distinto del anterior. Su nuevo recuento no supera floor((r−1)/2). Si r es impar, como máximo un tipo elegible puede tener ceil(r/2) copias y será elegido; los demás caben en ceil((r−1)/2). Si r es par, esa última cota no cambia. El invariante continúa y siempre existe otro tipo hasta terminar. No hay adyacencias iguales. Así queda probada la optimalidad en ambos casos.

El heap usa O(k) de memoria de trabajo. Las versiones básicas de C++, Java, Python y Rust también guardan O(n) de salida; las de Python y Rust tienen además O(I) de almacenamiento de entrada en el pico, con I igual al número de bytes de entrada e incluidos los contenedores de tokens. Go básico emite la respuesta gradualmente. Go y Java optimizados usan O(k) de datos vivos del algoritmo más búferes fijos; C++ optimizado reserva siempre 10000 enteros para el heap, aunque k sea menor. Son cotas de datos vivos, no medidas de todo el proceso o la JVM.

Las pruebas usan un verificador que cuenta los vecinos iguales y los
compara con la cota. La cota se contrastó con una búsqueda exhaustiva
sobre todos los órdenes de conjuntos pequeños de señales.

Detalles a tener en cuenta:

- los vecinos iguales son inevitables exactamente cuando 2 m > n + 1,
  y el voraz los deja juntos al final (prueba 05); con 2 m = n + 1
  todavía se pueden evitar (pruebas 02 y 04);
- tomar siempre el tipo más común sin mirar la señal anterior lo repite;
  tomar los tipos por turnos sin mirar las cantidades puede agotar los
  otros tipos demasiado pronto (prueba 07).

## Soluciones optimizadas

Python usa una construcción lineal distinta del heap. Elige un tipo A de frecuencia máxima y rellena un arreglo de enteros sin signo de 16 bits con A. En el caso equilibrado reserva sus posiciones pares, completa las pares restantes y vuelve a las impares. Cada grupo restante tiene como máximo tantas copias como A; un grupo que cruza el salto no alcanza su propio tramo par. Si A domina, deja un prefijo de 2M−n copias de A y sustituye una de cada dos posiciones por otros tipos. El prefijo aporta exactamente max(0,2M−n−1) vecinos iguales. Los bloques de entrada de 512 bytes y salida de 128 IDs evitan copias completas del texto; k,n≤10000 garantiza los campos de 16 bits. Tiempo y espacio O(k+n).

C++ empaqueta recuento e ID en count·2¹⁴+kind: ambos son menores que 2¹⁴. Un heap fijo de 10000 enteros sustituye los pares y emite directamente. Go usa un heap tipado para evitar boxing y analiza bytes con bufio.Reader. Java usa una clase comparadora ordinaria en vez de lambda y reutiliza el arreglo extraído al reducir su recuento; la salida con búfer evita guardar toda la respuesta. Todos conservan el voraz demostrado.

Rust conserva BinaryHeap y la lista de salida didácticos, pero convierte directamente los tokens decimales en lugar del parser general. Sigue guardando todo el texto de entrada y las cadenas de salida. La pareja seleccionada de este parser empata en tiempo con la base legible y usa menos memoria; el heap de salida en flujo, redundante y más lento, se archiva en privado.

Las tablas conservan cada pareja Accepted seleccionada. C++ empata en tiempo con menos memoria; Go y Java reducen ambas medidas. Python lineal mejora ambas frente al heap didáctico. El heap Python empaquetado y el Rust de salida en flujo se preservan en privado con sus comentarios. Permanecen las versiones básicas legibles.

## Notas de lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md) se aplican por separado al candidato de cada lenguaje; se ignora memoria solo si ese candidato usa estrictamente menos de 1024 KB. Las bases deben ser correctas y legibles; una base que ya cumple cubre su familia sin duplicado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1604_greedy.cpp](1604_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 292 KB | 11288133 |
| [1604_greedy.go](1604_greedy.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.031 s | 2184 KB | 11288136 |
| [1604_greedy.java](1604_greedy.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.156 s | 3456 KB | 11288142 |
| [1604_greedy.py](1604_greedy.py) | Python 3.12 x64 | greedy | O(n log(k+1)) | AC | 0.093 s | 1776 KB | 11288140 |
| [1604_greedy.rs](1604_greedy.rs) | Rust 1.75 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1044 KB | 11288144 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1604_greedy_optimized.cpp](1604_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 148 KB | 11304457 |
| [1604_greedy_optimized.go](1604_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1108 KB | 11304458 |
| [1604_greedy_optimized.java](1604_greedy_optimized.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.125 s | 1232 KB | 11304459 |
| [1604_constructive_optimized.py](1604_constructive_optimized.py) | Python 3.12 x64 | constructive | O(k+n) | AC | 0.078 s | 944 KB | 11341135 |
| [1604_greedy_parsing_optimized.rs](1604_greedy_parsing_optimized.rs) | Rust 1.75 x64 | greedy, parsing | O(n log(k+1)) | AC | 0.015 s | 1004 KB | 11341055 |

