# 1108. Fracciones unitarias que dejan el menor resto positivo

[Timus 1108](https://acm.timus.ru/problem.aspx?space=1&num=1108) · dificultad 252 · math

Problema original de Pavlin Peev.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Elige enteros positivos `a_1 ≤ a_2 ≤ … ≤ a_N` (`1 ≤ N ≤ 18`) de modo que
`1 − (1/a_1 + … + 1/a_N)` sea positivo y lo más pequeño posible.
Imprímelos en ese orden, uno por línea.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

`N`.

## Salida

`a_1`, …, `a_N`, cada uno en su propia línea.

## Evaluación

Se comparan los tokens exactos; los espacios no afectan.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
2
3
7
43
1807
3263443
```

## Solución

Cada fracción se toma de forma voraz: la mayor fracción unitaria que aún
deja algo. Así sale la sucesión de Sylvester `a_1 = 2`,
`a_{k+1} = a_k (a_k − 1) + 1`, y por inducción el resto tras `k` términos
es exactamente `1 / (a_{k+1} − 1)`, de modo que la siguiente mayor
fracción admisible es `1/a_{k+1}`. Que la elección voraz sea además la
mejor para todo `N` es un resultado clásico sobre fracciones egipcias
(Curtiss, 1922).

Los términos se elevan al cuadrado en cada paso: `a_18` tiene unas 26 700
cifras y la salida entera unos 53 000 caracteres, así que hacen falta
enteros grandes. Una multiplicación por término, `O(D²)` con el método
escolar para `D` cifras, basta de sobra.

Detalles a tener en cuenta:

- los enteros de 64 bits se desbordan ya en `a_8`;
- Python se niega por defecto a convertir a texto enteros de más de 4300
  cifras, y `a_16` ya los supera;
- los denominadores deben imprimirse completos, sin notación científica
  ni redondeo.

## Soluciones optimizadas

Se conservan las cinco recurrencias Sylvester claras. Las rápidas calculan a[1]=2,a[k+1]=a[k]^2-a[k]+1 y no construyen un término tras la última salida. Java guarda dígitos int en base 10000, eleva simétricamente por multiplicación escolar en acumuladores long, resta el valor anterior y suma uno con acarreos exactos. Para N <= 18, a[18]<2^131072<10^40960. Por eso, 11000 bloques bastan y cada coeficiente cabe en long. Emite bloques de cuatro dígitos sin cadena gigante.

Python usa Decimal con precisión de 40960 cifras. Como aₖ₊₁ ≤ aₖ², incluso el último producto necesario tiene menos de 40960 cifras decimales. Los cálculos con valores enteros y la salida son exactos sin convertir enteros binarios a decimales.

Las cotas conservadoras son O(D²) de tiempo y O(D) cifras auxiliares.

Conserva recurrencia de Sylvester a_next=a²-a+1 con limbs u32 de base 10^4. Cuadra diagonales una vez y duplica productos cruzados; normaliza scratch u64 reutilizable, resta a y suma uno. Reutiliza vectores y emite grupos de cuatro cifras. Evita calcular el siguiente término inútil después del último impreso, que sí calculaba la base. Con D limbs del mayor término requerido, O(D²) trabajo escolar total y O(D) espacio incluyendo scratch. N<=18 mantiene coeficientes en u64. Conserva la sencilla de base 10^9.

## Notas por lenguaje

Comparación de las versiones optimizadas con sus respectivas versiones básicas según las mediciones de las tablas.

- Java, Python — menos tiempo y memoria.
- Rust — menos memoria con el mismo tiempo.

El tiempo de la versión compacta de Python es inferior al mínimo usado en la comparación. La tabla conserva la lectura del juez. Incluso aplicando el mínimo, esta versión es más rápida que la básica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1108_math.cpp](1108_math.cpp) | G++ 13.2 x64 | math | O(D²) per term | AC | 0.015 s | 232 KB | 11279192 |
| [1108_math.go](1108_math.go) | Go 1.14 x64 | math | O(D²) per term | AC | 0.015 s | 1920 KB | 11279193 |
| [1108_math.java](1108_math.java) | Java 1.8 | math | O(D²) per term | AC | 0.187 s | 6508 KB | 11279195 |
| [1108_math.py](1108_math.py) | Python 3.12 x64 | math | O(D²) per term | AC | 0.031 s | 1144 KB | 11279194 |
| [1108_math.rs](1108_math.rs) | Rust 1.75 x64 | math | O(D²) per term | AC | 0.015 s | 356 KB | 11279196 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1108_math_optimized.java](1108_math_optimized.java) | Java 1.8 | math | O(D²) arithmetic/output bound; O(D) working digits | AC | 0.109 s | 464 KB | 11342474 |
| [1108_math_optimized.py](1108_math_optimized.py) | Python 3.12 x64 | math | O(D²) arithmetic/output bound; O(D) working digits | AC | 0.001 s | 896 KB | 11342572 |
| [1108_math_optimized.rs](1108_math_optimized.rs) | Rust 1.75 x64 | math | O(D²) limb work; O(D) space | AC | 0.015 s | 108 KB | 11342576 |
