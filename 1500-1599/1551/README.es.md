# 1551. Torneo de sumo

[Timus 1551](https://acm.timus.ru/problem.aspx?space=1&num=1551) · dificultad 257 · math, sorting

Problema original de Sergey Pupyrev, del XI Campeonato Universitario por Equipos de Programación de los Urales, Ekaterimburgo, 21 de abril de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un torneo por eliminación tiene 2ᴺ luchadores (1 ≤ N ≤ 10) y N rondas;
cada luchador representa una prefectura. Los organizadores eligen el
cuadro inicial. Hay que hallar el mayor K tal que algún cuadro garantiza,
sean cuales sean los resultados, al menos K rondas en las que no se
enfrentan dos luchadores de la misma prefectura.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y luego 2ᴺ líneas con el nombre de un luchador y su prefectura.
Ambos campos contienen entre 1 y 30 letras latinas.

## Salida

K.

## Evaluación

Las pruebas comparan toda la salida quitando solo blancos finales. Emita los enteros pedidos en orden, uno por línea. Blancos iniciales, cambios de espaciado interno y tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
Ada Cedar
Bert Maple
Cora Oak
Dane Pine
Ella Cedar
Finn Maple
Gina Oak
Hale Pine
```

Salida:

```
2
```

## Solución

En la ronda r el cuadro empareja bloques de 2^(r−1) luchadores, y como
de un bloque puede salir cualquiera, la ronda r es segura exactamente
cuando las dos mitades de cada bloque de 2^r no comparten prefectura.

Tomemos la prefectura mayor, con c luchadores, y hagamos que siempre
ganen contra luchadores de otras prefecturas. Solo los encuentros entre
ellos eliminan a sus integrantes, y cada ronda insegura puede reducir
su número como mucho a la mitad. Pasar de c a uno requiere al menos
⌈log₂ c⌉ rondas inseguras, por lo que K ≤ N − ⌈log₂ c⌉.

La cota se alcanza: con k = ⌈log₂ c⌉ para el mayor c, se ordenan los
luchadores por prefectura y se reparten por turnos en los 2ᵏ bloques de
los k niveles superiores. Una prefectura tiene como mucho 2ᵏ luchadores,
así que caen en bloques distintos; dentro de un bloque todos son de
prefecturas distintas, así que las primeras N − k rondas son seguras.
La respuesta es por tanto N − ⌈log₂ c⌉. Se cuentan los luchadores por
prefectura, se toma el máximo y se incrementa k desde cero hasta que
2ᵏ ≥ c; se imprime N − k. Un oráculo exhaustivo de cuadros y resultados
coincidió en las 29 distribuciones de multiplicidades para N ≤ 3 y en
1200 entradas aleatorias. `O(2ᴺ log 2ᴺ)` para contar.

Detalles a tener en cuenta:

- una sola prefectura no deja ninguna ronda segura (pruebas 02, 04);
- c = 4 necesita solo dos rondas inseguras, c = 5 tres (pruebas 06, 07);
- las prefecturas se comparan tal como están escritas, así que Tokyo y
  tokyo son distintas (prueba 08).
- los nombres no afectan al recuento; ambos campos deben contener
  1–30 letras latinas, sin sufijos numéricos (pruebas 04–07).

Sean M = 2^N, U las prefecturas distintas y L ≤ 30 la longitud máxima. El map ordenado C++ cuenta en O(ML log(U+1)); Go, Java, Python y Rust con hash en O(ML) esperado, más O(I) para I bytes de entrada. Las frecuencias ocupan O(UL). Python y Rust sencillo retienen además la entrada completa y referencias a tokens: O(I+M). Los distintos con ordenación guardan O(ML) datos de claves y O(M) referencias; sus O(M log M) comparaciones examinan hasta L caracteres. El cálculo escalar del techo logarítmico usa O(1) estado. La construcción tiene 2^k bloques de tamaño 2^(N-k), no k bloques.

## Soluciones optimizadas

`1551_math_sorting.rs`. Conserva cota de frecuencia máxima y fórmula ceil(log₂). Ordena claves fijas de30 bytes con ceros y cuenta rachas, sin claves HashMap asignadas; ignora nombres de luchadores. Nombres latinos1…30 hacen relleno inequívoco incluso prefijos,P≤1024 permite u16. O(P log P·L) tiempo,O(PL) espacio,L=30. Ordenación con nombre propio, conserva conteo hash claro.

Frente a `1551_math.rs`: tiempo 0.046 s → 0.031 s; memoria 576 KB → 104 KB.

La respuesta sigue dependiendo de la mayor frecuencia c: `N−ceil(log2 c)`. C++/Java compactos descartan nombres de luchadores al leer y actualizan la frecuencia máxima; C++ mantiene map ordenado, Java un hash map y entrada de bytes acotada. Python guarda solo prefecturas, las ordena y toma la racha igual más larga: cada nombre forma exactamente un bloque de su frecuencia. Se eliminan Counter, tokens de luchadores y entradas de hash separadas. Python cambia hashing lineal esperado por ordenación `O(M log M)`, `M=2^N`, para ahorrar memoria medida; no afirma acelerar. Compara cadenas completas sensibles a mayúsculas, sin huellas probabilísticas. `bit_length(c−1)` da el techo exacto del logaritmo. Se conservan todas las bases, incluida Counter.

- `1551_math_optimized.cpp`: 0.015 s / 308 KB; base `1551_math.cpp`: 0.015 s / 544 KB; cambio respecto a la base: tiempo -0.0%, memoria -43.4%.
- `1551_math_optimized.java`: 0.093 s / 568 KB; base `1551_math.java`: 0.156 s / 3280 KB; cambio respecto a la base: tiempo -40.4%, memoria -82.7%.
- `1551_math_sorting.py`: 0.093 s / 464 KB; base `1551_math.py`: 0.062 s / 696 KB; cambio respecto a la base: tiempo +50.0%, memoria -33.3%.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Los cinco sencillos1551_math corrigen comentarios: k = ceil(log2 c) rondas inseguras corresponden a 2^k bloques superiores. No cambian sentencias ejecutables. Métricas e IDs siguen ligados a los Accepted anteriores; estas cinco revisiones exactas requieren nuevos recibos. Los distintos C++/Java/Rust siguen iguales; Go y Python sencillo que cumple esperan revalidar sus bytes. El Python con ordenación conserva la marca de tiempo incumplido, sin trasladar métricas de la base. Go y Rust tienen comparación numérica elegible, Rust con retroceso explícito a otros compiladores de su familia; no se inventa puesto sin rivales.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1551_math.cpp](1551_math.cpp) | G++ 13.2 x64 | math | O(M log M) | AC | 0.015 s | 528 KB | 11333877 |
| [1551_math.go](1551_math.go) | Go 1.14 x64 | math | O(M) expected frequency work, M=2^N | AC | 0.031 s | 1268 KB | 11333215 |
| [1551_math.java](1551_math.java) | Java 1.8 | math | O(M) expected frequency work, M=2^N | AC | 0.14 s | 3284 KB | 11333878 |
| [1551_math.py](1551_math.py) | Python 3.12 x64 | math | O(M) expected frequency work, M=2^N | AC | 0.093 s | 808 KB | 11333492 |
| [1551_math.rs](1551_math.rs) | Rust 1.75 x64 | math | O(M) expected frequency work, M=2^N | AC | 0.031 s | 564 KB | 11333953 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1551_math_optimized.cpp](1551_math_optimized.cpp) | G++ 13.2 x64 | math | O(M log M) | AC | 0.015 s | 308 KB | 11309254 |
| [1551_math_optimized.java](1551_math_optimized.java) | Java 1.8 | math | O(M) expected frequency work, M=2^N | AC | 0.093 s | 568 KB | 11309256 |
| [1551_math_sorting.py](1551_math_sorting.py) \* | Python 3.12 x64 | math, sorting | O(M log M) time; O(M) strings | AC | 0.093 s | 464 KB | 11309558 |
| [1551_math_sorting.rs](1551_math_sorting.rs) | Rust 1.75 x64 | math, sorting | O(P log P·L) time; O(PL) space | AC | 0.031 s | 104 KB | 11325708 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.
