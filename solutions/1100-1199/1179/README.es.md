# 1179. La base en la que un texto contiene más números

[Timus 1179](https://acm.timus.ru/problem.aspx?space=1&num=1179) · dificultad 295 · strings

Problema original de Pavel Atnashev, del Tercer Concurso Individual de Programación de la Universidad Estatal de los Urales, Ekaterimburgo, 16 de febrero de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un texto de hasta 1 MB consta de dígitos, letras latinas mayúsculas,
espacios y saltos de línea; las letras son dígitos de `A = 10` a `Z = 35`.
En base `K`, un número es una racha máxima de caracteres que son dígitos
de la base `K`. Hay que hallar la base `K` de 2 a 36 en la que el texto
tiene más números, la menor en caso de empate, y esa cantidad.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El texto.

## Salida

`K` y el número de números.

## Evaluación

Comparar los dos tokens enteros. Cada una de las siete fuentes nuevas tiene 13 pruebas del repositorio y 159 ejecuciones extra guardadas, incluidas fronteras de bloques y textos máximos. Cada Python suma 62403 ejecuciones anfitrionas contra un contador independiente con regex: parejas/triples de 37 valores, textos cortos exhaustivos y espacios aleatorios. No son totales de ejecuciones nativas.

## Ejemplos

### Ejemplo 1

Entrada:

```
B1CB1CB1
ZBZ B
```

Salida:

```
12 5
```

## Solución

Probar cada base `k=2..36` por separado. Recorrer el texto recordando si
el carácter anterior era un dígito válido. Un número comienza exactamente
en un dígito precedido por un separador. Así se cuenta una vez cada tramo
máximo, incluido el que empieza al principio. Actualizar solo al aumentar
el máximo conserva la menor base en empates. Tiempo `O(35L)`, espacio `O(L)`.

Python hace el mismo recorrido con operaciones nativas de bytes: antepone
un separador, traduce a cero (separador) o uno (dígito) y cuenta `01`, patrón
que no puede solaparse consigo mismo. Amplía la tabla al crecer la base.
Texto vacío o sin dígitos produce `2 0`; espacios y saltos separan números,
y `Z` es dígito en base 36.

## Soluciones optimizadas

Asignar 36 a los separadores e imaginar uno antes del texto. La pareja
`(left,right)` inicia un número en base `k` si `right<k≤left`. Cuando
`right<left` aporta al intervalo `max(2,right+1)..left`. Sumar sus extremos
en un arreglo de diferencias y recorrer las 35 bases. Cada número tiene
una única pareja inicial, lo que prueba la cuenta. Las versiones nativas
previas cuentan parejas en una tabla 37×37; Java/Python nuevos añaden los
eventos directamente al leer bloques acotados, conservando el último valor.
Tiempo `O(L+37²)` para las tablas nativas y `O(L+36)` para las versiones
por bloques; estas usan espacio independiente de L.

El Python anterior transforma el texto completo y ejecuta un número
fijo de conteos nativos de parejas: O(37²L) con alfabeto explícito,
no O(L+37²), y O(L) memoria. Se conserva como alternativa Accepted.
Ambos Java de eventos cumplen la política compartida frente a
otros autores; se conserva la base didáctica directa. El cambio de
memoria del Java de eventos viejo al nuevo es (588-412)/588,
aproximadamente 29,93%. Es una medida, no otro umbral del 30%.

- `1179_strings.cpp`: 0.031 s / 116 KB; base `1179_bruteforce_strings.cpp`: 0.171 s / 2836 KB; cambio respecto a la base: tiempo -81.9%, memoria -95.9%.
- `1179_strings.go`: 0.015 s / 3160 KB; base `1179_bruteforce_strings.go`: 0.203 s / 3136 KB; cambio respecto a la base: tiempo -92.6%, memoria +0.8%.
- `1179_strings.java`: 0.125 s / 588 KB; base `1179_bruteforce_strings.java`: 0.406 s / 3464 KB; cambio respecto a la base: tiempo -69.2%, memoria -83.0%.
- `1179_strings_optimized.py`: 0.203 s / 396 KB; base `1179_bruteforce_strings.py`: 0.218 s / 3128 KB; cambio respecto a la base: tiempo -6.9%, memoria -87.3%.
- `1179_strings_optimized.java`: 0.109 s / 412 KB; base `1179_bruteforce_strings.java`: 0.406 s / 3464 KB; cambio respecto a la base: tiempo -73.2%, memoria -88.1%.

`1179_prefix_sums.rs`. Sustituye 35 recorridos del texto por uno con diferencias. Con dígito actual d y anterior p, comienza un número exactamente en las bases d<b<=p. Suma uno a ese intervalo limitado a 2..36; los separadores y el predecesor inicial valen 36. Las sumas prefijas de 38 contadores i64 recuperan todos los recuentos. Recorre bases crecientes y actualiza solo al mejorar estrictamente para conservar la menor en empates. Tiempo O(L+36), almacenamiento explícito de 304 bytes más estado constante, sin guardar el texto. Este algoritmo distinto se denomina prefix_sums. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1179_bruteforce_strings.rs`: tiempo 0.031 s → 0.046 s; memoria 2128 KB → 56 KB.

## Notas por lenguaje

Las comparaciones de caché son observaciones históricas, no una nueva
descarga de clasificaciones. Excluyen nuestras fuentes. Se prefieren
rivales del compilador actual; si no existen, se recurre a todas
las versiones del mismo lenguaje. Se excluyen rivales bajo 0.015 s;
nuestros tiempos menores se comparan como 0.015 s. Los empates
comparten puesto; las tablas retienen las métricas crudas de cada
fuente Accepted exacta.

`1179_prefix_sums.rs` tiene comparación numérica conocida en la
instantánea: cero rivales Rust 1.75 activa el recurso al mismo
lenguaje, con un rival Rust 1.45. Su puesto temporal es 1 de 2
incluyendo nuestra fuente. A 56 KB solo cuenta tiempo y cumple
el top-10 ordinario de ese grupo, no una excepción por mejora.
Con cero rivales no aplica la regla pequeña del compilador exacto.

Todos los lenguajes usan los [criterios compartidos](../../RATING_CRITERIA.md):
top-10 o top-15% en métricas necesarias; con 1–10 rivales de la
versión exacta se compara con la referencia y margen temporal de
15% o un tic. Bajo 1024 KB solo tiempo; si no, ambas métricas.
La caché ligada a fuentes confirma todas las filas optimizadas,
ambas alternativas y bases Python/Rust. Go optimizado cumple ambas
frente al único rival exacto. Las bases directas C++/Go/Java siguen
didácticas sin estrellas aunque no cumplan métricas. No se exige
primer puesto ni mejora independiente del 30%; una base apta no
necesita copia.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1179_bruteforce_strings.cpp](1179_bruteforce_strings.cpp) | G++ 13.2 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.171 s | 2836 KB | 11309345 |
| [1179_bruteforce_strings.go](1179_bruteforce_strings.go) | Go 1.14 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.203 s | 3136 KB | 11309346 |
| [1179_bruteforce_strings.java](1179_bruteforce_strings.java) | Java 1.8 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.406 s | 3464 KB | 11309350 |
| [1179_bruteforce_strings.py](1179_bruteforce_strings.py) | Python 3.12 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.218 s | 3128 KB | 11309344 |
| [1179_bruteforce_strings.rs](1179_bruteforce_strings.rs) | Rust 1.75 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.031 s | 2128 KB | 11309349 |

### Otros enfoques Accepted

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1179_strings.py](1179_strings.py) | Python 3.12 x64 | strings | O(37^2 L) time; O(L) space | AC | 0.640 s | 3100 KB | 11283287 |
| [1179_strings.rs](1179_strings.rs) | Rust 1.75 x64 | strings | O(L+37^2) time | AC | 0.015 s | 2124 KB | 11283294 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1179_strings.cpp](1179_strings.cpp) | G++ 13.2 x64 | strings | O(L+37^2) time | AC | 0.031 s | 116 KB | 11283281 |
| [1179_strings.go](1179_strings.go) | Go 1.14 x64 | strings | O(L+37^2) time | AC | 0.015 s | 3160 KB | 11283283 |
| [1179_strings.java](1179_strings.java) | Java 1.8 | strings | O(L+37^2) time | AC | 0.125 s | 588 KB | 11283292 |
| [1179_strings_optimized.py](1179_strings_optimized.py) | Python 3.12 x64 | strings | O(L+36) time; bounded block/table space | AC | 0.203 s | 396 KB | 11309351 |
| [1179_strings_optimized.java](1179_strings_optimized.java) | Java 1.8 | strings | O(L+36) time; bounded block/table space | AC | 0.109 s | 412 KB | 11309353 |
| [1179_prefix_sums.rs](1179_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(L+36) | AC | 0.046 s | 56 KB | 11325087 |
