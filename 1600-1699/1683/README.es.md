# 1683. Reducir una tira a la mitad con pliegues enteros

[Timus 1683](https://acm.timus.ru/problem.aspx?space=1&num=1683) · dificultad 137 · greedy

Problema original de Stanislav Vasilyev, del X Campeonato Abierto Individual de la Universidad Estatal de los Urales, 28 de febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una tira de papel de 1 cm de ancho y n cm de largo se dobla hasta un
cuadrado de 1 × 1 cm con n capas. Cada doblez mide un número entero de
centímetros desde el extremo izquierdo y dobla esa parte hacia la
derecha, de modo que el extremo izquierdo se desplaza esa longitud.
Hallar el menor número de dobleces y las longitudes medidas.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

n (1 ≤ n ≤ 10⁹).

## Salida

La primera línea contiene el mínimo número de dobleces. La segunda contiene las longitudes medidas en orden, separadas por espacios. Se
acepta cualquier secuencia más corta.

## Evaluación

El repositorio usa `judging: checker`: exige la cuenta en la primera línea y las longitudes en la segunda, convirtiendo sus tokens enteros. El primero es la cuenta, igual al primer entero de la referencia, seguido de exactamente tantas longitudes. No usa el resto de la secuencia de referencia. Para x exige 1≤x<current y actualiza current:=max(x,current−x); al terminar debe quedar uno. Acepta cualquier secuencia mínima legal con esa disposición en dos líneas; conversión int admite signo más y ceros iniciales. Rechaza longitudes ausentes/sobrantes, un pliegue fuera de la tira actual, cero/negativas o longitud final mayor que uno. Con n=1 basta token 0, segunda línea vacía opcional. Nuestro n=11 muestra una alternativa a las mitades del programa.

## Ejemplos

### Ejemplo 1

Entrada:

```
11
```

Salida:

```
4
4 3 2 1
```

## Solución

Doblar a una distancia entera x, con 1 ≤ x < L, refleja la parte izquierda hacia la derecha. La longitud ocupada pasa a max(x, L − x), al menos ⌈L / 2⌉; la parte doblada puede sobresalir del resto. Elegir x = ⌊L / 2⌋ alcanza ese límite sin sobresalir. Por tanto, el mínimo de dobleces es el menor m con 2ᵐ ≥ n, es decir, ceil(log₂ n), y la construcción conservada realiza O(log n) pasos.

Espacio auxiliar: m=ceil(log₂ n)≤30, B tamaño de respuesta formateada. C++ didáctico guarda m long long en vector; Python m enteros y cadenas para join; Go/Rust m cadenas, Java StringJoiner componentes formateados. Son O(m) entradas y O(B) caracteres, más búferes de entrada/runtime. Con n≤10⁹ cada longitud tiene como máximo nueve cifras: B=O(m), espacio usual O(log n). Con n=1 no hay longitudes.

C++ reserva30 long long,240 bytes de datos, además de stdio. Java usa64 bytes de entrada y384 de respuesta: hasta30 longitudes de nueve dígitos, separadores y contador requieren303 bytes; int es seguro para n<=10^9. Python retiene m cadenas, O(m+B) para B bytes de salida. Go retiene entrada I y cadenas, O(I+m+B). Rust usa su implementación legible con respuesta acumulada.

Trampas:

- n = 1 no necesita dobleces: se imprime 0 y una lista vacía;
- el 4 3 2 1 del ejemplo es una de muchas respuestas, así que un
  verificador compara la cantidad y reproduce los dobleces.

El verificador reproduce cada doblez y compara la cantidad con la del
voraz.

## Soluciones optimizadas

Todas las variantes usan la misma construcción óptima de pliegues por mitades. La implementación separada de C++ guarda como máximo treinta longitudes en un arreglo local fijo de 30 valores long long (240 bytes de datos), en lugar de ampliar un vector. Evita un contenedor dinámico de pliegues; stdio y el entorno de ejecución aún pueden reservar búferes. Su menor tiempo mostrado queda por debajo del mínimo de comparación: tras aplicar ese mínimo a ambos tiempos, la ventaja conservada es la menor memoria registrada.

Java calcula el número de pliegues como 32−numberOfLeadingZeros(n−1), incluido cero para n=1, y codifica toda la respuesta directamente en un arreglo de 384 bytes. Como máximo treinta longitudes de nueve cifras, los separadores y el contador necesitan 303 bytes. Escribe y vacía la salida una vez antes de System.exit(0), sin retener cadenas de componentes formateados. Su pareja actual registra menor tiempo y memoria que Java básico.

Python calcula el contador con (n−1).bit_length(), conserva las longitudes formateadas y las une; después vacía stdout antes de os._exit(0). El almacenamiento de salida sigue siendo O(log n); omitir la finalización normal no mejora la complejidad asintótica ni garantiza una ventaja temporal portable. La pareja seleccionada de CPython es más rápida que Python básico, pero registra más memoria del proceso. Las ejecuciones anteriores de PyPy del mismo código optimizado son históricas y no proporcionan las métricas actuales de la tabla.

El analizador Go optimizado especializa la conversión numérica y la salida, conservando los bytes de entrada y las cadenas de pliegues. Su tiempo seleccionado empata con Go básico y registra menor memoria. Son observaciones emparejadas del programa completo, no mediciones aisladas de una técnica.

## Notas por lenguaje

Rust ya cumple con su implementación básica legible; no necesita una copia. Las filas optimizadas de C++, Java, Python y Go tienen cada una su propio Accepted del código exacto. Las cuatro usan menos de 1024 KB, por lo que su admisión numérica compara solo el tiempo. La selección del papel optimizado es independiente: primero el tiempo registrado y, a igual tiempo de comparación, menor memoria. El aumento de memoria de Python es un compromiso explícito. El tiempo bruto de C++ se conserva en la tabla y solo se aplica el mínimo al comparar según la política. Se mantienen las versiones básicas útiles.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1683_greedy.cpp](1683_greedy.cpp) | G++ 13.2 x64 | greedy | O(log n) | AC | 0.015 s | 176 KB | 11340826 |
| [1683_greedy.go](1683_greedy.go) | Go 1.14 x64 | greedy | O(log n) | AC | 0.031 s | 1100 KB | 11340827 |
| [1683_greedy.java](1683_greedy.java) | Java 1.8 | greedy | O(log n) | AC | 0.125 s | 1616 KB | 11340828 |
| [1683_greedy.py](1683_greedy.py) | Python 3.12 x64 | greedy | O(log n) | AC | 0.093 s | 332 KB | 11340830 |
| [1683_greedy.rs](1683_greedy.rs) | Rust 1.75 x64 | greedy | O(log n) | AC | 0.015 s | 232 KB | 11340833 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1683_greedy_optimized.cpp](1683_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(log n) | AC | 0.001 s | 112 KB | 11340835 |
| [1683_greedy_optimized.java](1683_greedy_optimized.java) | Java 1.8 | greedy | O(log N) time; bounded 384-byte answer | AC | 0.078 s | 448 KB | 11340282 |
| [1683_greedy_optimized.py](1683_greedy_optimized.py) | Python 3.12 x64 | greedy | O(log n) | AC | 0.062 s | 620 KB | 11327033 |
| [1683_greedy_parsing_optimized.go](1683_greedy_parsing_optimized.go) | Go 1.14 x64 | greedy, parsing | O(log n) | AC | 0.031 s | 916 KB | 11340836 |
