# 1114. Colocar hasta A y B bolas idénticas de dos colores en N cajas

[Timus 1114](https://acm.timus.ru/problem.aspx?space=1&num=1114) · dificultad 194 · combinatorics, math

Problema original de la primera competición de selección del equipo búlgaro para la IOI.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `N` cajas en fila (`1 ≤ N ≤ 20`), `A` bolas rojas idénticas y `B`
bolas azules idénticas (`0 ≤ A, B ≤ 15`). En cada caja puede ir cualquier
número de bolas de cualquier color, las cajas pueden quedar vacías y las
bolas pueden quedar sin usar. Cuenta las distintas colocaciones.

Límite de tiempo: 0,6 segundos. Límite de memoria: 64 MB.

## Entrada

`N A B` en una línea.

## Salida

El número de colocaciones.

## Evaluación

Comparar un token entero exacto. El nuevo Python ejecutó las 5120 ternas legales y 12 entradas del repositorio tanto en CPython 3.12 como en PyPy 3.10; cada entorno lanzó además 12 procesos nuevos para las entradas del repositorio. Las respuestas se contrastaron con DP independiente que distribuye caja por caja y suma todas las cantidades usadas permitidas por color. Incluye cero bolas y el máximo superior a 64 bits con signo. Java conserva por separado su prueba de coeficientes y producto sin signo vinculada al código exacto para las 5120 ternas.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 1 1
```

Salida:

```
9
```

## Solución

Los colores son independientes. Una distribución de hasta `A` bolas
rojas en `N` cajas distintas se extiende de forma única a exactamente `A`
bolas en `N + 1` cajas, poniendo las no usadas en la extra. A la inversa,
se elimina esa caja. Por estrellas y barras hay `C(N + A,N)` formas;
la independencia da `C(N + A,N) × C(N + B,N)`.

Las bases legibles C++, Go, Java y Rust construyen Pascal con `TOP = 40`
y consultan dos valores: tiempo y espacio `O(TOP²)`, con índices necesarios
de hasta 35. Python llama dos veces a `math.comb`, sin tabla. Como los
límites son fijos, todas son `O(1)` respecto al tamaño permitido.
Se conservan las cinco fuentes Accepted originales.

Los coeficientes consultados no superan `C(35,15) = 3247943160 < 2^32`;
esto no afirma que toda la tabla Pascal mayor quepa en 32 bits. El máximo
`10549134770590785600` supera 64 bits con signo, pero es menor que `2^64`.
C++, Go y Rust usan producto sin signo; Java guarda los 64 bits bajos
y los imprime con `Long.toUnsignedString`. Los enteros Python no están
limitados a una palabra de máquina.

## Soluciones optimizadas

Java calcula ambos coeficientes binomiales mediante recurrencia multiplicativa. Cada división es exacta y los productos previos caben en signed long; el producto final puede exceder 64 bits con signo, por lo que se imprime con Long.toUnsignedString.

Go optimizado calcula C(N+A,A) y C(N+B,B) con la misma recurrencia exacta, usando simetría para hacer min(N,A) y min(N,B) pasos. Los coeficientes completos caben en 32 bits, los productos intermedios en uint64 y el resultado final es menor que 2^64. Se eliminan la tabla Pascal y fmt: ioutil.ReadAll y strings.Fields leen tokens, strconv analiza y convierte enteros sin signo, y os escribe la respuesta. Accepted #11331235 mide 0.031 s / 920 KB frente al Go sencillo conservado #11331011, 0.031 s / 1108 KB. Bajo 1024 KB sólo se compara tiempo y esta fuente optimizada cumple.

La alternativa Python conserva el bucle multiplicativo exacto e importa sólo los flujos estándar de sys. Su Accepted PyPy actual #11331155 mide 0.156 s / 252 KB, incumple el tiempo objetivo y mantiene la marca. La base CPython math.comb intacta #11279224 mide 0.078 s / 372 KB y cubre Python. Ahorrar memoria por sí solo no permite la admisión.

Sea I el tamaño de entrada en bytes. Go/Python optimizados leen todo: O(I+A+B) tiempo y O(I) espacio con los tamaños enteros acotados aquí. Go hace como máximo min(N,A)+min(N,B) pasos y usa un búfer decimal fijo; Java requiere O(A+B) pasos y almacenamiento acotado. Se conservan todas las versiones sencillas sustanciales.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): top diez/top 15%, o referencia de muestra pequeña del compilador exacto con un tick mostrado de margen. Bajo 1024 KB sólo se compara tiempo. Go #11331235 cumple el límite de 0.031 s; Pascal sencillo se mantiene para enseñanza.

Las cinco revisiones de comentarios ya tienen Accepted nuevos de las fuentes exactas en las tablas. No se transfieren medidas históricas a otro código. El 0.001 s bruto de C++ se conserva como medida real; la política eleva nuestro tiempo a 0.015 s al comparar.

El código de coeficientes Go optimizado se comparó con DP independiente de distribución por cajas en los 5120 triples legales. El ejecutable Windows real, compilado con Go 1.14.15, pasó los 12 tests guardados y tres variantes de espacios/EOF. Las pruebas independientes Python anteriores siguen válidas para la fuente conservada. Los cinco lenguajes tienen un Accepted válido mediante una versión sencilla o una optimizada distinta.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics.cpp](1114_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(TOP^2) | AC | 0.001 s | 124 KB | 11331140 |
| [1114_combinatorics.go](1114_combinatorics.go) | Go 1.14 x64 | combinatorics | O(TOP^2) | AC | 0.031 s | 1108 KB | 11331011 |
| [1114_combinatorics.java](1114_combinatorics.java) | Java 1.8 | combinatorics | O(TOP^2) | AC | 0.125 s | 1624 KB | 11331045 |
| [1114_combinatorics.py](1114_combinatorics.py) | Python 3.12 x64 | combinatorics | O(1) under fixed bounds | AC | 0.078 s | 372 KB | 11279224 |
| [1114_combinatorics.rs](1114_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(TOP^2) | AC | 0.015 s | 216 KB | 11331108 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics_optimized.go](1114_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(I+A+B) time; O(I) space | AC | 0.031 s | 920 KB | 11331235 |
| [1114_combinatorics_math.java](1114_combinatorics_math.java) | Java 1.8 | combinatorics, math | O(A+B) exact coefficient steps; bounded storage | AC | 0.093 s | 372 KB | 11308284 |
| [1114_combinatorics_optimized.py](1114_combinatorics_optimized.py) \* | PyPy 3.10 x64 | combinatorics | O(A+B) exact coefficient steps; bounded storage | AC | 0.156 s | 252 KB | 11331155 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.
