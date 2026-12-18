# 1203. A cuántas charlas puede asistir una persona

[Timus 1203](https://acm.timus.ru/problem.aspx?space=1&num=1203) · dificultad 78 · greedy

Problema original de Magaz Asanov, del Concurso por Equipos de la Universidad Estatal de los Urales, marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un congreso tiene `N ≤ 10⁵` charlas interesantes, cada una del minuto
`Ts` al minuto `Te`, `1 ≤ Ts < Te ≤ 30000`. Dos charlas a las que se
asiste no pueden solaparse, y entre ellas debe haber al menos un minuto:
tras una charla que termina en el 15, la siguiente puede empezar como
pronto en el 16. Hay que hallar el mayor número de charlas a las que
puede asistir una persona.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero N, 1 ≤ N ≤ 100000. Cada una de las N siguientes contiene tiempos enteros Ts Te con 1 ≤ Ts < Te ≤ 30000.

## Salida

El mayor número de charlas.

## Evaluación

Las pruebas comparan exactamente el token entero de respuesta e ignoran blancos y saltos de línea.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
8 10
1 2
5 8
3 5
6 7
10 11
12 14
```

Salida:

```
5
```

## Solución

El voraz clásico para planificar intervalos: tomar una y otra vez la
charla que termina antes entre las que empiezan después del final de la
última elegida. Cualquier horario óptimo puede cambiar su primera charla
por esa sin perder nada, y el argumento se repite.

Los tiempos son pequeños, así que no hace falta ordenar: para cada minuto
`e` se guarda el inicio más tardío entre las charlas que terminan en `e`.
Se recorren los minutos en orden; cuando el inicio más tardío en `e` es
posterior al último final elegido, se puede tomar una charla que termina
en `e`, y es la que antes termina de las disponibles. `O(N + T)` con
`T = 30000`.

El arreglo de inicios ocupa O(T). Las bases C++/Go/Java leen charlas en flujo con búfer fijo: espacio O(T + B), B tamaño acotado del búfer. Python sencillo conserva además O(I) de entrada/tokens y O(N) referencias de cortes; Rust sencillo guarda el String O(I) y valores analizados O(N): total O(T + I + N). Go optimizado también retiene todos los bytes de entrada: O(T + I). C++/Rust optimizados con búfer usan O(T + B + L), L longitud del token mayor. Los inicios de 16 bits reducen constantes, no el tamaño O(T) de la tabla. Se cuenta el almacenamiento de entrada; el trabajo de cubetas sigue siendo O(N + T) en todos. El nuevo lector Python usa O(T+B+H), con H la línea física más larga, no solo el token numérico más largo.

Detalles a tener en cuenta:

- una charla que empieza en el mismo minuto en que termina la anterior no
  está permitida, así que la comprobación es estricta: «inicio > último
  final»;
- las charlas idénticas repetidas cuentan como mucho una vez.

El runner verifica respuestas guardadas y usa la base C++ declarada para entradas generadas. Un planificador separado que ordene intervalos permite validar el voraz por buckets, incluida la separación estricta.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

Las alternativas C++ y Rust analizan números desde búferes acotados y guardan inicios máximos en enteros de16 bits, pues los tiempos no superan30000. Conservan el barrido voraz por finales; las celdas compactas cambian constantes de espacio, no el algoritmo.

La alternativa Python lee bloques de 8 KB y termina la línea física actual antes de dividir, por lo que cada lote contiene pares completos. map y zip convierten pares sin yields por token. Una memoryview sobre bytearray inicializado a cero ofrece celdas de 16 bits sin signo, sin importar array. Con H la línea más larga y B fijo, el espacio vivo es O(T+B+H); no se conserva toda la entrada. Se mantienen el greedy por finales y la comparación estricta start > last-end.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

## Notas por lenguaje

Esta revisión solo nombra los parámetros existentes de 64 bits de conversión entera/flotante en versión optimizada en Go; expandir las constantes reproduce el texto ejecutable original. Go sencillo y los comentarios significativos no cambian.

Ningún lenguaje necesita nada especial.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1203_greedy.cpp](1203_greedy.cpp) | G++ 13.2 x64 | greedy | O(N + T) | AC | 0.109 s | 304 KB | 11283566 |
| [1203_greedy.go](1203_greedy.go) | Go 1.14 x64 | greedy | O(N + T) | AC | 0.125 s | 4420 KB | 11303282 |
| [1203_greedy.java](1203_greedy.java) | Java 1.8 | greedy | O(N + T) | AC | 0.109 s | 620 KB | 11303457 |
| [1203_greedy.py](1203_greedy.py) | Python 3.12 x64 | greedy | O(N + T) | AC | 0.109 s | 14476 KB | 11283574 |
| [1203_greedy.rs](1203_greedy.rs) | Rust 1.75 x64 | greedy | O(N + T) | AC | 0.015 s | 4176 KB | 11283580 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1203_greedy_optimized.cpp](1203_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N + T) | AC | 0.001 s | 164 KB | 11303579 |
| [1203_greedy_optimized.py](1203_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N + T) | AC | 0.109 s | 568 KB | 11339596 |
| [1203_greedy_optimized.rs](1203_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N + T) | AC | 0.015 s | 276 KB | 11339559 |
| [1203_greedy_optimized.go](1203_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N + T) | AC | 0.015 s | 6228 KB | 11330991 |
