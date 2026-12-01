# 2031. Una fila que gira hasta enteros consecutivos

[Timus 2031](https://acm.timus.ru/problem.aspx?space=1&num=2031) · dificultad 88 · bruteforce

Problema original de Nikita Sivukhin, del Concurso Regional de Programación por Equipos de los Urales 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Construye una fila de `n` números decimales que, al girar toda la fila
180 grados, produzca un segmento creciente de enteros positivos
consecutivos. Cada número impreso debe tener exactamente dos cifras: los
de una cifra llevan cero inicial. El giro invierte tanto el orden de los
números como las cifras dentro de cada uno. `0`, `1`, `8` quedan
iguales; `6` y `9` se intercambian. Las demás cifras quedan ilegibles.

Límite de entrada: `1 ≤ n ≤ 99`. Tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

Un entero `n`, la cantidad de palabras numéricas en la fila.

## Salida

Cualquier fila válida de `n` números de dos cifras separados por
espacios. Si no existe, imprime exactamente `Glupenky Pierre`. Los
valores girados deben ser positivos, por lo que `00` no vale. Conserva
los ceros iniciales de las demás palabras.

## Evaluación

Un comprobador gira la fila impresa y verifica que se obtiene una serie
de enteros positivos consecutivos, cada uno con dos dígitos legibles; la
imposibilidad solo se acepta si no existe tal serie. Se acepta cualquier
fila válida.

## Ejemplos

```
3
```

```
16 06 68
```

```
5
```

```
Glupenky Pierre
```

## Solución

Solo las cifras 0, 1, 6, 8 y 9 se leen al revés, así que tras el giro
solo pueden aparecer los números del 1 al 99 formados por ellas. Se
recorren 1 … 99, se cuenta la racha actual de números legibles
consecutivos y se para cuando llega a n en algún número r. Entonces se
imprimen r, r − 1, …, r − n + 1 al revés: de cada número, primero la
cifra de las unidades girada y luego la de las decenas girada, así que
la fila girada lee la racha en orden creciente. Si ninguna racha es lo
bastante larga, la respuesta es `Glupenky Pierre`. `O(100 + n)`.

La respuesta construida ocupa O(n) caracteres, además del estado de recorrido O(1) y el mapa fijo de cifras. Una fila legal posible tiene n≤4, por lo que el dominio fijo de dos cifras acota tanto el trabajo como el almacenamiento de salida; la imposibilidad devuelve un mensaje de longitud constante. El único entero de entrada especificado también ocupa espacio acotado.

El primer ejemplo gira 16 06 68 hasta 89 90 91. El segundo pide cinco etiquetas, más que la racha máxima de cuatro. Las pruebas conservan cada n=1..99 exactamente una vez, incluidos 2 y 99 como regresiones ordinarias del dominio numérico completo; ya no son ejemplos de documentación.

Los números legibles son 1, 6, 8, 9, 10, 11, 16, 18, 19, 60, 61, 66, 68,
69, 80, 81, 86, 88, 89, 90, 91, 96, 98, 99; las rachas más largas, 8–11
y 88–91, tienen cuatro números, así que solo n ≤ 4 tiene respuesta.

Detalles a tener en cuenta:

- al girar, el 6 y el 9 se intercambian;
- se conserva el cero inicial: 01 al revés es 10;
- 00 se convertiría en 0, que no es positivo.

## Soluciones optimizadas

`2031_bruteforce_optimized.py`. Mantiene recorrido de objetivos 1..99 y mapa de dígitos invertidos del enunciado. Tras la primera racha de n objetivos válidos emite etiquetas en orden inverso; si no existe, conserva Glupenky Pierre exacto. No cambia la búsqueda; en Python solo cambia entrada/ejecución y conserva la sencilla. O(99+n) tiempo, salida acotada por el dominio de dos dígitos. La fila Accepted indica el runtime real y sus medidas emparejadas. Vacía salida antes de os._exit(0), que omite cierre del intérprete; la mejora medida de memoria depende del runtime y no implica aceleración asintótica.

Frente a `2031_bruteforce.py`: tiempo 0.078 s → 0.14 s; memoria 420 KB → 232 KB.

`2031_bruteforce_optimized.rs`. Conserva recorrido 1..99 y mapa exacto de dígitos invertidos. Emite cada etiqueta de dos bytes por runtime C sin construir String, y lee el entero sin retener texto. Mantiene inversión de objetivos, ceros iniciales y mensaje de fallo exacto. O(99+n) tiempo y O(1) espacio auxiliar; conserva solver sencillo con String.

Frente a `2031_bruteforce.rs`: tiempo 0.015 s → 0.015 s; memoria 204 KB → 56 KB.

La solución optimizada en C++ lee `n` con `getchar` e imprime las cifras
una a una con `putchar`, sin `iostream` y sin construir una cadena:
88 KB en lugar de 368 KB, con el mismo tiempo.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2031_bruteforce_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328623 (Go 1.14 x64): **0.015 s / 944 KB**. Comparación archivada: `2031_bruteforce.go` (Go 1.14 x64) — 0.031 s / 1152 KB (#11303665).

## Notas por lenguaje

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): normalmente diez primeros o 15% superior, sustituidos por referencia/tick prescritos con 1–10 rivales exactos; nuestra memoria bajo 1024 KB queda exenta. Se excluyen tiempos ajenos inferiores a 0.015 s antes de contar/seleccionar; solo se normalizan nuestros tiempos inferiores. No hay primer puesto separado ni admisión por mejora del 30%.

El PyPy distinto #11325493 (0.140 s / 232 KB) tiene tiempo guardado 44/46 y memoria 3/46. La memoria bajo 1024 KB queda exenta, pero el tiempo incumple diez primeros y el límite del 15% superior, 7, por lo que conserva el único marcador. La base CPython #11303666 (0.078 s / 420 KB), tiempo 2/46, ya cubre Python sin copia. Son mediciones de intérpretes distintos, no una comparación controlada de velocidad. Ambos Rust tienen tiempo 1/4 con recurso explícito a todas las versiones del lenguaje: no hay rivales actuales, pero quedan tres elegibles en Rust 1.25 y 1.9 tras excluir resultados antiguos inferiores a 0.015 s. Sus memorias de 204 y 56 KB quedan exentas; cumplen por tiempo, no por otra regla de mejora. Go tiene dos rivales de versión exacta: se elige el segundo #10787695 (0.015 s / 1152 KB), con límite temporal obligatorio de 0.031 s y memoria de 1324.80 KB para la base de 1152 KB. Go optimizado de 944 KB solo compara tiempo. Java base, tiempo 15/258, cumple el límite del 15% superior, 39, con memoria exenta. Se conservan todas las versiones sencillas significativas y las optimizadas distintas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2031_bruteforce.cpp](2031_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(100+n) | AC | 0.015 s | 368 KB | 11303664 |
| [2031_bruteforce.go](2031_bruteforce.go) | Go 1.14 x64 | bruteforce | O(100+n) | AC | 0.031 s | 1152 KB | 11303665 |
| [2031_bruteforce.java](2031_bruteforce.java) | Java 1.8 | bruteforce | O(100+n) | AC | 0.093 s | 440 KB | 11303530 |
| [2031_bruteforce.py](2031_bruteforce.py) | Python 3.12 x64 | bruteforce | O(100+n) | AC | 0.078 s | 420 KB | 11303666 |
| [2031_bruteforce.rs](2031_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(100+n) | AC | 0.015 s | 204 KB | 11303667 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2031_bruteforce_optimized.cpp](2031_bruteforce_optimized.cpp) | G++ 13.2 x64 | bruteforce | O(100+n) | AC | 0.015 s | 88 KB | 11303668 |
| [2031_bruteforce_optimized.py](2031_bruteforce_optimized.py) \* | PyPy 3.10 x64 | bruteforce | O(99+n), fixed two-digit bound | AC | 0.14 s | 232 KB | 11325493 |
| [2031_bruteforce_optimized.rs](2031_bruteforce_optimized.rs) | Rust 1.75 x64 | bruteforce | O(99+n) time; O(1) auxiliary space | AC | 0.015 s | 56 KB | 11325510 |
| [2031_bruteforce_optimized.go](2031_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(100+n) | AC | 0.015 s | 944 KB | 11328623 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
