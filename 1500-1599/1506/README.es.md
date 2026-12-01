# 1506. Columnas de números

[Timus 1506](https://acm.timus.ru/problem.aspx?space=1&num=1506) · dificultad 134 · implementation

Problema original de Stanislav Vasiliev, del cuarto de final de Ekaterimburgo del XXXI ACM ICPC, 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que imprimir N números de 0 a 999 (1 ≤ N ≤ 100) en K columnas
(1 ≤ K ≤ N) con el menor número de filas. Todas las columnas tienen la
misma altura salvo la última, que puede ser más corta. Los números
llenan la primera columna de arriba abajo, luego la segunda, y así
sucesivamente. Cada número va alineado a la derecha en un campo de
4 caracteres, y ninguna línea tiene espacios finales.
Se garantiza que existe una tabla con exactamente K columnas no vacías.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene enteros N y K: 1 ≤ N ≤ 100, 1 ≤ K ≤ N. La segunda contiene N enteros de [0, 999]. Se garantiza una tabla con exactamente K columnas no vacías.

## Salida

Imprima la tabla alineada descrita. Termine cada fila no vacía con un salto de línea, sin espacios después del último número.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación. En particular, conserva la alineación de la tabla y el relleno inicial de cada campo.

## Ejemplos

### Ejemplo 1

Entrada:

```
8 3
0 9 90 123 4 56 789 8
```

Salida:

```
   0 123 789
   9   4   8
  90  56
```

## Solución

El menor número de filas es H = ⌈N / K⌉. Toda altura válida h cumple
h ≥ H y (K − 1)·h < N. La garantía de existencia implica entonces
(K − 1)·H < N, así que con altura H la última columna no queda vacía.
La columna c tiene los números
de índices c·H a c·H + H − 1, así que la fila r está formada por los
números c·H + r que existen, para c = 0, 1, …; se acaban en la primera
columna agotada, que solo puede ser la última. Cada uno se imprime en
un campo de 4 y ahí termina la fila. `O(N)`.

Detalles a tener en cuenta:

- los números bajan por las columnas, no van a lo largo de las filas
  (prueba 01);
- cada número ocupa 4 caracteres, también el primero, así que cada
  línea empieza con espacios (prueba 01);
- cuando la última columna es más corta, las filas de abajo terminan un
  número antes, sin espacios finales (prueba 06);
- la garantía de existencia es esencial: la última columna debe tener
  al menos un número (prueba 06); no todo par con 1 ≤ K ≤ N es viable;
- K = N da una sola fila y K = 1 una sola columna (pruebas 03, 04).

Cada valor se visita una vez: O(N) para números acotados de tres cifras, más O(I) para leer I bytes. C++ y Go sencillos guardan O(N) valores y emiten filas. Java sencillo también guarda O(N) caracteres de salida; Rust y Python sencillos retienen O(I) texto/tokens y O(N) valores o salida. C++ y Rust de capacidad fija reservan 100 valores; Java y Python optimizados conservan O(N) espacio. Ninguno necesita otra tabla rectangular.

## Soluciones optimizadas

`1506_implementation_optimized.py` sigue idéntico byte por byte. El Accepted exacto elegido en CPython 3.12 #11327027 mide 0.046 s / 720 KB; la muestra actual guardada da puestos 1/291 en tiempo y 285/291 en memoria. Por debajo de 1024 KB solo cuenta el tiempo: cumple el criterio común vigente y correctamente no tiene asterisco. El mismo archivo obtuvo antes Accepted #11325476 en PyPy 3.10 con 0.125 s / 248 KB. Cada par pertenece a su propia ejecución: CPython aporta el tiempo elegido; la observación anterior sobre ahorro de memoria corresponde a PyPy. Se conservan las versiones docentes.

`1506_implementation_optimized.py`. Mantiene height=ceil(n/k) y distribución por columnas. Analiza números una vez y recorre row,row+height,..., emitiendo una fila de campos de ancho cuatro alineados a la derecha. Elimina todas las filas formateadas acumuladas y la lista cortada de textos numéricos. Conserva la lista de enteros: O(n) tiempo y espacio. El relleno inicial y los saltos son significativos. La fila Accepted indica el runtime real y sus medidas emparejadas. Vacía salida antes de os._exit(0), que omite cierre del intérprete; la mejora medida de memoria depende del runtime y no implica aceleración asintótica.

Frente a `1506_implementation.py`: tiempo 0.093 s → 0.125 s; memoria 460 KB → 248 KB.

La solución optimizada en C++ guarda los números en un arreglo fijo de
100 `int` en la pila en lugar de un `std::vector`, ya que N ≤ 100, así
que el programa no reserva nada en el montón:
{1506_implementation_optimized.cpp}.

La solución optimizada en Java rellena cada celda por su cuenta:
convierte el número con `Integer.toString` y pone espacios delante hasta
4 caracteres, en lugar de llamar a `String.format`, que crea un
formateador nuevo y analiza el patrón en cada celda. Un número de hasta
999 tiene como mucho tres cifras, así que cada celda lleva al menos un
espacio delante: {1506_implementation_optimized.java}.

### Mejora medida

Son comparaciones históricas de mediciones emparejadas, no otra regla de admisión. Se conservan las bases. Una reducción negativa indica mayor coste; un solo tick no demuestra aceleración computacional. La admisión actual sigue los criterios comunes siguientes.

- `1506_implementation_optimized.cpp`: reducción de tiempo +0.00%;
  reducción de memoria +48.98%; base: `1506_implementation.cpp`.

- `1506_implementation_optimized.java`: reducción de tiempo +14.68%;
  reducción de memoria +56.56%; base: `1506_implementation.java`.

`1506_implementation_optimized.rs`. Guarda hasta 100 valores en un arreglo u16 fijo, los indexa por columna y fila y emite directamente el relleno necesario. No conserva cadenas por valor, filas concatenadas ni toda la salida. El trabajo es O(N); el almacenamiento queda limitado al arreglo fijo y al estado de impresión numérica. Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `1506_implementation.rs`: tiempo 0.015 s → 0.031 s; memoria 252 KB → 52 KB.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

La caché incluye otros autores sin corte por ID o fecha. Python usa la familia actual: CPython elegido ocupa 1/291 en tiempo. Comparación histórica PyPy: 279/291 en tiempo y 2/291 en memoria. Rust carece de rivales actuales, por lo que se usan dos antiguos (1.25 y 1.58); el optimizado ocupa 2/3 en tiempo y 1/3 en memoria y cumple por tiempo, no por una excepción de mejora. Son comparaciones guardadas, no recién descargadas. Las métricas Accepted siguen emparejadas con sus fuentes exactas.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1506_implementation.cpp](1506_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11287283 |
| [1506_implementation.go](1506_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1108 KB | 11287284 |
| [1506_implementation.java](1506_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.109 s | 976 KB | 11287286 |
| [1506_implementation.py](1506_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.093 s | 460 KB | 11287285 |
| [1506_implementation.rs](1506_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 252 KB | 11287287 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1506_implementation_optimized.cpp](1506_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 100 KB | 11304437 |
| [1506_implementation_optimized.java](1506_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 424 KB | 11304438 |
| [1506_implementation_optimized.rs](1506_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.031 s | 52 KB | 11325099 |
| [1506_implementation_optimized.py](1506_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) time; O(n) space | AC | 0.046 s | 720 KB | 11327027 |
