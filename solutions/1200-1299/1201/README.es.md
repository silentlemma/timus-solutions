# 1201. Un calendario mensual con una fecha entre corchetes

[Timus 1201](https://acm.timus.ru/problem.aspx?space=1&num=1201) · dificultad 365 · implementation

Problema original de Alexander Klepinin, del Concurso por Equipos de la Universidad Estatal de los Urales, marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una fecha entre los años 1600 y 2400, hay que imprimir el
calendario de su mes: siete filas, de lunes a domingo, una columna por
semana y la fecha dada entre corchetes. Los años bisiestos siguen la
regla gregoriana.

Un año es bisiesto exactamente si es divisible por 4 y además no lo es por 100 o también lo es por 400.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La entrada es una fecha válida de tres enteros: día d (1 ≤ d ≤ 31), mes m (1 ≤ m ≤ 12) y año y (1600 ≤ y ≤ 2400).

## Salida

Exactamente siete líneas con el formato de los ejemplos. Cada fila
empieza con `mon` … `sun`; cada semana ocupa cinco caracteres, la última
cuatro, salvo la casilla con la fecha entre corchetes. El día va alineado
a la derecha en dos caracteres tras dos espacios. En la fecha dada,
el espacio anterior y el posterior se
sustituyen por `[` y `]`.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
9 2 2024
```

Salida:

```
mon        5   12   19   26
tue        6   13   20   27
wed        7   14   21   28
thu   1    8   15   22   29
fri   2  [ 9]  16   23     
sat   3   10   17   24     
sun   4   11   18   25     
```

### Ejemplo 2

Entrada:

```
28 2 2100
```

Salida:

```
mon   1    8   15   22
tue   2    9   16   23
wed   3   10   17   24
thu   4   11   18   25
fri   5   12   19   26
sat   6   13   20   27
sun   7   14   21  [28]
```

## Solución

Se cuentan los días desde el 1 de enero del año 1, lunes en el
calendario gregoriano, hasta el primer día del mes: `365·(y−1)` más los
días bisiestos `⌊(y−1)/4⌋ − ⌊(y−1)/100⌋ + ⌊(y−1)/400⌋` más la duración
de los meses anteriores del año. El resto módulo 7 es la fila del primer
día, y el mes necesita `⌈(first + days)/7⌉` columnas. Después cada
casilla es simplemente el día `7·column + row − first + 1` cuando cae
dentro del mes. Se imprimen casillas de cinco caracteres, omitiendo el
espacio final de la última columna, pero conservando el corchete de
cierre de la fecha seleccionada. `O(1)`.

Detalles a tener en cuenta:

- 1900 no es bisiesto pero 2000 sí;
- un mes puede necesitar cuatro, cinco o seis columnas;
- los anchos son fijos incluso donde la casilla está vacía, así que las
  filas que terminan antes de la última semana conservan sus espacios
  finales; las salidas esperadas de estas pruebas se comparan carácter a
  carácter después de aplicar `rstrip()` al final de toda la salida,
  no de cada línea;
- una fecha entre corchetes en la última columna sigue ocupando cinco
  caracteres, incluido el `]` de cierre (pruebas 04 y 08);
- una fecha de una cifra entre corchetes conserva su relleno: `[ 1]`.

Los calendarios se compararon con una solución escrita aparte en 605
fechas, entre ellas los extremos del rango y varios febreros.

## Soluciones optimizadas

C++ y Go calculan el primer día de la semana con la fórmula gregoriana de años bisiestos y generan las celdas directamente en búferes de bytes de tamaño fijo. Conservan los espacios y los corchetes del día elegido. C++ escribe una fila por vez. Go prepara las siete filas en un búfer y lee la fecha en un búfer fijo de bytes. Usa los descriptores estándar directamente y completa las escrituras parciales.

La auditoría guardada ligada a fuentes califica las bases reutilizadas Python y Rust según los [criterios compartidos](../../RATING_CRITERIA.md). Java base #11283552 con 0.125 s / 1752 KB falla el umbral numérico: la cobertura rápida corresponde al archivo distinto `1201_implementation_optimized.java`, 0.109 s / 920 KB, no a reutilizar Scanner. También cumplen C++, Go y Rust optimizados; Go sencillo cumple mediante la alternativa de todas las versiones del mismo lenguaje sin rivales exactos. C++/Java sencillos quedan didácticos sin estrella. Bajo 1024 KB solo cuenta tiempo; Go sencillo requiere ambas métricas. Las muestras exactas pequeñas usan referencia y margen de un tic temporal; una muestra exacta vacía recurre a otras versiones del mismo lenguaje. Todos los pares Accepted y bases significativas se conservan sin copias idénticas.

`1201_implementation_optimized.java` conserva el cálculo del calendario y sus celdas. Lee los tres enteros de fecha con FastInput y un búfer fijo de 1024 bytes en lugar de Scanner, evitando su inicialización general; los métodos genéricos de tokens no usados no forman parte del algoritmo del calendario. La construcción de salida no cambia. Fecha acotada, hasta doce longitudes mensuales y siete filas de hasta seis celdas dan tiempo y espacio algorítmico O(1); la lectura añade trabajo lineal en bytes de entrada.

Frente a `1201_implementation.java`: tiempo 0.125 s → 0.109 s; memoria 1752 KB → 920 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1201_implementation_optimized.rs`. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

Accepted #11328519 (Rust 1.75 x64): **0.015 s / 244 KB**. Comparación archivada: `1201_implementation.rs` (Rust 1.75 x64) — 0.046 s / 252 KB (#11283556).

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes construyen cada fila casilla a casilla con los
  mismos anchos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1201_implementation.cpp](1201_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.031 s | 196 KB | 11283545 |
| [1201_implementation.go](1201_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1124 KB | 11283546 |
| [1201_implementation.java](1201_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.125 s | 1752 KB | 11283552 |
| [1201_implementation.py](1201_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 560 KB | 11283551 |
| [1201_implementation.rs](1201_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.046 s | 252 KB | 11283556 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1201_implementation_optimized.cpp](1201_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 104 KB | 11311038 |
| [1201_implementation_optimized.go](1201_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.015 s | 284 KB | 11311222 |
| [1201_implementation_optimized.java](1201_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 920 KB | 11324803 |
| [1201_implementation_optimized.rs](1201_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.015 s | 244 KB | 11328519 |
