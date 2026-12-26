# 1140. El camino más corto de vuelta al centro de una cuadrícula hexagonal tras un paseo

[Timus 1140](https://acm.timus.ru/problem.aspx?space=1&num=1140) · dificultad 383 · geometry

Problema original del cuarto de final de la región central de Rusia, Rybinsk, 17–18 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un recorrido empieza en la celda central de una cuadrícula hexagonal. Tres direcciones entre celdas vecinas se llaman X, Y y Z, con Y entre X y Z. Hay como máximo 32000 segmentos rectos, cada uno indicado por dirección y longitud entera con signo no nula. Una longitud negativa invierte la dirección. Toda celda visitada queda a no más de 100 pasos del centro. Construya una ruta mínima desde la celda final hasta el centro.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero n (1 ≤ n ≤ 32000). Cada una de las n líneas siguientes contiene una dirección X, Y o Z y una longitud entera con signo no nula, separados por un espacio.

## Salida

Imprima el número entero de segmentos de vuelta m ≥ 0 en la primera línea. Escriba un segmento por línea siguiente, con dirección y longitud entera con signo no nula separados por un espacio.

## Evaluación

Se acepta cualquier ruta mínima. El checker semántico local analiza tokens separados por espacio en blanco, comprueba cantidad, direcciones y longitudes no nulas, llegada al centro y longitud total igual a la distancia hexagonal. Tolera otra distribución de espacios y no impone las líneas del formato del concurso. Las soluciones sí imprimen la cantidad y un segmento por línea según lo indicado arriba.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
X 4
Z -2
Y -1
X -2
Z 1
```

Salida:

```
2
X -1
Z 2
```

## Solución

En una cuadrícula hexagonal la dirección del medio es la suma de las otras
dos: un paso por `Y` lleva a la misma celda que un paso por `X` seguido de
uno por `Z`. Así que se suman las longitudes por dirección y el final del
paseo se escribe como `a·X + b·Z`, con `a = X + Y` y `b = Z + Y`. Un camino
de vuelta con longitud con signo `−m` por `Y` necesita además `a − m` por `X` y `b − m`
por `Z`, hacia atrás, y tiene `|a − m| + |m| + |b − m|` pasos. Una suma de
distancias de `m` a los puntos `a`, `0` y `b` es mínima en su mediana, así
que se toma `m` como la mediana de `a`, `0` y `b` y se imprimen las partes
no nulas de `X −(a − m)`, `Y −m`, `Z −(b − m)`. `O(n)`.

La mediana usa O(1) estado escalar. Sean I los bytes de entrada y B el búfer. C++, Java y ambas versiones Go leen registros de manera incremental con espacio auxiliar O(B) para los tokens numéricos acotados. Python básico y el único Rust retenido conservan además O(I) texto o tokens. Python optimizado conserva un bloque acotado y un token incompleto en vez de toda la entrada, con O(B) espacio bajo los límites numéricos. Se emiten como máximo tres segmentos. Leer cuesta O(I); con registros ordinarios de longitud acotada es O(n), como en las tablas.

Detalles a tener en cuenta:

- cuando `a` y `b` tienen el mismo signo, parte del camino va por `Y`;
  cuando los signos difieren, `m = 0` y `Y` no se usa;
- no se permiten tramos de longitud cero, así que se descartan, y la
  respuesta puede tener `0` tramos;
- la entrada debe tener al menos un tramo aunque termine en el centro
  (prueba 03); en el modo 1, el generador usa dos tramos que se cancelan
  cuando el tamaño solicitado produciría una ruta de entrada vacía;
- puede haber varios caminos más cortos; se acepta cualquiera.

Las respuestas se comprobaron con el comprobador en todas las pruebas y en
1200 paseos aleatorios; la fórmula de distancia del comprobador se comparó
con una búsqueda en anchura sobre todas las celdas a 100 o menos del
centro.

## Soluciones optimizadas

Go optimizado conserva la construcción por mediana. Guarda los tres totales direccionales en un solo array de tres enteros, obtiene la mediana de a, 0 y b limitando cero al intervalo entre a y b, y usa Scanner/ScanWords con conversión directa y un pequeño búfer de salida. Python optimizado lee bloques os.read y conserva solo el token incompleto entre bloques. Sigue acumulando X, Y y Z en un diccionario, deriva las dos coordenadas y ordena (a, 0, b) para la mediana. Las claves de bytes y la salida del proceso tras vaciar los flujos reducen sobrecostes; la geometría no cambia. Se omiten segmentos de longitud cero. La alternativa Rust incremental más lenta queda en el archivo privado.

## Notas por lenguaje

Las implementaciones básicas legibles cumplen los criterios en las cinco familias de lenguajes. Las implementaciones optimizadas separadas de Go y Python mantienen el mismo tiempo registrado que sus respectivas bases y usan menos memoria. Ambas filas optimizadas retenidas se comparan mediante pares de mediciones de sus fuentes Accepted exactas. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md), incluidas muestras pequeñas, tick y excepción de memoria estrictamente por debajo de 1024 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1140_geometry.cpp](1140_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 172 KB | 11345801 |
| [1140_geometry.go](1140_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 1396 KB | 11345803 |
| [1140_geometry.java](1140_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.109 s | 772 KB | 11345802 |
| [1140_geometry.py](1140_geometry.py) | Python 3.12 x64 | geometry | O(n) | AC | 0.078 s | 920 KB | 11345804 |
| [1140_geometry.rs](1140_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.031 s | 348 KB | 11345805 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1140_geometry_optimized.go](1140_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 908 KB | 11311067 |
| [1140_geometry_implementation_optimized.py](1140_geometry_implementation_optimized.py) | Python 3.12 x64 | geometry, implementation | O(n) | AC | 0.078 s | 804 KB | 11345807 |
