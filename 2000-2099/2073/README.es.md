# 2073. Una tabla resumen de registros de concursos

[Timus 2073](https://acm.timus.ru/problem.aspx?space=1&num=2073) · dificultad 242 · implementation

Problema original de Kirill Borozdin, preparado por Kirill Borozdin y Alexey Danilyuk, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan 1 ≤ n ≤ 100 registros de concursos: un nombre de 1 a 30 letras,
dígitos y espacios, una fecha DD.MM.YY, el número de problemas 1 ≤ p ≤ 13 y
de envíos 0 ≤ s ≤ 100, y después s envíos, cada uno una letra de problema y
un veredicto. Imprimir una tabla dibujada con `+`, `-` y `|`: una fila
de encabezado y una fila por concurso con el nombre rellenado hasta 30
caracteres, la fecha (8 caracteres) y 13 marcas, una por letra A … M.
Una marca es `o` si el problema se aceptó al menos una vez, `x` si se
envió pero nunca se aceptó, `.` si estaba en el concurso pero no se
envió, y un espacio si el concurso no tenía ese problema. Los límites
son 1 segundo y 64 MB.

## Entrada

Leer 1<=n<=100. Cada concurso: nombre de 1–30 letras latinas ASCII, dígitos y espacios, SIN espacio inicial/final; fecha DD.MM.YY VÁLIDA,00..99 significa 2000..2099; después 1<=p<=13,0<=s<=100 y exactamente s envíos. Un envío es letra, un espacio y veredicto; letras entre las PRIMERAS p mayúsculas inglesas. Veredictos: `Accepted`, `Wrong Answer`, `Runtime Error`, `Time Limit Exceeded`, `Memory Limit Exceeded`, `Compilation Error`.

## Salida

Concursos en ORDEN DE ENTRADA y fechas exactamente como se recibieron. Anchuras 30,8,13, nombre con relleno derecho. Encabezados exactos Contest name, Date y ABCDEFGHIJKLM. Bordes antes/después del encabezado y después de cada concurso, como en el ejemplo propio.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
Byte Cafe 9
04.03.26
3 5
A Wrong Answer
B Accepted
A Accepted
B Runtime Error
C Compilation Error
Practice Lab
17.08.25
5 3
E Time Limit Exceeded
C Memory Limit Exceeded
E Wrong Answer
```

Salida:

```
+------------------------------+--------+-------------+
|Contest name                  |Date    |ABCDEFGHIJKLM|
+------------------------------+--------+-------------+
|Byte Cafe 9                   |04.03.26|oox          |
+------------------------------+--------+-------------+
|Practice Lab                  |17.08.25|..x.x        |
+------------------------------+--------+-------------+
```

## Solución

Cada concurso empieza con p puntos seguidos de 13 − p espacios. Un envío
pone `o` en su marca si el veredicto es `Accepted`; cualquier otro pone
`x` salvo que la marca ya sea `o`. Después se imprimen las filas con el
nombre rellenado con espacios hasta 30 caracteres. La complejidad temporal es
O(input).

Leer nombres por líneas completas: espacios internos significativos, extremos prohibidos por la garantía. No recortar las 13 marcas generadas: espacios antes del borde derecho son contenido interno. En el ejemplo propio primera fila oox más diez espacios, segunda ..x.x más ocho. A y B siguen aceptados pese a otros fallos; reiniciar marcas para cada concurso.

I,W son bytes de entrada/salida y L la línea de texto más larga. Todo tarda O(I+W). C++ y Go base YA procesan concursos en flujo, espacio O(L). Java base lee en flujo pero retiene toda la salida, O(W+L). Python y Rust base retienen entrada y salida, O(I+W). Las cuatro variantes optimizadas usan O(L) datos del concurso actual, constante con campos acotados, sin crecer con todos los registros.

## Soluciones optimizadas

Las diferencias dependen del lenguaje. C++ optimizado cambia cadenas iostream ya en flujo por campos fgets acotados y filas/bordes ASCII fijos; la base no retenía toda la entrada. Java cambia StringBuilder acumulado por análisis de bytes y emisión de filas con buffers. Python cambia listas completas de entrada/salida por readline/write binarios y 13 bytes de marcas. Rust usa líneas BufRead, nombres/fechas propios acotados,13 bytes de marcas y escritura formateada BufWriter en lugar de String completos; NO usa la fila ASCII fija C++/Java. Solo Accepted empieza por A entre veredictos válidos. Números se analizan aparte de buffers textuales de 64 bytes. Nombre máximo 30 bytes, fecha 8 y envío 23; incluso CRLF y cero final C caben en 64. Cada línea de salida tiene 55 caracteres ASCII más LF: W=56*(3+2*n)<=11368. Preservar fechas, espacios internos y rellenos.

## Notas por lenguaje

La versión básica de Go emite cada fila al leerla. Solo Accepted empieza por A, por lo que la versión optimizada de Python distingue los veredictos por su primer byte.

Las cuatro versiones optimizadas usaron menos memoria que sus respectivas versiones básicas. Los tiempos registrados coinciden en Java, Python y Rust. Los dos tiempos mostrados para C++ difieren, pero ambos se comparan con el mínimo de 0,015 segundos del archivo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2073_implementation.cpp](2073_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+W) time; O(L) space | AC | 0.001 s | 356 KB | 11309231 |
| [2073_implementation.go](2073_implementation.go) | Go 1.14 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 1832 KB | 11294474 |
| [2073_implementation.java](2073_implementation.java) | Java 1.8 | implementation | O(I+W) time; O(W+L) space | AC | 0.093 s | 2224 KB | 11309232 |
| [2073_implementation.py](2073_implementation.py) | Python 3.12 x64 | implementation | O(I+W) time; O(I+W) space | AC | 0.062 s | 1196 KB | 11309233 |
| [2073_implementation.rs](2073_implementation.rs) | Rust 1.75 x64 | implementation | O(I+W) time; O(I+W) space | AC | 0.015 s | 732 KB | 11309234 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2073_implementation_optimized.cpp](2073_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 112 KB | 11308727 |
| [2073_implementation_optimized.java](2073_implementation_optimized.java) | Java 1.8 | implementation | O(I+W) time; O(L) space | AC | 0.093 s | 440 KB | 11308732 |
| [2073_implementation_optimized.py](2073_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I+W) time; O(L) space | AC | 0.062 s | 496 KB | 11341953 |
| [2073_implementation_optimized.rs](2073_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 224 KB | 11308736 |
