# 2149. Girar palomas ASCII hasta un patrón ordenado

[Timus 2149](https://acm.timus.ru/problem.aspx?space=1&num=2149) · dificultad 148 · implementation

Problema original de Kirill Borozdin, del Concurso de Programación por Equipos de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n palomas están en fila, con n par, cada una mirando a la izquierda o a
la derecha, dibujadas en ASCII. La fila está ordenada cuando la mitad
izquierda mira hacia un lado y la derecha hacia el otro, o cuando las
palomas en posiciones pares miran hacia un lado y las de posiciones
impares hacia el otro. Hallar el menor número de palomas que hay que
girar. Los límites son 0.5 segundos y 256 MB.

## Entrada

n, 2 ≤ n ≤ 100, y luego tres líneas de 5n − 1 caracteres con las
palomas: `<@..`, `.OO=`, `./\.` para una paloma que mira a la izquierda
y `..@>`, `=OO.`, `./\.` para una que mira a la derecha, separadas por
columnas de puntos.

## Salida

El menor número de giros.

## Evaluación

El manifiesto usa exact: el ejecutor compara cadenas completas después de rstrip() en ambas. Ignora blancos finales; no ignora blancos iniciales, ceros iniciales, tokens adicionales ni otra escritura del número. Imprimir el mínimo único como entero decimal ordinario.

## Ejemplos

### Ejemplo 1

Entrada:

```
10
..@>...@>...@>...@>...@>...@>...@>...@>...@>.<@..
=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO...OO=
./\.../\.../\.../\.../\.../\.../\.../\.../\.../\.
```

Salida:

```
4
```

### Ejemplo 2

Entrada:

```
6
<@.....@>.<@.....@>...@>...@>
.OO=.=OO...OO=.=OO..=OO..=OO.
./\.../\.../\.../\.../\.../\.
```

Salida:

```
1
```

## Solución

Solo hace falta la primera línea: con índices desde cero, la paloma i
mira a la izquierda exactamente cuando el carácter de la posición 5i es
`<`. Se prueban cuatro patrones candidatos, en dos pares de opuestos. Se
cuentan las palomas que difieren de "la mitad izquierda mira a la
izquierda y la derecha a la derecha"; su patrón opuesto difiere justo en
las demás palomas, así que necesita n menos esa cuenta. Lo mismo vale
para "las posiciones pares miran a la izquierda y las impares a la
derecha". La respuesta es el menor de los cuatro números, hallado en
O(n).

Sea I bytes de entrada. Tiempo completo O(I+n), O(n) para el dibujo canónico de cuatro líneas. Contadores de orientación O(1) palabras; almacenamiento de entrada adicional: bases C++/Go/Java/Python conservan fila superior O(n), Rust conserva String completo O(I). Python de conteo conserva bytes y crea row[::10], pico O(n), no constante. C++ optimizado asigna realmente row[500] y row_format[16]: O(MAX_N), MAX_N=100, constante con este límite. Java optimizado usa búfer4096 bytes y arreglo de salida21 bytes, espacio de trabajo O(1) independiente de n. Blancos iniciales arbitrarios afectan bytes leídos, no añaden palomas; la lectura no desaparece.

El primer ejemplo propio tiene diez palomas y mínimo cuatro giros. El segundo tiene seis; una de las últimas dos posiciones rompe un patrón adecuado, mínimo uno. Ambos dibujos se construyeron aquí y se guardan exactamente en pruebas.

## Soluciones optimizadas

C++ usa scanf y una fila fija de 500 bytes en lugar de iostream/string: caben hasta 499 caracteres y NUL. La primera fila determina toda orientación; las otras dos son redundantes para el cálculo, aunque la intermedia también dibuja direcciones. C++ consume ambas inferiores. Java lee los primeros caracteres mediante un búfer de 4096 bytes, avanzando por bloques de cinco columnas; evita Scanner, String de la fila y salida numérica formateada. El búfer puede leer filas inferiores sin drenarlas explícitamente. Ambas variantes mantienen las cuatro distancias de discrepancia.

Las parejas de las tablas muestran igual tiempo y menos memoria en C++, menor tiempo y memoria en Java. La identidad Python es otro algoritmo básico: si L miran a la izquierda, F de ellos están en la primera mitad y E en posiciones pares de índice cero, la respuesta es h−max(|2F−L|,|2E−L|), h=n/2. Cada pareja de costes opuestos se escribe h±(2F−L) o h±(2E−L). El slice con salto elige los primeros caracteres alternos. El PyPy elegido usa menos memoria pero más tiempo que el bucle CPython directo: es una alternativa didáctica, no más rápida; distintos entornos no aíslan una ganancia algorítmica.

## Notas por lenguaje

La auditoría numérica admite C++/Go/CPython/Rust básicos y C++/Java optimizados. Java básico permanece por claridad. El Python básico de conteo requiere corrección, no clasificación rápida; CPython directo cubre esa familia. Se aplican los [criterios compartidos](../../RATING_CRITERIA.md), referencias pequeñas del compilador exacto y solo tiempo con memoria estrictamente menor que 1024 KB. Cada recibo pertenece a sus bytes y entorno.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation.cpp](2149_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 392 KB | 11304075 |
| [2149_implementation.go](2149_implementation.go) | Go 1.14 x64 | implementation | O(I+n) | AC | 0.015 s | 1100 KB | 11295005 |
| [2149_implementation.java](2149_implementation.java) | Java 1.8 | implementation | O(I+n) | AC | 0.125 s | 1576 KB | 11304076 |
| [2149_implementation.py](2149_implementation.py) | Python 3.12 x64 | implementation | O(I+n) | AC | 0.078 s | 412 KB | 11295006 |
| [2149_implementation.rs](2149_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n) | AC | 0.046 s | 240 KB | 11295008 |
| [2149_math.py](2149_math.py) | PyPy 3.10 x64 | math | O(I+n) | AC | 0.125 s | 244 KB | 11323575 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation_optimized.cpp](2149_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 116 KB | 11341076 |
| [2149_implementation_optimized.java](2149_implementation_optimized.java) | Java 1.8 | implementation | O(I+n) | AC | 0.093 s | 360 KB | 11327419 |

