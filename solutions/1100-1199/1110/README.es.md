# 1110. Todos los restos cuya potencia N-ésima da resto Y

[Timus 1110](https://acm.timus.ru/problem.aspx?space=1&num=1110) · dificultad 53 · bruteforce

Problema original de la Olimpiada Nacional Búlgara de Informática, primer día.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados `N`, `M` e `Y` (`0 < N < 999`, `1 < M < 999`, `0 < Y < 999`), halla
todos los enteros `X` de `[0, M − 1]` con `X^N mod M = Y`.

Los tres valores de entrada N, M e Y son enteros.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

`N M Y` en una línea.

## Salida

Todos esos `X` en orden creciente, separados por espacios, o `-1` si no
hay ninguno.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 10 9
```

Salida:

```
3 7
```

## Solución

Hay menos de mil candidatos, así que se prueba cada `X` y se calcula
`X^N mod M` por exponenciación rápida, reduciendo módulo `M` tras cada
multiplicación. `O(M log N)`.

La exponenciación conserva result*b^e congruente con el X^N original
módulo M. Multiplicar result para exponente impar, elevar b al cuadrado
y dividir e entre dos conserva el invariante; e=0 da el resto exacto.
Se prueba cada X de 0 a M-1 una sola vez, obteniendo todas y solo las
raíces en orden. El resultado vacío justifica -1. Con N=1 el trabajo
por candidato es constante.

La potencia usa O(1) palabras aritméticas. C++ simple guarda O(M) raíces enteras; Go/Rust simples guardan cadenas y respuesta unida, Java simple un constructor de respuesta. Python simple conserva enteros y salida formateada. Con P bytes de salida se usa O(M+P), aquí O(M) porque cada raíz tiene como máximo tres cifras. Python/Rust retienen I bytes de entrada. C++ optimizado emite con O(1) estado; Java optimizado guarda O(M) marcas/bytes; Python optimizado conserva cadenas y respuesta unida. Go optimizado añade las raíces decimales directamente a una respuesta de O(M) bytes, con búfer de entrada fijo de 4096 bytes y sin conservar toda la entrada ni cadenas de raíces separadas. Búferes de biblioteca aparte.

Detalles a tener en cuenta:

- `Y` puede ser `M` o mayor; un resto nunca lo es, y entonces la
  respuesta es `-1`;
- `X^N` es enorme: se reduce en cada paso, y los productos quedan por
  debajo de `M²`, que cabe en 32 bits;
- con `N = 1` la respuesta es solo `Y` siempre que `Y < M`.

Las respuestas se comprobaron con la multiplicación repetida simple, `N`
multiplicaciones para cada `X`.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

versión optimizada en Java. Java conserva la búsqueda exhaustiva de raíces modulares por cuadrados sucesivos, pero empareja x con M-x: sus potencias son iguales si N es par y opuestas módulo M si es impar. Una exponenciación comprueba ambos residuos; trata el cero aparte y Y>=M no tiene raíces. Un arreglo booleano marca las raíces y un búfer de bytes acotado las emite en orden creciente, o -1. Con M<999 cada raíz usa como máximo tres cifras, así que bastan 4*M bytes de respuesta. Tiempo O(M log N), espacio auxiliar O(M). Conserva el análisis directo de enteros; no introduce tablas de respuestas ni otro método teórico de raíces.

versión optimizada en Python. Ambas versiones Python ya usan pow
de tres argumentos y una respuesta unida. La optimizada guarda cadenas
directamente en vez de enteros convertidos al imprimir, lee mediante
stdin.buffer, escribe sin salto final, vacía explícitamente y llama
a os._exit(0). Conserva los tests de raíces, orden creciente y -1 si
no hay ninguna. Cambia salida/finalización, no la enumeración modular. Los pares de las tablas registran menos tiempo y más memoria para Python optimizado. Un solo tic mostrado no demuestra por sí mismo una aceleración general.

La versión optimizada en C++ imprime cada raíz modular en cuanto la búsqueda ascendente la encuentra, sin reunir las raíces en un vector. Conserva el orden creciente y escribe -1 si no existe ninguna raíz.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

La alternativa Go lee tokens incrementalmente con un búfer fijo de 4096 bytes, sin conservar toda la entrada. Serializa la respuesta con strconv en un único búfer de bytes y lo escribe una vez, sin fmt ni interfaces genéricas de valores. Se conservan la búsqueda ascendente de raíces y la potencia por cuadrados. La respuesta tiene como máximo M números de anchura acotada: O(M) espacio más el búfer fijo. Tiempo O(I+M log N), con I bytes de entrada.

## Notas por lenguaje

- Python usa el `pow` de tres argumentos incorporado; los demás lenguajes
  llevan una pequeña función de potencia.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1110_bruteforce.cpp](1110_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(M log N) | AC | 0.015 s | 196 KB | 11279202 |
| [1110_bruteforce.go](1110_bruteforce.go) | Go 1.14 x64 | bruteforce | O(M log N) | AC | 0.015 s | 1104 KB | 11279203 |
| [1110_bruteforce.java](1110_bruteforce.java) | Java 1.8 | bruteforce | O(M log N) | AC | 0.109 s | 1568 KB | 11279205 |
| [1110_bruteforce.py](1110_bruteforce.py) | Python 3.12 x64 | bruteforce | O(M log N) | AC | 0.078 s | 352 KB | 11279204 |
| [1110_bruteforce.rs](1110_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(M log N) | AC | 0.015 s | 212 KB | 11279206 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1110_bruteforce_optimized.cpp](1110_bruteforce_optimized.cpp) | G++ 13.2 x64 | bruteforce | O(M log N) | AC | 0.015 s | 128 KB | 11303557 |
| [1110_bruteforce_optimized.java](1110_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(M log N) time; O(M) auxiliary space | AC | 0.078 s | 324 KB | 11335478 |
| [1110_bruteforce_optimized.py](1110_bruteforce_optimized.py) | Python 3.12 x64 | bruteforce | O(M log N) | AC | 0.062 s | 624 KB | 11335534 |
| [1110_bruteforce_optimized.go](1110_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(M log N) | AC | 0.015 s | 812 KB | 11339554 |
