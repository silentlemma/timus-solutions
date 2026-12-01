# 1964. Dialectos chinos

[Timus 1964](https://acm.timus.ru/problem.aspx?space=1&num=1964) · difficulty 172 · math

Original problem from Open Ural FU Personal Contest 2013 | by Alexander Ipatov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un universo contiene n elementos distintos y hay k subconjuntos. Solo
se conoce una cota inferior a_i para el tamaño del subconjunto i:
contiene al menos a_i elementos. Hallar el menor número posible de
elementos presentes en todos los k subconjuntos. Los solapamientos son
arbitrarios. Límites: 1 segundo, 64 MB.

## Entrada

Primera línea n,k, con 1≤n≤10⁹ y 2≤k≤20. La segunda da k enteros a_i,
cada uno entre 1 y n, ambos inclusive.

## Salida

Un entero: tamaño mínimo de la intersección de los k conjuntos.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
1000000000 2
800000000 800000000
```

```
600000000
```

```
1000000000 2
500000000 500000000
```

```
0
```

## Solución

En el primer ejemplo cada conjunto puede omitir como máximo 200 000 000
elementos. Incluso con omisiones disjuntas solo se cubren 400 000 000 de
los mil millones: los 600 000 000 restantes son comunes. Las omisiones
disjuntas alcanzan esa cota. En el segundo, los conjuntos pueden ser
mitades distintas del universo y no tener ningún elemento común.

Usar los complementos. Sea b_i=n−a_i: como máximo b_i elementos pueden
faltar del conjunto i. Un elemento está fuera de la intersección si falta
en algún conjunto. La unión de los complementos tiene tamaño a lo sumo
min(n,Σb_i), por lo que la intersección tiene tamaño al menos

max(0,n−Σb_i) = max(0,Σa_i−(k−1)n).

La cota se alcanza. Numerar cíclicamente los elementos 0,…,n−1 y dar
a cada complemento los siguientes b_i números consecutivos, volviendo
a cero al pasar n−1. Como b_i<n, cada complemento tiene exactamente
b_i elementos distintos y el conjunto original exactamente a_i. Estos
tamaños exactos satisfacen también las cotas inferiores.

Si Σb_i<n, los complementos son disjuntos y su unión tiene Σb_i
elementos. Si Σb_i≥n, el recorrido consecutivo visita los n elementos
y la unión es el universo. Se alcanza min(n,Σb_i) en ambos casos,
y por tanto la intersección alcanza la cota inferior.

No hace falta construir conjuntos en el programa: empezar con n,
restar cada n−a_i y reemplazar el resultado negativo por cero.

Tiempo `O(k)` y espacio `O(k)` en estas implementaciones, que guardan
los k valores de entrada. El acumulador usa `O(1)` espacio adicional.

Las cotas son inferiores, no probabilidades ni sucesos independientes.
No basta el conjunto más pequeño ni sumar intersecciones por pares.
Limitar a cero el resultado negativo. La respuesta es como máximo n,
pero las sumas intermedias pueden acercarse a 20·10⁹ y las restas caer
por debajo de −2³¹: usar enteros de 64 bits con signo. Si todos los
a_i=n, la respuesta es n.

## Soluciones optimizadas

`1964_math_optimized.py`. Conserva max(0,N-sum(N-a[i])) por el presupuesto de complementos. Acumula con signo y limita a cero al final; K<=20,N<=10^9 pueden dar un intermedio inferior a32 bits con signo, así que Rust mantiene i64. Mismo argumento de conjuntos y resultado, tiempo O(K). Consume cada cota con el lector de65536bytes, sin lower_bounds. Quedan bloques y un token incompleto; estado aritmético O(1). El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `1964_math.py`: tiempo 0.078 s → 0.156 s; memoria 476 KB → 256 KB.

`1964_math_optimized.rs`. Conserva max(0,N-sum(N-a[i])) por el presupuesto de complementos. Acumula con signo y limita a cero al final; K<=20,N<=10^9 pueden dar un intermedio inferior a32 bits con signo, así que Rust mantiene i64. Mismo argumento de conjuntos y resultado, tiempo O(K). Acumula las K cotas al leer, sin vector ni String de entrada. Estado auxiliar O(1). La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1964_math.rs`: tiempo 0.031 s → 0.046 s; memoria 236 KB → 64 KB.

La solución optimizada en C++ lee con `scanf` en lugar de `iostream` y
resta cada `n − a_i` del acumulador en cuanto lo lee, en lugar de
guardar los k valores en un vector, así que necesita espacio `O(1)`; el
acumulador sigue siendo un entero de 64 bits con signo (`long long`),
porque se restan hasta 20 déficits de hasta 10⁹ cada uno:
{1964_math_optimized.cpp}.

La solución optimizada en Java calcula el mismo número, pero lee la
entrada con `BufferedReader` y `StringTokenizer` en lugar de con
`Scanner`, cuyas expresiones regulares cuestan tiempo y memoria de
preparar: {1964_math_optimized.java}.

### Mejora medida

Estas mediciones históricas emparejadas describen contrapartidas, no una regla de admisión. Cada versión optimizada tiene Accepted y reduce el tiempo o la memoria
al menos un 30% frente a la versión básica del mismo lenguaje. Se
conservan los fuentes básicos. Una reducción negativa indica mayor
coste. El asterisco solo se refiere al objetivo de clasificación.

- `1964_math_optimized.cpp`: reducción de tiempo +51.61%; reducción de
  memoria +73.53%; base: `1964_math.cpp`.

- `1964_math_optimized.java`: reducción de tiempo +25.60%; reducción de
  memoria +68.20%; base: `1964_math.java`.

## Notas por lenguaje

La instantánea del 18 de noviembre de 2026 pertenece a las comparaciones históricas anteriores. La admisión actual usa los [criterios comunes](../../RATING_CRITERIA.md) y la auditoría guardada, sin corte por identificador ni fecha. Se excluyen resultados ajenos inferiores a 0.015 s antes de seleccionar grupos; se mantiene exactamente 0.015 s y solo se aplica ese suelo a nuestro tiempo. Se comparan compiladores actuales de la misma familia de lenguaje y se recurre a versiones antiguas solo cuando no hay rivales actuales. Se conservan los pares históricos de tiempo y memoria.

`1964_math_optimized.py`: los puestos guardados de la familia son 27/27 en tiempo y 2/27 en memoria, pero la admisión usa diez envíos ajenos en PyPy 3.10 x64 exacto. La tercera referencia #11019507 tarda 0,109 s y da un límite temporal efectivo de 0,12535 s. Nuestros 0,156 s lo superan, por lo que se mantiene el asterisco existente. Con nuestros 256 KB solo se exige tiempo. El CPython sencillo intacto usa 476 KB y cumple por su puesto temporal habitual 1/27; ya cubre la posición de Python.

`1964_math_optimized.rs`: no hay resultados ajenos en Rust 1.75, así que la auditoría guardada recurre a dos resultados antiguos, Rust 1.25 y 1.58 x64. Nuestro puesto temporal compartido es 3/3. Con nuestros 64 KB solo se exige tiempo, y el puesto 3 cumple la regla habitual de los diez primeros. La regla de muestra pequeña del compilador exacto no se aplica porque no hay rivales en esa versión. La reducción de memoria medida frente al fuente sencillo es una contrapartida histórica, no una regla de admisión.

Todas las familias de lenguajes usan la misma política. La admisión habitual exige puestos compartidos entre los diez primeros o dentro del 15% superior en todas las métricas exigidas. Con memoria propia inferior a 1024 KB solo se exige tiempo; desde 1024 KB se exigen tiempo y memoria. Si hay 1–10 envíos ajenos en el compilador exacto, se sustituye la admisión por puesto por una referencia en posición min(3, número de rivales), ordenada por tiempo y luego memoria: se permite un 15% de regresión, con al menos un tick mostrado de margen temporal. Ni mejorar nuestra base un 30% ni una meta separada de primer puesto son reglas de admisión. Sin comparador, el resultado es desconocido y requiere evidencia cualitativa vinculada al fuente, no un puesto inventado. Se conservan los asteriscos existentes y los pares de Accepted.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1964_math.cpp](1964_math.cpp) | G++ 13.2 x64 | math | O(k) | AC | 0.031 s | 408 KB | 11292204 |
| [1964_math.go](1964_math.go) | Go 1.14 x64 | math | O(k) | AC | 0.031 s | 1120 KB | 11292206 |
| [1964_math.java](1964_math.java) | Java 1.8 | math | O(k) | AC | 0.125 s | 1648 KB | 11304242 |
| [1964_math.py](1964_math.py) | Python 3.12 x64 | math | O(k) | AC | 0.078 s | 476 KB | 11304244 |
| [1964_math.rs](1964_math.rs) | Rust 1.75 x64 | math | O(k) | AC | 0.031 s | 236 KB | 11292211 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1964_math_optimized.cpp](1964_math_optimized.cpp) | G++ 13.2 x64 | math | O(k) | AC | 0.015 s | 108 KB | 11307259 |
| [1964_math_optimized.java](1964_math_optimized.java) | Java 1.8 | math | O(k) | AC | 0.093 s | 524 KB | 11307263 |
| [1964_math_optimized.py](1964_math_optimized.py) \* | PyPy 3.10 x64 | math | O(K) | AC | 0.156 s | 256 KB | 11325079 |
| [1964_math_optimized.rs](1964_math_optimized.rs) | Rust 1.75 x64 | math | O(K) | AC | 0.046 s | 64 KB | 11325117 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.
