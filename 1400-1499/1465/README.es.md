# 1465. El juego de los peones

[Timus 1465](https://acm.timus.ru/problem.aspx?space=1&num=1465) · dificultad 489 · games

Problema original de Alexander Toropov, del concurso de la Universidad Estatal de los Urales en el campus de invierno de Petrozavodsk, enero de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

En un tablero de 3 × N casillas (1 ≤ N ≤ 10⁹) la primera fila está
llena de peones blancos y la tercera de negros; la del medio está vacía.
Los peones mueven y capturan como en el ajedrez, capturar es
obligatorio, y pierde quien no puede mover. Las blancas mueven primero.
Ambos juegan perfectamente: hay que imprimir «White» si ganan las
blancas y «Black» en otro caso.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N.

## Salida

«White» o «Black».

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
```

Salida:

```
White
```

### Ejemplo 2

Entrada:

```
4
```

Salida:

```
Black
```

### Ejemplo 3

Entrada:

```
5
```

Salida:

```
White
```

## Actualización de envíos aceptados

Archivos actualizados: [1465_implementation_parsing_optimized.rs](1465_implementation_parsing_optimized.rs). Las tablas de soluciones muestran los nuevos Accepted correspondientes exactamente al código fuente de estos archivos. Las mediciones y posiciones comparativas anteriores pertenecen a versiones previas y se conservan como datos históricos. La auditoría en caché confirma implementaciones que cumplen los criterios en todos los lenguajes disponibles. Se conservan las versiones didácticas por su claridad; si un mismo archivo cubre también la versión rápida, debe cumplir el criterio de rendimiento.

## Solución

Es el ajedrez de Dawson. Un peón empujado a la fila del medio queda
atacado por los peones rivales de las columnas vecinas, y las capturas
obligatorias que siguen terminan con la columna empujada y sus vecinas
muertas: ningún peón allí podrá volver a mover. Así, una jugada en la
columna i de una fila de n columnas vivas deja dos filas independientes
de i − 2 y n − i − 1 columnas; una jugada junto a un borde mata dos
columnas, y una columna sola muere por sí misma. Es el juego octal
0.137: quitar una columna solo si es toda la fila, quitar dos dejando
como mucho una fila, o quitar tres dejando hasta dos filas.

El primer jugador gana justo cuando el valor de Grundy de n no es cero;
el valor de una fila es el menor número que no está entre los valores de
sus jugadas, y dos filas se combinan con xor. Los valores se calculan
hasta 200 en O(200²). Desde n = 52 se repiten con periodo 34, y por el
teorema de periodicidad de los juegos octales basta comprobarlo hasta
2 · 52 + 34 + 3; así que un N mayor se pliega al último periodo por
debajo de 200. `O(1)` por respuesta.

Detalles a tener en cuenta:

- un tablero de N = 10⁹ no se puede simular, solo plegar (pruebas 12 a
  15);
- los valores solo se estabilizan desde n = 52: 14 y 48 columnas, o 34
  y 68, tienen ganadores distintos (pruebas 07, 08, 17, 18);
- en los lenguajes tipo C el resto de un número negativo es negativo,
  así que al plegar hay que restar en el orden correcto.

## Soluciones optimizadas

Go calcula los mismos primeros200 Grundy y conserva el plegado periódico de la base Accepted. Un arreglo booleano256 sustituye el mapa por mex. Hasta200 posiciones hay hasta200 movimientos: mex≤200 y XOR de bytes≤255. Todo se calcula al ejecutar, sin lista de ganadores ni hipótesis periódica nueva. E/S acotada sustituye fmt. La precomputación fija no depende de N: consulta y espacio O(1).

Se reutiliza C++ base sin copia. Python/Rust base también cumplen por los [criterios comunes](../../RATING_CRITERIA.md), no por top diez incondicional en ambas métricas: memoria bajo 1024 KB exige sólo tiempo. Cinco rivales CPython dan límite 0.109 s; dos Rust, 0.046 s con tolerancia de tick, ambos cumplidos. Se conservan bases y fuentes optimizados distintos.

`1465_games_optimized.java`. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a `1465_games.java`: tiempo 0.140 s → 0.14 s; memoria 1720 KB → 668 KB.

`1465_games_bitmask.java`. El generador calcula los valores de Grundy para cada longitud. Examina las jugadas legales, combina mediante XOR los valores de los dos segmentos restantes y toma el mex de los resultados alcanzables. Verifica el período de 34 desde la longitud 52 hasta el paso inductivo. Para filas mayores, añadir o quitar 34 columnas en un segmento suficientemente largo conserva su valor de Grundy y empareja las opciones en ambos sentidos. Las negras ganan para los residuos 4, 8, 20, 24 y 28 módulo 34 y para dos longitudes adicionales, 14 y 34. Java lee la anchura y comprueba un bit de la máscara en tiempo y espacio O(1). [Generador de la máscara y las dos excepciones](1465_games_bitmask_table.py).

En Java 1.8, la versión sencilla empleó 0.140 s y 1720 KB, y la versión con búfer empleó 0.14 s y 668 KB. El envío #11328151 registró 0.093 s y 340 KB. Frente a los otros 24 autores de la muestra de Java 1.8, ocupa el puesto 1/25 en tiempo y el 1/25 en memoria, contando los empates en el mismo puesto.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1465_games_optimized.py`. Se guardan los 201 bits de victoria/derrota de la recurrencia de Grundy verificada y se aplica su periodo. El archivo adjunto 1465_games_table.py regenera la máscara desde la recurrencia sencilla; no incorpora respuestas del juez. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328554 (Python 3.12 x64): **0.093 s / 672 KB**. Comparación archivada: `1465_games.py` (Python 3.12 x64) — 0.109 s / 444 KB (#11286512).

`1465_implementation_parsing_optimized.rs`. Frente al HashSet para mex de la base, usa arreglo reutilizable marcado por épocas sin limpiar por longitud. Conserva recurrencia Grundy hasta 200 y plegado periódico. NativeNumbers analiza el único ancho en entero con búfer fijo. native_write_all escribe sólo bytes fijos White/Black; no hay escritores numéricos ni cadenas de respuesta formateadas.

Este código exacto tiene su propio Accepted y cumple los [criterios compartidos](../../RATING_CRITERIA.md). El tiempo y la memoria siguientes proceden de una misma ejecución; las mediciones repetidas pueden variar. Se conservan las versiones sencillas y optimizadas distintas existentes.

Instantánea previa: Accepted #11329333 (Rust 1.75 x64), 0.031 s / 72 KB. Fuente exacto actual: Accepted #11330232, **0.046 s / 68 KB**, como la tabla. No combinar métricas de ambos ensayos.

## Notas por lenguaje

Son medidas Accepted emparejadas del fuente exacto según criterios comunes. C++ base cumple tiempo 1/51; Go base/optimizado cumplen comparación de un rival. Cubre Java `1465_games_bitmask.java`, 0.093 s / 340 KB, tiempo 1/25. Java con búfer 0.14 s conserva estrella porque tiempo 17/25 falla. Python/Rust pueden usar bases calificadas o versiones distintas; bajo 1024 KB memoria no decide admisión. Cohortes exactas pequeñas usan referencia/tick, sin alternativa por rango top diez.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1465_games.cpp](1465_games.cpp) | G++ 13.2 x64 | games | O(1) | AC | 0.015 s | 172 KB | 11286506 |
| [1465_games.go](1465_games.go) | Go 1.14 x64 | games | O(1) | AC | 0.031 s | 1144 KB | 11286511 |
| [1465_games.java](1465_games.java) | Java 1.8 | games | O(1) | AC | 0.140 s | 1720 KB | 11286514 |
| [1465_games.py](1465_games.py) | Python 3.12 x64 | games | O(1) | AC | 0.109 s | 444 KB | 11286512 |
| [1465_games.rs](1465_games.rs) | Rust 1.75 x64 | games | O(1) | AC | 0.046 s | 440 KB | 11286517 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1465_games_optimized.go](1465_games_optimized.go) | Go 1.14 x64 | games | O(1) | AC | 0.031 s | 308 KB | 11315353 |
| [1465_games_optimized.java](1465_games_optimized.java) \* | Java 1.8 | games | O(1) | AC | 0.14 s | 668 KB | 11324821 |
| [1465_games_bitmask.java](1465_games_bitmask.java) | Java 1.8 | games, bitmask | O(1) | AC | 0.093 s | 340 KB | 11328151 |
| [1465_games_optimized.py](1465_games_optimized.py) | Python 3.12 x64 | games | O(1) | AC | 0.093 s | 672 KB | 11328554 |
| [1465_implementation_parsing_optimized.rs](1465_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(1) | AC | 0.046 s | 68 KB | 11330232 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
