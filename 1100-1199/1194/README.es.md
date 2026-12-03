# 1194. Contar pares separados al dividir grupos

[Timus 1194](https://acm.timus.ru/problem.aspx?space=1&num=1194) · dificultad 84 · math

Problema original de Leonid Volkov, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1194_math_optimized.cpp` — #11335775, 0.015 s / 68 KB; `1194_math_optimized.java` — #11335778, 0.093 s / 320 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Un grupo de `N ≤ 20000` participantes contiene `K` parejas permanentes disjuntas. Las divisiones registradas separan un grupo en grupos menores hasta que cada grupo terminal es un participante o una pareja permanente. En cada división se cuentan los pares no ordenados cuyos miembros pasan a grupos hijos distintos. Halla la suma de esas cantidades.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N y K: 2 < N ≤ 20000 y 0 ≤ 2K ≤ N. El grupo inicial tiene número 1; los demás tienen números distintos consecutivos desde 2. Cada línea posterior da el grupo padre, la cantidad de nuevos grupos y los pares (número, tamaño) de sus hijos. La división del padre aparece antes que las de los hijos; la segunda línea describe el grupo 1. Un hijo sin descripción posterior es terminal. El registro completo llega hasta el fin de entrada; los grupos terminales son solteros o parejas permanentes.

## Salida

Un entero: el número total de separaciones de pares.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 1
1 2 2 3 3 3
2 2 4 2 5 1
3 2 6 1 7 2
7 2 8 1 9 1
```

Salida:

```
14
```

## Solución

Cada par no ordenado que no es una pareja permanente se separa una sola vez, al pasar por primera vez a grupos hijos distintos. Las parejas permanentes nunca se separan. La respuesta es `N·(N − 1)/2 − K`; el registro detallado no afecta a la fórmula. La aritmética usa O(1) tiempo y espacio.

Detalles a tener en cuenta:

- las líneas de las divisiones pueden ignorarse por completo, pero una
  solución que suma los pares separados en cada división obtiene el mismo
  número;
- `N·(N − 1)/2` llega a unos `2·10⁸`, que aún cabe en 32 bits, aunque la
  aritmética de 64 bits no cuesta nada aquí.

Una división con tamaños hijos c₁,…,cₜ aporta Σᵢ<ⱼ cᵢcⱼ. Al sumar por el árbol de particiones se cuenta cada par una vez, salvo las parejas en grupos terminales de dos miembros, obteniendo la misma fórmula.

## Soluciones optimizadas

`1194_math_optimized.java`. Conserva n*(n-1)/2-married exacto en int. Igual que antes, los registros jerárquicos tras los dos conteos no afectan ni se analizan. Consume todos los campos numéricos usados antes de emitir. Reutiliza un arreglo de 256 bytes primero para entrada y luego salida, reservando doce bytes por int con signo y revirtiendo solo los dígitos nuevos. Elimina arreglos separados sin sobrescribir datos aún necesarios. Análisis/salida lineales en bytes consumidos, búfer fijo.

**Mediciones históricas anteriores al reenvío de comentarios.** Accepted de fuente exacta Java 1.8 #11327761: 0.093 s / 356 KB. La comparación guardada del 2026-11-20 es tiempo 10/106, memoria 3/106. Cumple el criterio temporal compartido bajo 1024 KB, sin meta independiente de primer puesto ni marca conservada. El registro anterior #11303576 es el par histórico separado 0.125 s / 308 KB. Se conservan bases y mediciones originales de la tabla.

**Mediciones históricas anteriores al reenvío de comentarios.** - `1194_math_optimized.java`: 0.093 s / 356 KB; base didáctica conservada `1194_math.java`: 0.125 s / 1552 KB.

El Accepted seleccionado de fuente exacta CPython 3.12 #11327016 de `1194_math_optimized.py` es 0.078 s / 652 KB; puestos guardados del 2026-11-20: tiempo 4/39, memoria 24/39. Cumple solo por tiempo bajo 1024 KB, sin objetivo separado del lenguaje. El registro histórico PyPy 3.10 #11324849 es 0.125 s / 220 KB; la comparación posterior de ahorro de memoria se refiere a ese par. No se combina su memoria con el tiempo CPython; la fila seleccionada sigue siendo CPython.

`1194_math_optimized.go`. Mantiene pares no ordenados h(h−1)/2 menos las parejas dadas. Solo aritmética escalar y espacio auxiliar constante. Buffers acotados de entrada de 256 bytes y salida de 64 usan syscall.Read/Write de Go 1.14, reintentan EINTR/escrituras parciales y tratan EOF de cero bytes. Elimina inicialización fmt/bufio/os.File. Pruebas Linux y compilación cruzada Windows validan funcionamiento y construcción; las métricas pareadas siguientes vienen de nuestro Accepted exacto en juez Windows. Se conserva fuente didáctica legible.

Frente a `1194_math.go`: tiempo 0.015 s → 0.015 s; memoria 1064 KB → 280 KB.

`1194_math_optimized.cpp`. Conserva N(N-1)/2-K: cada par que no es una pareja permanente se separa una vez, con independencia de las descripciones de partición. Lee solo los dos números iniciales y convierte bytes de C explícitamente para leer y escribir, en lugar del formato entero. El algoritmo y el estado auxiliar tienen tamaño constante.

**Mediciones históricas anteriores al reenvío de comentarios.** Frente a `1194_math.cpp`: tiempo 0.031 s → 0.015 s; memoria 128 KB → 80 KB.

`1194_math_optimized.py`. Lee en bytes solo la primera línea documentada con N y K; no lee el registro de particiones porque el invariante de parejas no depende de él. Imprime N(N-1)/2-K, vacía explícitamente la salida y termina sin la limpieza normal del intérprete. No retiene una cadena ni una lista de tokens de toda la entrada.

Frente a `1194_math.py`: tiempo 0.093 s → 0.125 s; memoria 328 KB → 220 KB.

`1194_math_optimized.rs`. Usa el mismo invariante de parejas leyendo solo dos enteros con signo mediante C. Las descripciones de partición no se almacenan ni procesan. La salida decimal manual evita el formato de Rust y cadenas completas de entrada/salida; con las cotas enteras, tiempo y estado auxiliar son O(1).

Frente a `1194_math.rs`: tiempo 0.015 s → 0.015 s; memoria 208 KB → 48 KB.

## Notas por lenguaje

Todas las versiones calculan solo con N y K; no es necesario analizar el registro. Rigen los [criterios compartidos](../../RATING_CRITERIA.md). La caché ligada a fuentes califica todas las optimizadas y las bases Go/Rust. Las bases C++/Java/Python fallan el umbral numérico y siguen didácticas sin estrella. Bajo 1024 KB solo cuenta tiempo; Go sencillo con 1064 KB usa ambas métricas. Go y Rust carecen de rivales exactos y comparan todas las versiones del mismo lenguaje, sin inventar primer puesto ni admisión solo por mejora.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1194_math.cpp](1194_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.031 s | 128 KB | 11283468 |
| [1194_math.go](1194_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1064 KB | 11283469 |
| [1194_math.java](1194_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1552 KB | 11283472 |
| [1194_math.py](1194_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 328 KB | 11283471 |
| [1194_math.rs](1194_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 208 KB | 11283473 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1194_math_optimized.java](1194_math_optimized.java) | Java 1.8 | math | O(1) arithmetic; header input only | AC | 0.093 s | 320 KB | 11335778 |
| [1194_math_optimized.cpp](1194_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 68 KB | 11335775 |
| [1194_math_optimized.py](1194_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 652 KB | 11327016 |
| [1194_math_optimized.rs](1194_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 48 KB | 11324859 |
| [1194_math_optimized.go](1194_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 280 KB | 11325654 |
