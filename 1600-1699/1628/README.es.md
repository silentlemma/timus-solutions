# 1628. Contar segmentos blancos maximales en filas y columnas

[Timus 1628](https://acm.timus.ru/problem.aspx?space=1&num=1628) · dificultad 164 · implementation

Problema original de Alexander Ipatov, del XIII Campeonato Abierto de Programación por Equipos de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una cuadrícula m por n tiene k celdas negras distintas; las demás son blancas. Cuenta los segmentos blancos maximales por inclusión de forma 1 por l o l por 1, con l entero positivo. La maximalidad considera ambas orientaciones: una celda aislada cuenta una vez y una celda extensible en cualquier dirección no es maximal. Los segmentos maximales pueden intersectarse.

Tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

La primera línea contiene enteros m,n,k, con 1≤m,n≤30000 y 0≤k≤60000. Cada una de las siguientes k líneas da las coordenadas enteras (x,y) de una celda negra, con 1≤x≤m y 1≤y≤n. No se repite ninguna celda; x es la fila e y la columna.

## Salida

El número de rachas blancas.

## Comprobación

El modo `judging: tokens` compara como cadenas los tokens separados por blancos. Imprime un entero decimal: el número de segmentos blancos maximales. Se ignoran blancos iniciales/finales; se rechazan otro valor, tokens extra o ausentes y otra escritura como ceros iniciales. Una celda aislada cuenta una vez solo si ningún vecino blanco la extiende en ninguna dirección. No hay testigo alternativo ni tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 4 3
1 2
2 4
3 1
```

Salida:

```
6
```

### Ejemplo 2

Entrada:

```
1 7 2
1 2
1 6
```

Salida:

```
3
```

## Solución

Las celdas negras dividen filas y columnas en tramos blancos maximales. Un tramo de longitud al menos dos ya es maximal: un segmento vertical no puede contener dos columnas distintas, ni viceversa. Una celda única solo cuenta si tampoco puede extenderse en la otra orientación. Cuenta tramos horizontales de longitud al menos dos y celdas únicas cerradas verticalmente por negro o borde; suma después solo tramos verticales de longitud al menos dos. Cada segmento maximal se cuenta una vez, incluso en cuadrículas unidimensionales.

El método agrupado legible guarda coordenadas negras por fila/columna, ordena grupos y recorre huecos entre coordenadas y bordes. C++ consulta vecinos en conjunto ordenado; las demás bases usan conjuntos hash. Las ordenaciones por comparaciones con garantía de peor caso ordenan todos los grupos en O(k log(k+1)); para primitivas Java 8 es solo una cota típica; pertenencia ordenada añade O((m+k) log(k+1)), mientras hash supone coste esperado/amortizado. Contenedores y coordenadas ocupan O(m+n+k), sin cuadrícula O(mn).

El método ordenado alternativo empaqueta claves de fila x(n+2)+y y columna y(m+2)+x, ordena dos arreglos planos y escanea dimensiones. Búsqueda binaria en filas comprueba vecinos de celdas únicas sin hash. Las claves preservan orden y quedan bajo 901 millones incluso para vecinos de borde calculados, cabiendo en 32 bits con signo. Espacio total O(k+1) con búferes acotados; ordenación garantizada daO(m+n+(m+k) log(k+1)), con salvedad Java abajo. Hash de claves de fila da trabajo esperado O(m+n+k log(k+1)) y espacio O(k+1).

Hay como máximo m+k huecos horizontales y n+k verticales, luego respuesta≤m+n+2k≤180000, segura en 32 bits con signo. Con k=0 y ambas dimensiones mayores que uno vale m+n; una cuadrícula blanca unidimensional no vacía aporta un segmento. No hay respuestas pregeneradas.

## Soluciones optimizadas

C++, Go y Rust conservan recorridos planos ordenados, lectura recargable de cuatro KiB y búsqueda binaria. C++/Go mejoran ambas métricas frente a sus bases agrupadas; Rust tiene igual tiempo mostrado y menor memoria. Java ordenado y CPython bisect usan menos memoria pero más tiempo que sus bases respectivas. Permanecen como alternativas básicas explícitas porque pertenencia ordenada ofrece un contraste determinista útil frente a hash, sin afirmar papel optimizado.

La única fila Python optimizada usa PyPy y conjunto de claves de fila con ambos recorridos ordenados. Es más rápida que ambos CPython registrados; su memoria es menor que CPython agrupado pero mayor que CPython ordenado. También cambia intérprete, por lo que no aísla hash frente a búsqueda binaria. Todos los cuerpos y pares se conservan, incluidos tres cambios puros de nombre. Nombres y métricas exactos figuran solo en tablas.

## Notas de lenguaje

Las cinco familias tienen cobertura con fuentes aptas según los [criterios compartidos](../../RATING_CRITERIA.md). Java legible ya cubre su familia sin copia optimizada. Solo se ignora memoria estrictamente bajo 1024 KB; en otro caso se evalúan ambas. Cada algoritmo útil mantiene su papel honesto.

Sea I el tamaño físico de entrada. El tiempo completo añade O(I) al trabajo anterior. Python/Rust agrupados conservan toda la entrada, añadiendo O(I) al espacio O(m+n+k); defaultdict Python crea listas vacías para filas/columnas sin bloques. Java retiene contadores, coordenadas, objetos Long para las claves y arreglos por fila/columna. Las variantes planas guardan O(k) claves, búferes fijos y estado de bucles. PyPy hash se comprueba además en PyPy 3.10, sin inferirlo de CPython.

La [documentación Arrays.sort de Java 8](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html) describe quicksort primitivo de doble pivote y rendimiento en muchos conjuntos, no garantía incondicional del peor caso. Las cotas Java de tabla son típicas; una cota conservadora tanto para Java agrupado como ordenado sustituye ordenar por O(k²), dando O(I+m+n+k²+(m+k)log(k+1)). Las cotas hash esperadas suponen colisiones ordinarias.

`tests/test_maximal.py` enumera independientemente segmentos blancos y elimina subconjuntos propios, cotejando Python básico real para toda máscara negra en dimensiones 1..3 por 1..3. Referencias pequeñas guardadas usan esa definición; casos grandes todo blanco/negro usan fórmulas directas. Todos los programas ejecutan los conjuntos completos guardados/generados con sus versiones de compilador e intérprete.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation.cpp](1628_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(m+n+k) space | AC | 0.109 s | 6528 KB | 11288406 |
| [1628_implementation.go](1628_implementation.go) | Go 1.14 x64 | implementation | Expected O(I+m+n+k log(k+1)) time; O(m+n+k) space | AC | 0.125 s | 13204 KB | 11288407 |
| [1628_implementation.java](1628_implementation.java) | Java 1.8 | implementation | Typical/expected O(I+m+n+k log(k+1)) time; O(m+n+k) space | AC | 0.109 s | 10240 KB | 11288409 |
| [1628_implementation.py](1628_implementation.py) | Python 3.12 x64 | implementation | Expected O(I+m+n+k log(k+1)) time; O(I+m+n+k) space | AC | 0.218 s | 25760 KB | 11288408 |
| [1628_implementation.rs](1628_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(I+m+n+k log(k+1)) time; O(I+m+n+k) space | AC | 0.031 s | 9440 KB | 11304016 |
| [1628_sorting_implementation.java](1628_sorting_implementation.java) | Java 1.8 | implementation, sorting | Typical O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.125 s | 1364 KB | 11307223 |
| [1628_sorting_implementation.py](1628_sorting_implementation.py) | Python 3.12 x64 | implementation, sorting | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.234 s | 6352 KB | 11307226 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation_optimized.cpp](1628_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.015 s | 604 KB | 11307222 |
| [1628_implementation_optimized.go](1628_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.046 s | 1988 KB | 11307224 |
| [1628_hashing_implementation_optimized.py](1628_hashing_implementation_optimized.py) | PyPy 3.10 x64 | hashing, implementation | Expected O(I+m+n+k log(k+1)) time; O(k+1) space | AC | 0.171 s | 12384 KB | 11326710 |
| [1628_implementation_optimized.rs](1628_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.031 s | 664 KB | 11307225 |

