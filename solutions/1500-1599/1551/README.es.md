# 1551. Rondas sin duelos entre luchadores de la misma prefectura

[Timus 1551](https://acm.timus.ru/problem.aspx?space=1&num=1551) · dificultad 257 · math, sorting

Problema original de Sergey Pupyrev, del XI Campeonato Universitario por Equipos de Programación de los Urales, Ekaterimburgo, 21 de abril de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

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
2ᵏ ≥ c; se imprime N − k.

Para comprobar la fórmula de forma independiente cuando N ≤ 3, se enumeran los cuadros iniciales salvo cambios de nombre de las prefecturas. Para cada cuadro se prueban todas las combinaciones posibles de ganadores en cada ronda y se toma el mínimo de rondas seguras. Para cada multiconjunto de cantidades de luchadores por prefectura se maximiza ese mínimo entre sus cuadros. Con 2, 4 y 8 luchadores hay respectivamente 2, 5 y 22 multiconjuntos.

Detalles a tener en cuenta:

- una sola prefectura no deja ninguna ronda segura (pruebas 02, 04);
- c = 4 necesita solo dos rondas inseguras, c = 5 tres (pruebas 06, 07);
- las prefecturas se comparan tal como están escritas, así que Tokyo y
  tokyo son distintas (prueba 08).
- los nombres no afectan al recuento; ambos campos deben contener
  1–30 letras latinas, sin sufijos numéricos (pruebas 04–07).

Sean M = 2^N, U las prefecturas distintas y L ≤ 30 la longitud máxima. El map ordenado C++ cuenta en O(ML log(U+1)); Go, Java, Python y Rust con hash en O(ML) esperado, más O(I) para I bytes de entrada. Las frecuencias ocupan O(UL). Python y Rust sencillo retienen además la entrada completa y referencias a tokens: O(I+M). La ordenación de Python guarda O(ML) datos de claves y O(M) referencias a cadenas. Una comparación examina hasta L caracteres. Rust almacena directamente M claves rellenadas hasta W = 30 bytes. Una comparación puede examinar los W bytes incluso si L es menor. Ambas ordenaciones realizan O(M log M) comparaciones. El cálculo escalar del techo logarítmico usa O(1) estado. La construcción tiene 2^k bloques de tamaño 2^(N-k), no k bloques.

## Soluciones optimizadas

La respuesta sigue dependiendo de la mayor frecuencia c: `N−ceil(log2 c)`. C++/Java compactos descartan nombres de luchadores al leer y actualizan la frecuencia máxima; C++ mantiene map ordenado, Java un hash map y entrada de bytes acotada. Python guarda solo prefecturas, las ordena y toma la racha igual más larga: cada nombre forma exactamente un bloque de su frecuencia. Se eliminan Counter, tokens de luchadores y entradas de hash separadas. Python cambia hashing lineal esperado por ordenación `O(M log M)`, `M=2^N`. Compara cadenas completas sensibles a mayúsculas, sin huellas probabilísticas. `bit_length(c−1)` da el techo exacto del logaritmo. Se conservan todas las bases, incluida Counter.

## Notas por lenguaje

Rust ordena en el mismo vector las claves de prefectura de ancho fijo. El relleno con ceros distingue nombres de longitudes distintas con prefijo común porque la entrada solo contiene letras latinas. La longitud de una racha cabe en u16 porque M ≤ 1024. La ordenación requiere O(M log M·W) de tiempo y el vector ocupa O(MW).

C++ redujo la memoria con el mismo tiempo registrado. Java, Python y Rust mejoraron ambas medidas. En Python la ventaja observada al ordenar frente al uso de una tabla hash depende de los datos y de la implementación.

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
| [1551_math_optimized.java](1551_math_optimized.java) | Java 1.8 | math | O(M) expected frequency work, M=2^N | AC | 0.093 s | 548 KB | 11342373 |
| [1551_math_sorting_optimized.py](1551_math_sorting_optimized.py) | Python 3.12 x64 | math, sorting | O(M log M) time; O(M) strings | AC | 0.062 s | 532 KB | 11342382 |
| [1551_math_sorting_optimized.rs](1551_math_sorting_optimized.rs) | Rust 1.75 x64 | math, sorting | O(M log M·W) time; O(MW) space | AC | 0.015 s | 100 KB | 11342378 |
