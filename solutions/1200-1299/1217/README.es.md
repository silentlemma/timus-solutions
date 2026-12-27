# 1217. Billetes de la suerte a la vez en Moscú y en San Petersburgo

[Timus 1217](https://acm.timus.ru/problem.aspx?space=1&num=1217) · dificultad 409 · combinatorics

Problema original de Leonid Volkov, del séptimo concurso universitario de programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

El número de un billete tiene `N` cifras, `N` par y como mucho 20, con
ceros a la izquierda permitidos. Es de la suerte en Moscú si sus dos
mitades tienen la misma suma de cifras, y en San Petersburgo si las
cifras de las posiciones impares suman lo mismo que las de las pares.
Hay que contar los billetes de la suerte en ambos sentidos.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Un entero positivo par `2 ≤ N ≤ 20`; los ceros iniciales cuentan como dígitos.

## Salida

El número de esos billetes.

## Evaluación

`tests/tests.json` usa `exact`: compara todo el texto del entero tras quitar espacios en blanco finales del conjunto de la salida. Espacios internos, saltos de línea, ceros iniciales y texto extra siguen siendo significativos. El ejemplo propio de seis dígitos se certifica con DP de dos diferencias que sigue directamente las condiciones originales. Los casos cubren todos los N pares válidos de 2 a 20.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
6700
```

## Solución

Se reparten las posiciones en cuatro grupos según la mitad y la paridad:
`A` y `B` son las posiciones impares y pares de la primera mitad, `C` y
`D` las de la segunda, y cada letra designa también la suma de cifras de
su grupo. Las dos condiciones se escriben `A + B = C + D` y
`A + C = B + D`. Sumándolas sale `A = D` y restándolas `B = C`; y al
revés, esas dos igualdades devuelven ambas condiciones. Los grupos son
independientes, así que la respuesta es

(pares de rellenos de `A` y `D` con sumas iguales) × (pares de rellenos
de `B` y `C` con sumas iguales).

El número de formas de obtener una suma `s` con `k` cifras sale de una
pequeña tabla construida cifra a cifra, y cada factor es la suma sobre
`s` de los productos de dos de esos números. `O(N²)` con constantes
diminutas.

Detalles a tener en cuenta:

- el tamaño de los grupos depende de si `N/2` es impar; contarlos
  posición a posición evita equivocarse;
- la respuesta para `N = 20` es de unos `1.9·10¹⁷`, más de 32 bits pero
  dentro de 64.

La fórmula se comprobó por fuerza bruta con todos los billetes de seis
cifras, y cada `N` par de 2 a 20 se comparó con una solución escrita
aparte.

Las bases solo guardan vectores actual/siguiente de sumas y un número constante de distribuciones emparejadas: `O(N)` entradas auxiliares vivas, no tabla N×N. Hacen `O(N²)` aritmética de enteros acotados. Python usa precisión arbitraria, pero todos los recuentos válidos caben en 64 bits con signo. Inclusión–exclusión usa acumuladores binomiales escalares: `O(N²)` tiempo aritmético y `O(1)` estado, sin tabla DP. Se añaden búferes de entrada/salida/biblioteca; Rust optimizado conserva la línea de entrada H, `O(H)` espacio, mientras Go optimizado reutiliza un búfer fijo de 32 bytes. Estado aritmético constante no significa que todo lector descarte la entrada.

## Soluciones optimizadas

Go, Java y Rust cuentan los pares de grupos de k dígitos con la misma suma sin construir una tabla. Complementan a nueve cada dígito del segundo grupo. Los 2k dígitos nuevos deben sumar 9k. Cuentan las soluciones no negativas con estrellas y barras y excluyen por inclusión y exclusión las posiciones con valor al menos diez. Para j posiciones elegidas, restan diez a cada una y usan la suma 9k − 10j. Multiplican los recuentos independientes. Go reutiliza el búfer de entrada para escribir las cifras decimales de la respuesta de derecha a izquierda. syscall.Read y syscall.Write usan los descriptores estándar, repiten llamadas interrumpidas y completan escrituras parciales.

La caché de fuentes exactos confirma las ocho versiones según los [criterios compartidos](../../../docs/RATING_CRITERIA.md). C++ sencillo con 0.001 s / 192 KB y Python con 0.078 s / 436 KB ya cubren el conjunto rápido sin copias. Bajo 1024 KB solo cuenta tiempo; se quita la estrella obsoleta de Python sencillo. Go sencillo con 1072 KB y Java con 1592 KB exigen ambas métricas y cumplen. Go/Rust usan el grupo del mismo lenguaje en esta caché. C++ conserva su 0.001 s real aunque el mínimo para comparar sea 0.015 s. No hay admisión separada por primer puesto o mejora.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes construyen las tablas de sumas de cifras igual; Python
  usa enteros de precisión arbitraria, los demás de 64 bits.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1217_combinatorics.cpp](1217_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(N²) | AC | 0.001 s | 192 KB | 11283672 |
| [1217_combinatorics.go](1217_combinatorics.go) | Go 1.14 x64 | combinatorics | O(N²) | AC | 0.031 s | 1072 KB | 11283673 |
| [1217_combinatorics.java](1217_combinatorics.java) | Java 1.8 | combinatorics | O(N²) | AC | 0.109 s | 1592 KB | 11283675 |
| [1217_combinatorics.py](1217_combinatorics.py) | Python 3.12 x64 | combinatorics | O(N²) | AC | 0.078 s | 436 KB | 11283674 |
| [1217_combinatorics.rs](1217_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(N²) | AC | 0.031 s | 224 KB | 11283677 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1217_math_optimized.go](1217_math_optimized.go) | Go 1.14 x64 | math | O(N²) | AC | 0.015 s | 292 KB | 11345890 |
| [1217_math_optimized.java](1217_math_optimized.java) | Java 1.8 | math | O(N²) | AC | 0.093 s | 292 KB | 11310353 |
| [1217_math_optimized.rs](1217_math_optimized.rs) | Rust 1.75 x64 | math | O(N²) | AC | 0.015 s | 196 KB | 11310720 |
