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

`2`, o `1` y la menor primera jugada ganadora.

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

C++/Java por flujo suman cifras al leer con getchar/System.in.read
y emiten sin guardar la cadena numérica. Los Accepted emparejados
C++ son 0.015 s / 384 KB → 0.031 s / 88 KB: menor memoria medida
pero mayor tiempo, no tiempo igual ni aceleración demostrada.
Java pasa de 0.125 s / 1568 KB a 0.093 s / 328 KB. El ruido y
arranque impiden considerar un tic prueba de mejora algorítmica.
Se conservan las fuentes sencillas.

`1180_games_optimized.py`. Conserva la clasificación del juego de potencias de dos por N módulo tres. Resto cero pierde; en otro caso quitar ese resto, una o dos piedras, es la menor jugada ganadora. Procesa los D dígitos sin convertir el número enorme completo a entero. Suma directamente los códigos de los bytes: el cero ASCII vale 48, divisible por tres, y el resto no cambia. Aún guarda la cadena de bytes: tiempo O(D) y almacenamiento de entrada O(D). El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `1180_games.py`: tiempo 0.078 s → 0.125 s; memoria 400 KB → 236 KB.

`1180_games_optimized.rs`. Conserva la clasificación del juego de potencias de dos por N módulo tres. Resto cero pierde; en otro caso quitar ese resto, una o dos piedras, es la menor jugada ganadora. Procesa los D dígitos sin convertir el número enorme completo a entero. Actualiza el resto acotado con cada dígito y no conserva la línea de entrada. Tiempo O(D), estado auxiliar O(1). La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1180_games.rs`: tiempo 0.015 s → 0.031 s; memoria 212 KB → 56 KB.

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md). La
caché ligada a fuentes excluye nuestras entregas y rivales bajo
0.015 s; nuestros tiempos menores se comparan como 0.015 s. Se
prefieren compiladores actuales; si no hay rivales, todas las
versiones del lenguaje. Top-10/top-15% normalmente; con 1–10
rivales exactos se compara referencia con margen temporal mayor
entre 15% y un tic. Bajo 1024 KB solo tiempo, si no ambas.
Bases C++/Python/Rust y Go, más Java optimizado, cumplen. Java
básico sigue didáctico sin estrella. No hay requisito separado
de primer puesto ni de ganancia del 30%.

`1180_games_optimized.py`: el grupo moderno guardado mezcla
CPython 3.12 y PyPy 3.10. Tiempo 64/77 frente a 2/77 de la base
CPython, por lo que no cumple. A 236 KB memoria 3/77 solo describe.
La comparación cambia intérprete y no aísla os._exit. C++ con
asterisco también falla tiempo 103/119; su base apta cubre C++
sin duplicados.

`1180_games_optimized.rs`: la cohorte numérica guardada no tiene
rivales Rust 1.75 y recurre a un rival Rust 1.9. Tiempo 2/2 cumple
el top-10 ordinario; a 56 KB no se evalúa memoria. Es clasificación
conocida por recurso a otras versiones, no excepción por mejora
ni regla pequeña del compilador exacto. Son observaciones de caché
histórica, no una nueva descarga de puestos.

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
