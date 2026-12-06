# 2025. Maximizar parejas entre grupos

[Timus 2025](https://acm.timus.ru/problem.aspx?space=1&num=2025) · dificultad 60 · math

Problema original de Alexey Danilyuk, del Concurso Regional de Programación por Equipos de los Urales 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Divide `n` objetos distintos en entre dos y `k` grupos no vacíos,
asignando cada objeto a exactamente un grupo. Una pareja no ordenada
aporta uno si sus objetos están en grupos distintos, y cero en otro
caso. Calcula el máximo número de parejas que aportan. Solo se pide el
número, no una partición concreta.

Hay `1 ≤ T ≤ 10` casos independientes, cada uno con `2 ≤ k ≤ n ≤ 10000`.
Límites: 1 segundo y 64 MB.

## Entrada

La primera línea contiene `T`. Cada una de las siguientes `T` líneas
contiene `n` y `k`.

## Salida

Para cada caso, imprime un entero en una línea, respetando el orden de entrada.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
3
7 3
8 4
9 9
```

```
16
24
36
```

## Solución

Lo mejor es usar los k grupos: con menos grupos, alguno tiene al menos
dos objetos, y partirlo añade pares. Con grupos de tamaños s₁, …, s_k,
los pares de grupos distintos son (n² − Σ sᵢ²) / 2, así que la suma de
cuadrados debe ser lo menor posible. Eso ocurre cuando los tamaños
difieren a lo sumo en uno, pues pasar un objeto de un grupo de tamaño a
a uno de tamaño b ≤ a − 2 reduce la suma de cuadrados. Así, r = n mod k
grupos tienen q + 1 objetos y los otros k − r tienen q = n div k, y la
respuesta es (n² − (k − r)·q² − r·(q + 1)²) / 2. `O(1)` por prueba.

Para n=7, k=3, tamaños 3,2,2 dan 3·2+3·2+2·2=16 parejas. Para n=8, k=4, cuatro grupos de dos dan 24. Nueve grupos unitarios dan todas las C(9,2)=36 parejas.

Detalles a tener en cuenta:

- cada par cuenta una vez, de ahí la división entre dos;
- solo aritmética entera, sin medias en coma flotante.

## Soluciones optimizadas

versión optimizada en Java. Java conserva la fórmula de grupos equilibrados. Sean q=N/K y r=N%K: r grupos tienen q+1 personas y K-r tienen q. Calcula en long (N*N-((K-r)*q*q+r*(q+1)*(q+1)))/2. Con N<=10000, el resultado no supera 49995000 y la conversión final a int es exacta. Búferes directos de entrada y salida de 128 bytes reemplazan Scanner y StringBuilder de la versión sencilla con análisis numérico y salida directos. Hasta diez respuestas ocupan como máximo 90 bytes; el emisor también vacía el búfer de forma segura si se llena. Tiempo O(T), aritmética O(1) por caso y espacio auxiliar O(1).

versión optimizada en C++. Conserva la fórmula de suma de cuadrados de grupos equilibrados con long long exacto. Sustituye std::cin de la versión sencilla por entrada recargable de 256 bytes y un byte centinela; lee completos los números que cruzan recargas. Reúne respuestas en un búfer fijo de 128 bytes y escribe una vez, en vez de std::cout por caso. Como máximo diez respuestas de hasta 49995000 ocupan 90 bytes. Aritmética O(1) por caso, O(T) total y espacio auxiliar fijo; conserva la versión matemática simple.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

## Notas por lenguaje

Python sencillo lee y divide toda la entrada, conserva T respuestas y las une: usa O(T) espacio auxiliar con anchura de caso acotada. La alternativa lee una línea por caso e imprime la respuesta inmediatamente, con O(1) espacio auxiliar aparte de búferes fijos del entorno. La fórmula y la E/S cambian juntas; las ejecuciones en intérpretes distintos no aíslan ninguna causa temporal.

Ningún lenguaje necesita nada especial.

La base CPython cubre Python conforme a la política común. La alternativa PyPy resta pares internos mediante k·q·(q−1)/2+r·q; está Accepted pero conserva el asterisco al no cumplir la meta. Intérpretes y entrada/salida distintos impiden atribuir las mediciones solo a la fórmula.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2025_math.cpp](2025_math.cpp) | G++ 13.2 x64 | math | O(T) | AC | 0.031 s | 444 KB | 11292869 |
| [2025_math.go](2025_math.go) | Go 1.14 x64 | math | O(T) | AC | 0.031 s | 1128 KB | 11292876 |
| [2025_math.java](2025_math.java) | Java 1.8 | math | O(T) | AC | 0.125 s | 1628 KB | 11303364 |
| [2025_math.py](2025_math.py) | Python 3.12 x64 | math | O(T) | AC | 0.078 s | 448 KB | 11292879 |
| [2025_math.rs](2025_math.rs) | Rust 1.75 x64 | math | O(T) | AC | 0.031 s | 228 KB | 11292891 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2025_math_optimized.cpp](2025_math_optimized.cpp) | G++ 13.2 x64 | math | O(T) | AC | 0.015 s | 76 KB | 11335689 |
| [2025_math_optimized.java](2025_math_optimized.java) | Java 1.8 | math | O(T) | AC | 0.093 s | 344 KB | 11327424 |
| [2025_math_optimized.py](2025_math_optimized.py) \* | PyPy 3.10 x64 | math | O(T) | AC | 0.140 s | 224 KB | 11324249 |
| [2025_math_optimized.go](2025_math_optimized.go) | Go 1.14 x64 | math | O(T) | AC | 0.015 s | 980 KB | 11328621 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
