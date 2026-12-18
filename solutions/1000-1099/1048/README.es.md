# 1048. Suma de dos números de hasta un millón de cifras

[Timus 1048](https://acm.timus.ru/problem.aspx?space=1&num=1048) · dificultad 201 · implementation

Problema original de Stanislav Vasiliev y Alexander Klepinin, del concurso universitario de programación de la Universidad Estatal de los Urales, 25 de marzo de 2000.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos enteros positivos tienen `N` cifras cada uno (`1 ≤ N ≤ 10^6`, se
permiten ceros a la izquierda), y su suma también cabe en `N` cifras. Se
dan en columnas: la línea `i` contiene la `i`-ésima cifra de cada número.
Imprime la suma con exactamente `N` cifras.

Límite de tiempo: 2 segundos. Límite de memoria: 16 MB.

## Entrada

`N` y luego `N` líneas con dos cifras separadas por un espacio.

## Salida

Las `N` cifras de la suma en una línea.

## Evaluación

Se compara un solo token con los N dígitos, incluidos los ceros iniciales. Los casos de un millón de cifras cubren cadenas largas de acarreo, operandos con pocos dígitos no nulos y cadenas separadas por columnas que detienen el acarreo.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
0 3
5 4
6 1
8 7
```

Salida:

```
3985
```

### Ejemplo 2

Entrada:

```
3
0 0
4 5
5 5
```

Salida:

```
100
```

## Solución

Sumamos columnas de derecha a izquierda. Con suma de cifras `s`
y acarreo entrante `c`, escribimos `(s + c) mod 10` y pasamos
`(s + c) div 10` a la izquierda. El acarreo inicial es cero; como
`0 ≤ s ≤ 18`, siempre es 0 o 1 y el valor temporal no supera 19.
Por inducción, el sufijo procesado contiene las cifras bajas exactas
de su suma y el resto se transmite por acarreo. La garantía de que
la suma cabe en `N` cifras hace que el acarreo final sea cero.
Conservamos las `N` cifras, incluidos ceros iniciales, sin añadir otra cifra.

## Soluciones optimizadas

Rust lee por bloques y guarda el primer dígito si un par cruza un límite de bloque. Conserva las sumas por columna y las sustituye por dígitos del resultado. Frente a guardar toda la entrada, consume menos memoria con el mismo tiempo registrado.

## Notas por lenguaje

C++, Go y Java leen con búfer y reutilizan el vector de sumas para la salida. Rust básico también conserva la entrada. Python elimina los espacios en blanco del flujo de bytes y separa los dos operandos antes de sumar. Cada versión requiere O(N) tiempo y espacio.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1048_implementation.cpp](1048_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 1184 KB | 11278646 |
| [1048_implementation.go](1048_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.062 s | 1976 KB | 11278650 |
| [1048_implementation.java](1048_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.140 s | 2080 KB | 11278656 |
| [1048_implementation.py](1048_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.406 s | 10360 KB | 11278662 |
| [1048_implementation.rs](1048_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 10248 KB | 11278658 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1048_implementation_optimized.rs](1048_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 1156 KB | 11341563 |
