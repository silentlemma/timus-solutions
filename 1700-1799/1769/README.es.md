# 1769. El menor entero positivo ausente de una cadena de dígitos

[Timus 1769](https://acm.timus.ru/problem.aspx?space=1&num=1769) · dificultad 206 · strings

Problema original de Daniil Ayzenshteyn, del XIV Campeonato de los Urales de Programación Competitiva, 10 de abril de 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una línea no vacía de cifras decimales, hallar el menor entero
positivo cuya notación decimal no aparece en la línea.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

La línea, de a lo sumo 10⁵ cifras.

## Salida

Ese entero.

## Evaluación

Comparación exacta de tokens: imprimir un solo entero positivo ausente mínimo en notación decimal canónica. Se ignora espacio exterior; valor incorrecto, ceros iniciales, signos, fracciones y tokens extra/ausentes fallan. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
0123456789101112131415
```

Salida:

```
16
```

## Solución

Una cadena de n≤100000 dígitos tiene como mucho n ventanas de cada longitud, menos que los900000 enteros positivos de seis cifras. Falta alguno, por lo que el mínimo ausente A tiene a lo sumo D=6 cifras. Se omiten ventanas con cero inicial; el número tras ese cero aún se examina desde la posición siguiente. Marcar todas las subcadenas legales de longitudes1..D y probar positivos crecientes demuestra minimalidad y cota finita.

Las bases C++/Go/Java/Rust ya construyen códigos numéricos desde cada comienzo no nulo: no crean cadenas por subcadena ni conjuntos de cadenas. Inicializan M=1000001 banderas, hacen O(Dn) marcas y hasta A≤999999 pruebas de respuesta. Tiempo completo O(Dn+M), incluida inicialización/búsqueda; espacio de entrada más O(M) banderas. C++ vector<bool> está empaquetado; Go/Java/Rust guardan una casilla booleana por código (Rust Vec<bool> no comprime bits).

Python base conserva todos los comienzos no nulos y un conjunto de cadenas para todas las longitudes. Cortar/hashear longitud l cuesta O(l): tiempo esperado de tabla hash O(D²n+D·A), hasta O(Dn) entradas y O(D²n) caracteres, más O(n) comienzos/entrada. La tabla explicita estos costes, en vez de O(6n) común; D y M son constantes aquí.

Nuestro ejemplo comienza por cero y concatena1..15: todos aparecen,16 no. Cero no es candidato. Las pruebas incluyen ceros iniciales, repetición, longitud máxima y un ciclo decimal de Bruijn de orden5 rotado: contiene los90000 códigos positivos de cinco cifras, obligando seis cifras de respuesta. Comprobaciones independientes del lenguaje de subcadenas verifican el mínimo; se distingue de tiempos del juez.

## Soluciones optimizadas

Se prueban longitudes k de 1 a 6. Las últimas k cifras forman un entero. Solo se marcan ventanas completas de valor al menos 10^(k−1), pues los códigos menores tienen un cero inicial. El primer código libre en orden ascendente es mínimo porque ya se agotaron las longitudes menores. Cada longitud usa marcas para 9·10^(k−1) códigos. Al sumar la progresión geométrica se obtiene tiempo O(Dn+10^D) y espacio O(n+10^D) incluida la entrada.

## Notas por lenguaje

Rust y Python reducen el valor módulo 10^k. Java añade la cifra nueva y resta la saliente multiplicada por 10^k. Java y Rust empaquetan 64 marcas por palabra. Python busca el primer cero en un arreglo de bytes. Java y Python redujeron tiempo y memoria. Rust ahorró memoria a igual tiempo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1769_strings.cpp](1769_strings.cpp) | G++ 13.2 x64 | strings | O(Dn+M) | AC | 0.015 s | 612 KB | 11308926 |
| [1769_strings.go](1769_strings.go) | Go 1.14 x64 | strings | O(Dn+M) | AC | 0.031 s | 2740 KB | 11289655 |
| [1769_strings.java](1769_strings.java) | Java 1.8 | strings | O(Dn+M) | AC | 0.156 s | 2124 KB | 11308927 |
| [1769_strings.py](1769_strings.py) | Python 3.12 x64 | strings | O(D^2*n+D*A) | AC | 0.312 s | 23740 KB | 11308928 |
| [1769_strings.rs](1769_strings.rs) | Rust 1.75 x64 | strings | O(Dn+M) | AC | 0.031 s | 1472 KB | 11289658 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1769_strings_optimized.java](1769_strings_optimized.java) | Java 1.8 | strings | O(Dn+10^D) | AC | 0.109 s | 588 KB | 11326952 |
| [1769_strings_optimized.py](1769_strings_optimized.py) | Python 3.12 x64 | strings | O(Dn+10^D) | AC | 0.250 s | 1452 KB | 11308079 |
| [1769_strings_optimized.rs](1769_strings_optimized.rs) | Rust 1.75 x64 | strings | O(Dn+10^D) | AC | 0.031 s | 468 KB | 11308085 |
