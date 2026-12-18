# 1574. Matemáticos y paréntesis

[Timus 1574](https://acm.timus.ru/problem.aspx?space=1&num=1574) · dificultad 353 · strings

Problema original de Alexander Toropov, del USU Junior Contest (XIV Campeonato Abierto por Equipos de Programación para Escolares de la Región de Sverdlovsk), octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una cadena no vacía de paréntesis, de longitud 1 ≤ n ≤ 100000, cuente sus cortes cíclicos que producen una secuencia correcta: igual número total de aperturas y cierres, y ningún prefijo con más cierres. Los cortes de 0 a n−1 cuentan por separado aunque produzcan cadenas idénticas.

Tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

La línea de paréntesis.

## Salida

El número de esos desplazamientos.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
)((())
```

Salida:

```
1
```

### Ejemplo 2

Entrada:

```
(())(())
```

Salida:

```
2
```

### Ejemplo 3

Entrada:

```
(()())
```

Salida:

```
1
```

## Solución

Sea p(j) el balance de los primeros j caracteres y p(0)=0. Si p(n)≠0 ninguna rotación sirve. Suponga p(n)=0 y corte tras i caracteres, 0≤i<n. Un prefijo rotado de longitud t tiene balance p(i+t)−p(i) si t≤n−i. Al atravesar el final original pasa a p(n)−p(i)+p(i+t−n)=p(i+t−n)−p(i). Cambia el índice del prefijo original tras envolver, pero todos se comparan con p(i). Por tanto todos los balances rotados son no negativos exactamente cuando p(i) es mínimo global.

Cuente mínimos entre p(0),…,p(n−1), o entre p(1),…,p(n): p(0)=p(n) representa el mismo corte y se incluye una sola vez. Mínimo y multiplicidad se mantienen en O(n). C++/Go/Java sencillos ya lo hacen en línea, reteniendo O(n) cadena y O(1) estado numérico; Python y Rust sencillos materializan O(n) prefijos. Los distintos con búfer procesan en flujo sin array de n celdas, con bloques Java de 16384 bytes y Python de 4096 bytes.

- una línea como `(())(())` da la misma línea correcta con dos
  desplazamientos distintos, y ambos cuentan (el segundo ejemplo);
- el desplazamiento por cero también cuenta (el tercer ejemplo);
- una línea desequilibrada solo tiene la respuesta 0, aunque algún
  desplazamiento mantenga todos los balances no negativos
  (pruebas 04, 05).

## Soluciones optimizadas

`1574_strings_optimized.java` usa el mismo balance/mínimo/multiplicidad en línea que Java sencillo. El sencillo guarda String de BufferedReader, sin array de prefijos; el distinto lee 16384 bytes por bloque sin guardar la cadena. Un mínimo nuevo reinicia y uno igual incrementa, con balance total no cero dando cero. Ambos O(n), el distinto usa búfer fijo. Los docentes con arrays son Python y Rust.

Accepted exacto Java 1.8 #11327330 sigue en 0.109 s / 560 KB. El corte guardado 20 de noviembre de 2026 daba tiempo 5/22 y memoria 2/22; bajo 1024 KB solo se evalúa tiempo, cumple sin estrella Java. El anterior #11325019 con 0.125 s / 480 KB es un par histórico separado. Estas cifras ligadas sustituyen el puesto chino 13/22 conflictivo sin evidencia correspondiente.

- `1574_strings_optimized.java`: 0.109 s / 560 KB; base didáctica conservada `1574_strings.java`: 0.125 s / 1196 KB.

`1574_strings_optimized.py` conserva el contador de mínimos y lee bloques fijos de 4096 bytes. No guarda cadena completa ni prefijos: O(n) tiempo, O(B) búfer con B=4096 y contadores acotados; vacía salida antes de terminar. Se mantiene Python sencillo con prefijos. Java sencillo retiene línea y cuenta en línea; Java optimizado lee bloques como se describió.

Accepted exacto CPython 3.12 #11326664: 0.093 s / 676 KB. Comparación guardada 2026-11-20 con compiladores actuales de la familia: tiempo 1/45, memoria 9/45. Por debajo de 1024 KB, admisión estricta solo por tiempo.

- `1574_strings_optimized.py`: 0.093 s / 676 KB; base didáctica conservada `1574_strings.py` (Python 3.12 x64): 0.093 s / 5252 KB; cambio de tiempo +0.0%; cambio de memoria -87.1%.

`1574_strings_optimized.cpp`. Conserva el recuento exacto del balance mínimo de prefijos. Lee bloques de 16 KiB con fread en lugar de una llamada getchar con bloqueo por carácter. Un mínimo menor reinicia el contador en uno; uno igual lo incrementa. Omite separadores que no sean paréntesis y devuelve cero si el balance final no es cero. El prefijo no vacío de longitud completa representa el corte cíclico inicial. Tiempo O(n), almacenamiento auxiliar fijo.

Accepted del fuente exacto #11326997: 0.015 s / 92 KB. Muestra G++ 13.2 guardada el 2026-11-20: tiempo 1/58, memoria 1/56. Se conservan los fuentes didácticos.

Medición de Python documentada anteriormente: Frente a `1574_strings.py`: tiempo 0.093 s → 0.14 s; memoria 5252 KB → 1 412 KB.

Las versiones en C++, Go y Rust cuentan las apariciones del saldo mínimo de los prefijos mientras leen la entrada. Al aparecer un saldo menor, el contador vuelve a uno. Se cuentan los prefijos de longitudes de 1 a n. Cuando el saldo total es cero, el prefijo completo sustituye al vacío, ya que los dos representan el mismo corte cíclico. C++ usa entrada estándar con búfer, Go lee bloques de tamaño fijo y Rust usa el búfer de la entrada estándar. El tiempo es O(n) y el espacio adicional es O(1).

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

La cobertura actual usa C++/Java/Python optimizados sin cambios y Rust sencillo que cumple. Go optimizado sin cambios tiene aprobación cualitativa ligada a fuente sin puesto numérico elegible. Java/Python sencillos se conservan como docentes y pierden sus estrellas obsoletas; Go optimizado conserva la marca pendiente. Cada par sigue ligado a su Accepted exacto, sin copias idénticas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1574_strings.cpp](1574_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.031 s | 500 KB | 11287829 |
| [1574_strings.go](1574_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1768 KB | 11287832 |
| [1574_strings.java](1574_strings.java) | Java 1.8 | strings | O(n) | AC | 0.125 s | 1196 KB | 11287835 |
| [1574_strings.py](1574_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.093 s | 5252 KB | 11287834 |
| [1574_strings.rs](1574_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 2068 KB | 11287836 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1574_strings_optimized.cpp](1574_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 92 KB | 11326997 |
| [1574_strings_optimized.go](1574_strings_optimized.go) \* | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 824 KB | 11310380 |
| [1574_strings_optimized.rs](1574_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 208 KB | 11310379 |
| [1574_strings_optimized.java](1574_strings_optimized.java) | Java 1.8 | strings | O(N) time; O(1) auxiliary space | AC | 0.109 s | 560 KB | 11327330 |
| [1574_strings_optimized.py](1574_strings_optimized.py) | Python 3.12 x64 | strings | O(N) time; O(B) buffer space | AC | 0.093 s | 676 KB | 11326664 |

\* Accepted; Go optimizado carece de comparación numérica elegible. Su aprobación cualitativa exacta cubre el algoritmo sin establecer puesto; conserva la marca pendiente.
