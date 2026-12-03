# 2025. Maximizar parejas entre grupos

[Timus 2025](https://acm.timus.ru/problem.aspx?space=1&num=2025) · dificultad 60 · math

Problema original de Alexey Danilyuk, del Concurso Regional de Programación por Equipos de los Urales 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `2025_math_optimized.cpp` — #11335689, 0.015 s / 76 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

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

`2025_math_optimized.java`. Java conserva la fórmula de grupos equilibrados. Sean q=N/K y r=N%K: r grupos tienen q+1 personas y K-r tienen q. Calcula en long (N*N-((K-r)*q*q+r*(q+1)*(q+1)))/2. Con N<=10000, el resultado no supera 49995000 y la conversión final a int es exacta. Búferes directos de entrada y salida de 128 bytes reemplazan Scanner y StringBuilder de la versión sencilla con análisis numérico y salida directos. Hasta diez respuestas ocupan como máximo 90 bytes; el emisor también vacía el búfer de forma segura si se llena. Tiempo O(T), aritmética O(1) por caso y espacio auxiliar O(1).

Accepted exacto Java 1.8 #11327424: 0.093 s / 344 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 4/650, memoria 4/650. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. Cumple la meta compartida de solo tiempo, por lo que esta fila Java no lleva asterisco; no hay requisito separado de primer puesto. El registro optimizado documentado antes #11302162 era 0.14 s / 372 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

- `2025_math_optimized.java`: 0.093 s / 344 KB; base didáctica conservada `2025_math.java`: 0.125 s / 1628 KB.

`2025_math_optimized.cpp`. Conserva la fórmula de suma de cuadrados de grupos equilibrados con long long exacto. Sustituye std::cin de la versión sencilla por entrada recargable de 256 bytes y un byte centinela; lee completos los números que cruzan recargas. Reúne respuestas en un búfer fijo de 128 bytes y escribe una vez, en vez de std::cout por caso. Como máximo diez respuestas de hasta 49995000 ocupan 90 bytes. Aritmética O(1) por caso, O(T) total y espacio auxiliar fijo; conserva la versión matemática simple.

**Mediciones históricas anteriores al reenvío de comentarios.** Accepted exacto G++ 13.2 x64 #11327412: 0.015 s / 76 KB. La antigua clasificación de 3066 filas descargada el 2026-11-21 informó tiempo 1/463 y memoria 2/463; se conserva como comparación histórica fechada. La auditoría actual en caché tiene 458 filas rivales elegibles en compiladores C/C++ actuales y puestos 1/459 y 2/459. La política compartida excluye rivales más rápidos que 0.015 s antes de contar o seleccionar grupos de compiladores; solo aplica el mínimo a nuestro tiempo inferior. Empates comparten puesto. Nuestros 76 KB eximen memoria, de modo que solo tiempo cumple diez primeros/15% superior y no hay estrella. El antiguo optimizado #11303661 (0.031 s / 128 KB) y el sencillo conservado #11292869 (0.031 s / 444 KB) son pares independientes, sin mínimos mezclados. Corregir documentación no requiere reenviar.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2025_math_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328621 (Go 1.14 x64): **0.015 s / 980 KB**. Comparación archivada: `2025_math.go` (Go 1.14 x64) — 0.031 s / 1128 KB (#11292876).

## Notas por lenguaje

Python sencillo lee y divide toda la entrada, conserva T respuestas y las une: usa O(T) espacio auxiliar con anchura de caso acotada. La alternativa lee una línea por caso e imprime la respuesta inmediatamente, con O(1) espacio auxiliar aparte de búferes fijos del entorno. La fórmula y la E/S cambian juntas; las ejecuciones en intérpretes distintos no aíslan ninguna causa temporal.

Ningún lenguaje necesita nada especial.

Python queda cubierto por el sencillo CPython 3.12 #11292879 (0.078 s / 448 KB), tiempo 8/219 y memoria exenta. El distinto PyPy 3.10 #11324249 (0.140 s / 224 KB) resta parejas internas mediante k·q·(q−1)/2+r·q; su tiempo guardado 206/219 incumple diez primeros y el límite del 15% superior, 33, por lo que conserva su estrella. Son ejecuciones separadas en intérpretes distintos, no una prueba controlada de que la transformación matemática sea más lenta.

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
