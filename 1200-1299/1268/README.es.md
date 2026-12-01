# 1268. El pequeño Chu

[Timus 1268](https://acm.timus.ru/problem.aspx?space=1&num=1268) · dificultad 722 · number_theory

Problema original de Pavel Atnashev, del Campeonato de la Universidad Estatal de los Urales, 25 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Para T primos N,1≤T≤6553 y 2<N<65536, elegir entero 1≤K≤N. Residuos K, K², K³,… móduloN deben durar sin repetir el máximo número de valores; entre empates elegir K mayor para retrasar repetición en tiempo absoluto. Un K por consulta.

Límite de tiempo: 0,25 segundos. Límite de memoria: 64 MB.

## Entrada

Primera líneaT,1≤T≤6553, luegoT líneas con un primoN cada una,2<N<65536. Se admiten repeticiones, mantener orden.

## Salida

K para cada N, uno por línea.

## Evaluación

`tests/tests.json` usa`tokens` exactos: exactamenteT respuestas decimales en orden. Ignora blancos/saltos entre ellas; tokens extra, reordenar u otra escritura fallan. Cualquier raíz primitiva alcanzaN−1 valores, pero se exige la mayor.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
13
17
19
23
13
```

Salida:

```
11
14
15
21
11
```

## Solución

El período es el orden multiplicativo deK módulo primoN; raíz primitiva tiene máximoN−1. Para cada primo distintoq que divideN−1 exigir g^((N−1)/q)≠1 mod N, excluyendo todo divisor propio del orden. Probar descendiendo da raíz mayor y cachear evita repetir módulos.

U primos consultados distintos, kᵢ candidatos paraNᵢ, ωᵢ factores primos distintos deNᵢ−1. Factorizar con criba O(log Nᵢ) divisiones; candidato hastaωᵢ potencias binarias, cada una O(log Nᵢ) productos modulares de palabra acotada. Total O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ), I bytes consumidos, L límite real. No asumir kᵢ constante: kᵢ≤Nᵢ−2 yωᵢ≤6, producto de siete primeros primos supera 65535. Nativos/Python base L=65536, Python rápidos max N. Pruebas previas de primos hasta√L por divisores añaden como máximo O(L^(3/4)), absorbido por criba.

Bases C++/Go SPF/respuestas completos O(L+B); Java añadeO(T) salida, Rust tablas/entrada/salidaO(L+I+T), Python entrada dividida/SPF entero-objeto/consultas/salida/U respuestas O(I+L+T+U). Nativos rápidos L/2 bytes factores, L/2 raíces unsigned 16:O(L+B), más salidaJavaO(T) o entradaRustO(I). C++ rápido dos bloques 16384 bytes. Python rápido anterior guarda entrada entera, consultas, set temporal, respuestas/salida O(I+L+T+U). Parsing Python array unsigned-short de dos bytes por T, U cadenas de caché, T referencias/salida unida, factores impares y bloques 4096 bytes:O(L+T+U+B), sin entrada completa. Mismo criterio matemático.

Elegir raíz mayor (14 paraN=17, no 3), conservar posiciones repetidas, probar factor 2 aun con resto impar 1 y usar ancho suficiente en productos. Aquí productos de residuos caben unsigned 32, nativos ordinarios con signo usan tipos mayores.

## Notas por lenguaje

Bases usan SPF completa, rápidos representaciones impares anteriores; cachés/espacio difieren. Caché ligada a fuente dejaGo numéricamente desconocido, revisión cualitativa de lote anterior separada; marcador heredado no prueba fallo numérico. Python rápido anterior 2368 KB falla métricas; parsing Python 1824 KB pasó pareja histórica, ambas exigidas desde 1024 KB. Rigen [criterios comunes](../../RATING_CRITERIA.md), bases docentes intactas.

El linter estructural detectó delimitador de espacio sin nombre en `1268_number_theory_parsing_optimized.py`; ahora `SPACE_BYTE=ord(" ")`, todavía 32. Algoritmo, valor y comentarios previos intactos. Tabla conserva pareja histórica Accepted #11328772,0.125 s / 1824 KB; hash revisado espera nuevo Accepted exacto.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1268_number_theory.go` se ha revalidado individualmente frente a `1268_number_theory_optimized.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

`1268_number_theory_optimized.cpp`. Conserva la criba de factores impares, las pruebas de raíz primitiva y la caché. Para residuos a, b<p<65536, a*b cabe en 32 bits. Precalcula floor(2^32/p); los 32 bits altos del producto por ese valor dan un cociente como máximo una unidad menor, y una resta condicional obtiene el resto EXACTO. Evita divisiones repetidas sin flotantes ni pruebas probabilísticas. Entrada y salida en bloques de 16 KiB; no cambian búsqueda ni complejidad.

Accepted del fuente exacto #11326994: 0.015 s / 196 KB. Muestra G++ 13.2 guardada el 2026-11-20: tiempo 1/43, memoria 2/43. Se conservan los fuentes didácticos.

Las versiones optimizadas aplican la criba solo a los impares y comprueban el factor 2 por separado. Si se repite un módulo, reutilizan la respuesta guardada.

Python 3.12 x 64, envío 11322010. Tiempo 0,156 → 0,125 s, memoria 4400 → 2368 KB.

Rust 1.75 x 64, envío 11322011. Tiempo 0,031 → 0,031 s, memoria 1420 → 312 KB.

Go 1.14 x 64, envío 11322012. Tiempo 0,015 → 0,031 s, memoria 2420 → 1004 KB.

G++ 13.2 x 64, envío 11326994. Frente a la versión simple conservada: tiempo 0,031 → 0,015 s; memoria 692 → 196 KB.

Java 1.8, envío 11322014. Tiempo 0,109 → 0,078 s, memoria 2928 → 920 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x 64 №11322241 · Go 1.14 x 64 №11322242 · Java 1.8 №11322243 · Python 3.12 x 64 №11322244 · Rust 1.75 x 64 №11322245.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1268_number_theory_parsing_optimized.py`. Las consultas se leen en un arreglo compacto de enteros sin signo de 16 bits y sus respuestas se guardan al primer uso. Se evita el conjunto temporal, conservando la factorización y la búsqueda de raíces. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328772 (Python 3.12 x 64): **0.125 s / 1824 KB**. Comparación archivada: `1268_number_theory_optimized.py` (Python 3.12 x 64) — 0.125 s / 2368 KB (#11322010).

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1268_number_theory.cpp](1268_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 692 KB | 11322241 |
| [1268_number_theory.go](1268_number_theory.go) | Go 1.14 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.015 s | 2420 KB | 11322242 |
| [1268_number_theory.java](1268_number_theory.java) | Java 1.8 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.109 s | 2928 KB | 11322243 |
| [1268_number_theory.py](1268_number_theory.py) | Python 3.12 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.156 s | 4400 KB | 11322244 |
| [1268_number_theory.rs](1268_number_theory.rs) | Rust 1.75 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 1420 KB | 11322245 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1268_number_theory_optimized.py](1268_number_theory_optimized.py) \* | Python 3.12 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.125 s | 2368 KB | 11322010 |
| [1268_number_theory_optimized.rs](1268_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 312 KB | 11322011 |
| [1268_number_theory_optimized.go](1268_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 1004 KB | 11322012 |
| [1268_number_theory_optimized.cpp](1268_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.015 s | 196 KB | 11326994 |
| [1268_number_theory_optimized.java](1268_number_theory_optimized.java) | Java 1.8 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.078 s | 920 KB | 11322014 |
| [1268_number_theory_parsing_optimized.py](1268_number_theory_parsing_optimized.py) | Python 3.12 x64 | number_theory, parsing | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.109 s | 1884 KB | 11331092 |

\* Python anterior falla comparación exigida. Go conserva marcador heredado con referencia numérica desconocida; revisión cualitativa previa separada no prueba fallo numérico.
