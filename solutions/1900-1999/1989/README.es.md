# 1989. Palíndromos con reemplazos de letras

[Timus 1989](https://acm.timus.ru/problem.aspx?space=1&num=1989) · dificultad 338 · strings, fenwick, hashing

Problema original de Mikhail Rubinchik, del Campeonato Abierto de la UrFU 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Mantenga una palabra de `n` letras inglesas minúsculas. Cada operación
cambia una letra o pregunta si una subcadena inclusiva se lee igual en
ambos sentidos. Hay `m` operaciones, `5≤n,m≤100000`, con posiciones
numeradas desde 1. Límite de tiempo: 0.5 segundos; memoria: 64 MB.

## Entrada

La primera línea contiene la palabra y la segunda contiene m. Cada una de las m líneas siguientes contiene una operación. `change i a` asigna
la letra latina minúscula `a` a la posición `i`, con `1≤i≤n`. `palindrome? l r` consulta
el intervalo inclusivo `l..r`, con `1≤l≤r≤n`. Se permite asignar la
letra que ya estaba presente.

## Salida

Para cada consulta, en orden, imprima `Yes` si la subcadena es
palíndroma, y `No` en caso contrario. Los reemplazos no producen salida.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

Entrada:

```
abccax
14
palindrome? 1 6
palindrome? 2 5
change 6 a
change 5 b
palindrome? 1 6
palindrome? 2 5
change 3 z
palindrome? 2 5
change 4 z
palindrome? 1 6
palindrome? 3 4
palindrome? 6 6
change 6 a
palindrome? 1 6
```

Salida:

```
No
No
Yes
Yes
No
Yes
Yes
Yes
Yes
```

En el ejemplo propio, abccax y su interior bcca no son palíndromos. Cambiar las posiciones 6 y 5 por a y b produce abccba; tanto la palabra como bccb son palíndromos. Cambiar la posición 3 por z rompe el interior, y cambiar después la 4 por z restaura abzzba. Su centro zz y la última letra aislada son palíndromos. Asignar otra vez a a la posición 6 no cambia nada, por lo que la consulta final de toda la palabra sigue dando Yes.

## Solución

### Búferes reflejados exactos: C++, Go, Python, Rust

Guarde la palabra `s` y su reverso `t`, manteniendo `t[n−1−i]=s[i]`.
Cada reemplazo escribe en las dos posiciones correspondientes. Convierta
la consulta al intervalo semiabierto `[l,r)` con índices desde cero. Su
reverso es exactamente `t[n−r:n−l]`, que se compara con `s[l:r]`.

La construcción inicial cumple el invariante y cada escritura doble lo
conserva, incluso si la letra no cambia. Para todo desplazamiento `j`,
`t[n−r+j]=s[r−1−j]`. Así, los intervalos son iguales exactamente cuando
todas las parejas reflejadas de la subcadena coinciden. Esto demuestra
cada respuesta sin colisiones. Los intervalos unitarios y los extremos
no necesitan casos especiales.

Sea `L` la suma de las longitudes consultadas. La inicialización cuesta
`O(n)`, un reemplazo `O(1)` y una consulta a lo sumo su longitud. El
total es `O(n+m+L)`, con peor caso `O(nm)`, no logarítmico. Las
comparaciones contiguas usan `memcmp` en C++, `bytes.Equal` en Go,
igualdad de cortes en Rust y `bytearray.startswith` con un `memoryview`
del reverso en CPython. Se ejecutan en código nativo. La vista de Python
observa las modificaciones puntuales; las consultas no copian los
caracteres ni redimensionan los búferes.

La comparación real solo necesita `h=floor((r−l)/2)` caracteres:
`s[l:l+h]` frente a `t[n−r:n−r+h]`. Así se verifica cada pareja una vez;
el carácter central de una longitud impar coincide consigo mismo. Para
un solo carácter ambos rangos son vacíos y el resultado es verdadero.

### Filtrado con árboles de Fenwick y verificación exacta en Java

Sean B = 131 y p = 1000000007. Dos árboles de Fenwick almacenan el código ASCII de la posición i ponderado por Bⁱ y Bⁿ⁻¹⁻ⁱ módulo p. Se construyen en tiempo lineal sumando cada nodo a su padre. Cada cambio modifica ambos pesos en una posición. Para el intervalo semiabierto [l,r), se multiplica la suma directa por Bⁿ⁻ʳ y la inversa por Bˡ. En un palíndromo los residuos coinciden porque las letras reflejadas reciben los mismos exponentes. Una diferencia descarta el palíndromo. Si coinciden, Java comprueba los pares de caracteres, lo que evita falsos positivos.

Java y Python optimizado mantienen frecuencias y guardan un intervalo verificado como palíndromo. Cada cambio afecta como máximo a un par reflejado de ese intervalo, por lo que se actualiza exactamente el número de discrepancias. Esto resuelve consultas repetidas. Si el contador es cero, todo subintervalo con el mismo centro también es palíndromo. Una palabra uniforme no requiere recorrido. Sea V la suma de ⌊(r−l)/2⌋ para todos los intervalos enviados a verificación exacta tras coincidir las sumas. Contar la mitad completa aun si hay una discrepancia temprana cubre ambas copias de segmentos de Python y la comparación. Ambas versiones tardan O(n + m log n + V), hasta O(n + mn) en el peor caso. Java usa O(n+m) espacio contando las respuestas.

## Soluciones optimizadas

C++ y Rust mantienen valores polinómicos directos e inversos de bloques de 64 caracteres en un árbol de segmentos. Valores distintos descartan un palíndromo. La igualdad aún exige una comparación exacta o un resultado ya probado para datos sin cambios. Tras suficientes barridos sin cambios se usan radios de Manacher. Cambiar una letra invalida los radios estáticos y las pruebas ligadas a la versión anterior. Rust reutiliza una prueba para el mismo centro y la misma versión. Un palíndromo sigue siéndolo al quitar pares de extremos y una discrepancia persiste al ampliar el intervalo. En C++ un bit marca cada par de vecinos distintos. Otros dos niveles marcan las palabras no nulas del nivel inferior para saltar grupos vacíos al buscar el siguiente límite. C++ también actualiza el número de diferencias en un intervalo y vuelve a comprobar las posiciones guardadas con las letras actuales. El peor tiempo sigue siendo O(n + mn).

La versión PyPy usa el mismo filtro de Fenwick y actualiza una copia inversa de los bytes para comparar exactamente las mitades mediante cortes. Analiza las órdenes directamente a partir de I bytes de entrada y agrupa las respuestas. Usa O(n+I) espacio contando los cortes temporales.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Python 3.12 x64 → PyPy 3.10 x64** — menos tiempo, más memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

Los códigos de las letras son valores ASCII. En una consulta, Java normaliza la diferencia de prefijos módulo p antes de multiplicarla por la potencia de alineación. Al cambiar una letra, multiplica primero la diferencia con signo de los códigos por la potencia en long y después normaliza el resto. Ambos productos tienen valor absoluto inferior a p² < 1,01·10¹⁸. Cada nodo de Fenwick es menor que p, de modo que la suma de dos nodos cabe en int. Un prefijo acumula hasta 17 nodos en long. No se necesitan inversos modulares. Java usa un búfer de entrada de bytes. El código Go es compatible con 1.14.

Las versiones directas guardan O(n) datos de la palabra y hasta O(m) respuestas. Go y Rust básico conservan también I bytes de entrada, para O(n+m+I) espacio. Rust optimizado procesa órdenes en bloques de 4096 bytes y usa O(n+m) espacio. La versión directa de Python usa CPython 3.12. Repetir comparaciones largas puede costar tiempo cuadrático. Los radios estáticos de Manacher caducan tras una edición y reconstruirlos tras cada cambio también puede costar tiempo cuadrático.

Trampa al generar pruebas: los casos del generador 26–29
(`generated_exhaustive5` a `generated_exhaustive8`) solo usan tamaños
`5..8`. El modo binario `exhaustiveN` produce
`m=N·2^N·(1+N(N+1)/2)` operaciones. Por tanto, `exhaustive4` viola `n≥5`,
y `exhaustive9` produce 211968 operaciones, superando `m≤100000`.
El generador rechaza tamaños fuera de `5..8` antes de construir la secuencia.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1989_strings.cpp](1989_strings.cpp) | G++ 13.2 x64 | strings | O(n+m+L) | AC | 0.375 s | 1560 KB | 11292373 |
| [1989_strings.go](1989_strings.go) | Go 1.14 x64 | strings | O(n+m+L) | AC | 0.265 s | 10216 KB | 11292374 |
| [1989_strings.java](1989_strings.java) | Java 1.8 | strings | O(n + m log n + V) | AC | 0.125 s | 6324 KB | 11344297 |
| [1989_strings.py](1989_strings.py) | Python 3.12 x64 | strings | O(n+m+L) | AC | 0.500 s | 9896 KB | 11292375 |
| [1989_strings.rs](1989_strings.rs) | Rust 1.75 x64 | strings | O(n+m+L) | AC | 0.281 s | 5200 KB | 11292377 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1989_hashing_strings_optimized.cpp](1989_hashing_strings_optimized.cpp) | G++ 13.2 x64 | hashing, strings | O(N+MN) conservative worst case; O(N) storage | AC | 0.031 s | 512 KB | 11344252 |
| [1989_fenwick_optimized.py](1989_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(n + m log n + V) | AC | 0.250 s | 10368 KB | 11344300 |
| [1989_hashing_strings_optimized.rs](1989_hashing_strings_optimized.rs) | Rust 1.75 x64 | hashing, strings | O(nm) worst-case time; O(n+m) space | AC | 0.062 s | 1312 KB | 11344254 |
