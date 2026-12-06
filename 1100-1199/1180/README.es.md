# 1180. Quién gana cuando las piedras se toman en potencias de dos

[Timus 1180](https://acm.timus.ru/problem.aspx?space=1&num=1180) · dificultad 89 · games

Problema original de Dmitry Filimonenkov, del Tercer Concurso Individual de Programación de la Universidad Estatal de los Urales, Ekaterimburgo, 16 de febrero de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `1 ≤ N ≤ 10²⁵⁰` piedras. Dos jugadores retiran por turnos una potencia de
dos (1, 2, 4, 8, …) de piedras; gana quien se lleva la última. Hay que
decir quién gana con juego perfecto y, si es el primero, el menor número
de piedras que puede tomar en la primera jugada sin perder la victoria.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea con entero decimal positivo N, 1<=N<=10²⁵⁰, hasta
251 cifras. La cota numérica sigue aplicándose: no se admite
cualquier entero de 251 cifras.

## Salida

Imprime el ganador (`1` o `2`) en la primera línea. Solo si gana el primer
jugador, imprime en la segunda línea su menor primera jugada ganadora.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
25
```

Salida:

```
1
1
```

## Solución

Ninguna potencia de dos es divisible entre 3, así que desde un múltiplo
de 3 toda jugada deja un montón que no lo es. Desde cualquier otro montón,
tomar 1 o 2 piedras, el resto módulo 3, deja un múltiplo de 3. El cero es
múltiplo de 3, así que quien deja siempre un múltiplo de 3 se lleva la
última piedra. El segundo jugador gana exactamente cuando `N` es divisible
entre 3; si no, gana el primero, y la menor jugada ganadora es `N mod 3`,
porque ninguna otra jugada de 1 o 2 deja un múltiplo de 3. `N mod 3` es la
suma de dígitos módulo 3. `O(dígitos)`.

Sea D el número de cifras. Todas las bases guardan la cadena:
O(D) memoria de entrada y O(1) estado. Java crea además char[],
también O(D). C++/Java/Rust por flujo mantienen O(1) estado y
búferes acotados del entorno. Python de suma de bytes retiene
la entrada: O(D) para la línea indicada, u O(I) contando espacios
extra en I bytes. Todos procesan cifras en O(D); leer blancos
adicionales cuesta O(I). No construyen el entero enorme. La suma
de cifras no supera 9·251=2259, sin desbordar acumuladores nativos.

Detalles a tener en cuenta:

- `N` tiene hasta 251 dígitos, así que un entero de 64 bits no basta;
- la jugada ganadora debe ser la menor, y tanto 1 como 2 son potencias de
  dos, así que es el propio resto.

Las respuestas se comprobaron contra una búsqueda directa del juego para
todo `N` hasta 399.

## Soluciones optimizadas

Las variantes de C++/Java suman los dígitos mediante getchar/System.in.read y escriben la respuesta sin guardar la cadena numérica. Usan búferes acotados de E/S y O(1) de estado. Se conservan las versiones sencillas con cadenas.

Python suma los códigos de los bytes: el cero ASCII vale 48, divisible por tres, así que el resto no cambia. Conserva los bytes: O(D) de tiempo y O(D) de almacenamiento de entrada. Vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete; el beneficio temporal depende del entorno.

Rust actualiza el resto por cada dígito con la E/S de C, sin guardar una String de entrada ni construir una de salida. Tiempo O(D), estado auxiliar O(1).

## Notas por lenguaje

Se aplican los [criterios compartidos](../../RATING_CRITERIA.md) y las evidencias de las tablas vinculadas al código. Las variantes Python usan intérpretes diferentes y sus mediciones no aíslan el coste de finalización. La lectura incremental cambia el almacenamiento, no la clasificación módulo tres. Basta una implementación admisible por lenguaje; una alternativa distinta puede conservar el asterisco. Se mantienen las versiones sencillas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1180_games.cpp](1180_games.cpp) | G++ 13.2 x64 | games | O(digits) | AC | 0.015 s | 384 KB | 11283296 |
| [1180_games.go](1180_games.go) | Go 1.14 x64 | games | O(digits) | AC | 0.015 s | 1104 KB | 11283304 |
| [1180_games.java](1180_games.java) | Java 1.8 | games | O(digits) | AC | 0.125 s | 1568 KB | 11283311 |
| [1180_games.py](1180_games.py) | Python 3.12 x64 | games | O(digits) | AC | 0.078 s | 400 KB | 11283308 |
| [1180_games.rs](1180_games.rs) | Rust 1.75 x64 | games | O(digits) | AC | 0.015 s | 212 KB | 11283312 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1180_games_optimized.cpp](1180_games_optimized.cpp) \* | G++ 13.2 x64 | games | O(digits) | AC | 0.031 s | 88 KB | 11303574 |
| [1180_games_optimized.java](1180_games_optimized.java) | Java 1.8 | games | O(digits) | AC | 0.093 s | 328 KB | 11303452 |
| [1180_games_optimized.py](1180_games_optimized.py) \* | PyPy 3.10 x64 | games | O(D) | AC | 0.125 s | 236 KB | 11324925 |
| [1180_games_optimized.rs](1180_games_optimized.rs) | Rust 1.75 x64 | games | O(D) | AC | 0.031 s | 56 KB | 11325088 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.
