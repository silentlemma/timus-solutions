# 1590. Contar subcadenas distintas

[Timus 1590](https://acm.timus.ru/problem.aspx?space=1&num=1590) · dificultad 186 · strings

Problema original de Alexey Zhevak, de la subregión oriental del NEERC del ACM ICPC 2007–2008, Ekaterimburgo, 27 de octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una cadena no vacía de `N ≤ 5000` letras latinas minúsculas, cuenta sus subcadenas contiguas distintas y no vacías. Tiempo: 2 segundos. Memoria: 64 MB.

## Entrada

La cadena.

## Salida

El número de subcadenas distintas.

## Evaluación

Las pruebas comparan toda la salida quitando solo blancos finales. Emita un conteo entero decimal. Blancos iniciales, espaciado interno cambiado y tokens extra siguen significativos: comparación textual exacta, no tokens separados por blancos arbitrarios.

## Ejemplos

### Ejemplo 1

Entrada:

```
aaba
```

Salida:

```
8
```

## Solución

El algoritmo sencillo recomendado ordena todos los sufijos. El que empieza
en `i` tiene `N−i` prefijos no vacíos. Los ya vistos son exactamente los
prefijos compartidos con el sufijo anterior: todos los sufijos con cierto
prefijo ocupan un intervalo continuo en orden lexicográfico. La respuesta
es `N(N+1)/2` menos la suma de LCP entre sufijos adyacentes. El primero
aporta todos sus prefijos. Cada subcadena distinta se cuenta una sola vez.

Las cinco fuentes `sorting_strings` usan este algoritmo directo. Cada
comparación puede leer `O(N)` caracteres, por lo que el tiempo peor es
`O(N² log N)`. Las vistas C++, slices Go y slices prestados Rust necesitan
`O(N)` espacio auxiliar. Java 8 y Python bytes copian las subcadenas y
necesitan `O(N²)` espacio. Python busca el LCP por búsqueda binaria sobre
igualdad de prefijos, con comparaciones de bytes en C; conserva la cota
temporal. Las cinco implementaciones fueron aceptadas.

También se conservan los cinco autómatas de sufijos originales. Cada
estado agrupa subcadenas con las mismas posiciones finales y contribuye
`len(v)−len(link(v))` longitudes distintas. La suma sobre estados no raíz
da la respuesta en `O(N)` tiempo y espacio para el alfabeto fijo de 26.
Los clones copian transiciones y heredan el enlace de sufijo anterior.

## Soluciones optimizadas

`1590_strings_optimized.py`. Mantiene autómata de sufijos, redirección exacta de clones y suma len(v)−len(link(v)). N<=5000 da hasta 2 N+1 estados con índices de 16 bits. Las 26 transiciones van en un arreglo denso unsigned 16, cero ausente; longitudes/enlaces signed 16 separados. Clonar copia 26 entradas. La tabla ocupa hasta 520052 bytes, no memoria total del proceso. O(26 N) tiempo/espacio con alfabeto fijo. Usa 1120 KB frente a 1084 KB antes, pero mejora tiempo; conserva ordenación de sufijos y autómatas legibles.

Accepted exacto CPython 3.12 #11326686: 0.093 s / 1120 KB. Comparación guardada 2026-11-20 con compiladores actuales de la familia: tiempo 4/64, memoria 1/64. Desde 1024 KB se exigen ambos criterios estrictos; pasan ambos.

- `1590_strings_optimized.py`: 0.093 s / 1120 KB; base didáctica conservada `1590_sorting_strings.py` (Python 3.12 x64): 0.109 s / 14664 KB; cambio de tiempo -14.7%; cambio de memoria -92.4%.

El algoritmo didáctico preferido ordena sufijos y resta sus prefijos comunes adyacentes del número de ocurrencias de subcadenas. El C++ compacto ordena posiciones iniciales sin copiar cada sufijo, reduciendo memoria pero conservando el coste de comparaciones largas en el peor caso. Los autómatas compactos Java/Rust usan listas planas, copiadas para cada clon antes de redirigir. El Python compacto actual usa en cambio la tabla densa de 16 bits descrita arriba. Son algoritmos distintos, con nombres y comparaciones separados. Menor memoria puede implicar más tiempo, o al contrario.

- `1590_strings.java`: 0.093 s / 2412 KB; base `1590_sorting_strings.java`: 0.187 s / 28464 KB; cambio respecto a la base: tiempo -50.3%, memoria -91.5%.
- `1590_strings.py`: 0.109 s / 3132 KB; base `1590_sorting_strings.py`: 0.109 s / 14664 KB; cambio respecto a la base: tiempo -0.0%, memoria -78.6%.
- `1590_strings.rs`: 0.015 s / 2272 KB; base `1590_sorting_strings.rs`: 0.046 s / 300 KB; cambio respecto a la base: tiempo -67.4%, memoria +657.3%.
- `1590_strings_optimized.java`: 0.109 s / 748 KB; base `1590_sorting_strings.java`: 0.187 s / 28464 KB; cambio respecto a la base: tiempo -41.7%, memoria -97.4%.

- `1590_strings_optimized.rs`: 0.015 s / 504 KB; base `1590_sorting_strings.rs`: 0.046 s / 300 KB; cambio respecto a la base: tiempo -67.4%, memoria +68.0%.
- `1590_sorting_strings_optimized.cpp`: 0.031 s / 152 KB; base `1590_sorting_strings.cpp`: 0.015 s / 508 KB; cambio respecto a la base: tiempo +106.7%, memoria -70.1%.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Comparación histórica del 1–2 de noviembre de 2026: C++ compacto figuraba en puesto temporal 43 y de memoria 1 entre 119 envíos ajenos; eso no lo convierte en cobertura actual. Antiguos puestos Go/Java y muestra Rust vacía son contexto, sin primer puesto vigente ni prueba de cobertura formal. Sin rivales no hay puesto numérico. La instantánea Python separada del 20 de noviembre sigue en 4/64 tiempo y 1/64 memoria para CPython exacto #11326686, como arriba.

La cobertura actual C++ usa el sorter docente preferido 1590_sorting_strings.cpp: Accepted exacto #11308193, 0.015 s / 508 KB, solo tiempo. El sorter compacto distinto #11309286 con 0.031 s / 152 KB incumple tiempo y conserva estrella; se retienen ambos. Go usa base de sufijos exacta #11308194. Java usa autómata que cumple, #11287997 o compacto #11308188, conservando el docente de sufijos copiados. Python usa autómata compacto denso #11326686, 0.093 s / 1120 KB, ambas métricas; el antiguo #11287994 conserva estrella. Rust tiene versiones exactas de sufijos y autómatas que cumplen. Cada implementación conserva su propio par Accepted; no hace falta copia optimizada idéntica.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1590_sorting_strings.cpp](1590_sorting_strings.cpp) | G++ 13.2 x64 | sorting, strings | O(N² log N) time, O(N) space for suffix views | AC | 0.015 s | 508 KB | 11308193 |
| [1590_sorting_strings.go](1590_sorting_strings.go) | Go 1.14 x64 | sorting, strings | O(N² log N) time, O(N) space for suffix views | AC | 0.031 s | 1192 KB | 11308194 |
| [1590_sorting_strings.java](1590_sorting_strings.java) | Java 1.8 | sorting, strings | O(N² log N) time, O(N²) space for copied Java 8 suffix strings | AC | 0.187 s | 28464 KB | 11308195 |
| [1590_sorting_strings.py](1590_sorting_strings.py) | Python 3.12 x64 | sorting, strings | O(N² log N) time, O(N²) space for copied suffixes; prefix equality tested by binary search | AC | 0.109 s | 14664 KB | 11308191 |
| [1590_sorting_strings.rs](1590_sorting_strings.rs) | Rust 1.75 x64 | sorting, strings | O(N² log N) time, O(N) space for suffix slices | AC | 0.046 s | 300 KB | 11308196 |
| [1590_strings.cpp](1590_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 1428 KB | 11287986 |
| [1590_strings.go](1590_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.015 s | 2328 KB | 11287991 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1590_strings.java](1590_strings.java) | Java 1.8 | strings | O(N) | AC | 0.093 s | 2412 KB | 11287997 |
| [1590_strings.py](1590_strings.py) \* | Python 3.12 x64 | strings | O(N) | AC | 0.109 s | 3132 KB | 11287994 |
| [1590_strings.rs](1590_strings.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.015 s | 2272 KB | 11287999 |
| [1590_strings_optimized.java](1590_strings_optimized.java) | Java 1.8 | strings | O(N) | AC | 0.109 s | 748 KB | 11308188 |
| [1590_strings_optimized.py](1590_strings_optimized.py) | Python 3.12 x64 | strings | O(26N) time and space | AC | 0.093 s | 1120 KB | 11326686 |
| [1590_strings_optimized.rs](1590_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.015 s | 504 KB | 11308189 |
| [1590_sorting_strings_optimized.cpp](1590_sorting_strings_optimized.cpp) \* | G++ 13.2 x64 | sorting, strings | O(N^2 log N) | AC | 0.031 s | 152 KB | 11309286 |

\* Accepted; todavía no se alcanza el objetivo de clasificación. Esta versión admite mejoras.
