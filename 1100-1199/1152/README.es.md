# 1152. Vaciar un círculo ponderado con eliminaciones triples

[Timus 1152](https://acm.timus.ru/problem.aspx?space=1&num=1152) · dificultad 155 · bitmask

Problema original de Evgeny Bryzgalov, del campeonato de programación por equipos de los Urales, Perm, abril de 2001, ronda en inglés.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un círculo tiene N posiciones activas, con N entero y 3 ≤ N ≤ 20. Cada posición tiene un peso entero de 1 a 100. En cada movimiento se elige una posición y se vacían ella y sus dos vecinas, cerrando el círculo; las posiciones ya vacías permanecen así. Después de cada movimiento se paga la suma de pesos todavía activos. Calcula el coste total mínimo para vaciar todo el círculo.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero N; la segunda, los N pesos enteros en orden circular.

## Salida

El coste total mínimo.

## Evaluación

Se compara un único entero de coste mínimo con `judging: tokens` en `tests/tests.json`. Los espacios son irrelevantes y los tokens adicionales o ausentes fallan. No se imprime una secuencia de movimientos, así que no hace falta comprobar estrategias arbitrarias.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
1 2 3 4 5 6
```

Salida:

```
6
```

## Solución

El estado es una máscara de posiciones activas. alive(mask) es la suma de sus pesos originales y damage(mask) el coste mínimo para vaciarlas. Una operación centrada en i borra i y sus dos vecinos cíclicos, dejando rest. Se paga alive(rest) y continúa un plan óptimo. Por tanto damage(0)=0 y damage(mask)=min(alive(rest)+damage(rest)) sobre operaciones que borran alguna posición activa. Todo primer movimiento tiene esa forma; elegir una continuación óptima e inducir sobre la cantidad activa demuestra la recurrencia.

Una operación sin cambios no mejora el resultado y se omite. La recursión memorizada solo evalúa estados alcanzables desde el círculo completo: las posiciones borradas son una unión de triples cíclicos. El recorrido independiente en `tests/test_dp.py` confirma 15126 estados con N=20. Cada estado prueba N centros y sumar los pesos supervivientes cuesta O(N), dando O(S·N²) de trabajo recursivo para S estados. Los costes de inicialización y memoria concretos se describen abajo.

El primer movimiento borra tres posiciones y cada movimiento útil posterior al menos una. Hay como máximo N−2 transiciones y N−1 llamadas activas simultáneas. Los solapamientos pueden borrar solo una posición nueva, de modo que ⌈N/3⌉ no acota la profundidad. Los índices son cíclicos y la última operación cuesta cero. El orden importa: conviene eliminar pronto los pesos supervivientes grandes.

`tests/test_dp.py` comprueba independientemente respuestas pequeñas guardadas mediante DP ascendente de todos los subconjuntos y cuenta estados por recorrido directo. Los casos máximos siguen en las pruebas completas de compilador.

En el ejemplo propio, los centros 5 y 2 borran pesos 4,5,6 y después 1,2,3, con coste 6+0. El primer movimiento no elimina peso mayor que 15, así que su coste es al menos 6; la respuesta es óptima.

## Soluciones optimizadas

Sea F(mask)=alive(mask)+damage(mask), F(0)=0. Sustituir la recurrencia básica da F(mask)=alive(mask)+min F(rest). La suma de pesos activos se calcula una vez por estado en lugar de una por transición. Se devuelve F(full)−alive(full). Cambia lo almacenado, no las operaciones permitidas.

C++ usa unordered_map y Go map solo para estados alcanzables, en vez de arreglos o slices densos de las 2^N máscaras. Java guarda claves y valores en dos arreglos int primitivos con direccionamiento abierto, mezcla determinista y sondeo lineal. Duplica a media ocupación, no empaqueta claves en objetos y lee con StreamTokenizer en vez de Scanner. Python usa un diccionario simple en lugar de lru_cache; las cuatro versiones memorizan F.

Cada uno de S estados prueba N centros y suma pesos activos una vez. Con acceso hash esperado amortizado O(1), incluidas ampliaciones, hay O(S·N) tiempo y O(S+N) palabras con recursión. Son cotas esperadas condicionales: crecer geométricamente controla asignaciones, pero no garantiza sondeos constantes para toda clave. Una cota conservadora con colisiones es O(S²N). C++/Java optimizados dispersos no inicializan 2^N celdas. Python básico también supone acceso hash ordinario; las bases nativas densas conservan el coste explícito de inicialización.

Los recibos emparejados registran igual tiempo C++ con menos memoria, y menor tiempo y memoria Go/Java/Python frente a sus bases. Corresponden a programas exactos; la granularidad del reloj limita afirmaciones generales de aceleración de cálculo. Se conservan las bases legibles.

## Notas por lenguaje

C++, Go, Java y Rust básicos reservan arreglos densos de 2^N máscaras; Python básico usa lru_cache con la máscara como clave. Python básico también usa almacenamiento hash disperso mediante lru_cache; su versión optimizada usa un diccionario explícito. Las cuatro versiones optimizadas usan: unordered_map, map, tabla Java creciente de enteros primitivos con sondeo lineal y dict. Rust legible ya cumple y no requiere copia. Las bases densas usan O(2^N+N) espacio, Python básico O(S+N) para caché y recursión. Los lectores completos retienen además la entrada. Las cotas esperadas de hash suponen comportamiento ordinario de búsqueda, no una garantía incondicional del peor caso.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1152_bitmask.cpp](1152_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^N + S·N²) | AC | 0.015 s | 3868 KB | 11280481 |
| [1152_bitmask.go](1152_bitmask.go) | Go 1.14 x64 | bitmask | O(2^N + S·N²) | AC | 0.031 s | 10052 KB | 11280557 |
| [1152_bitmask.java](1152_bitmask.java) | Java 1.8 | bitmask | O(2^N + S·N²) | AC | 0.125 s | 5356 KB | 11280628 |
| [1152_bitmask.py](1152_bitmask.py) | Python 3.12 x64 | bitmask | O(S·N²) expected | AC | 0.625 s | 2420 KB | 11280596 |
| [1152_bitmask.rs](1152_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^N + S·N²) | AC | 0.001 s | 1592 KB | 11280672 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1152_bitmask_optimized.cpp](1152_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.015 s | 496 KB | 11305857 |
| [1152_bitmask_optimized.go](1152_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.015 s | 2504 KB | 11305860 |
| [1152_bitmask_optimized.java](1152_bitmask_optimized.java) | Java 1.8 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.093 s | 976 KB | 11305862 |
| [1152_bitmask_optimized.py](1152_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.203 s | 2268 KB | 11305865 |
