# 1126. El máximo de cada ventana de M lecturas consecutivas

[Timus 1126](https://acm.timus.ru/problem.aspx?space=1&num=1126) · dificultad 92 · two_pointers

Problema original de Alexander Mironenko, del sexto concurso universitario de programación de la Universidad Estatal de los Urales, 21 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados un ancho de ventana `M` (`2 ≤ M ≤ 14000`) y `N` lecturas
(`M ≤ N ≤ 25000`, cada una de 0 a 100000) terminadas en `-1`, imprime el
máximo de las lecturas `1..M`, luego de `2..M+1`, y así hasta la última
ventana completa.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero M. Cada línea siguiente contiene una
lectura entera de 0 a 100000. El -1 final termina la entrada y no forma
parte de las N lecturas.

## Salida

Los `N − M + 1` máximos de las ventanas, uno por línea.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
3
9
1
7
5
5
2
8
0
-1
```

Salida:

```
9
9
7
7
8
8
```

## Solución

Se mantiene una cola doble de índices cuyos valores decrecen del frente
al final. Una lectura nueva quita primero del final todo índice cuyo
valor no sea mayor que el suyo, porque ya no puede aumentar el máximo mientras la
nueva esté en la ventana; luego entra por el final. El frente sale cuando
queda fuera de la ventana. El frente de la cola es siempre el máximo de
la ventana actual. Cada índice entra y sale a lo sumo una vez, así que el recorrido
entero es `O(N)`; recalcular cada ventana costaría `O(N·M)`, hasta unos 156
millones de pasos.

Todas las bases retienen N lecturas. La cola viva tiene O(M) entradas,
pero Go/Java reservan arreglos O(N) con cabeza móvil; el prefijo vencido
no reduce capacidad a O(M). C++/Java/Python/Rust acumulan P bytes o
respuestas y formato; Go emite por flujo. Python primero construye la lista de enteros con tokens temporales; estos se liberan antes de asignar el slice values, en dos fases separadas de espacio lineal; Rust conserva String de I bytes.
Total O(N+I+P) donde corresponda. C++/Java/Rust optimizados por flujo
y Python compacto usan O(M) cola y búferes acotados. Go optimizado
aún guarda todas las lecturas y cola de capacidad N: O(N).

Detalles a tener en cuenta:

- las lecturas terminan en `-1`, no se da su número;
- de varias lecturas iguales pueden quitarse del final todas salvo la más
  nueva, que sale la última de la ventana;
- con `M = N` hay una sola ventana.

Las pruebas locales comparan tokens y usan la deque C++ de referencia
para los casos generados. Los máximos directos de cada ventana ofrecen
un oráculo sencillo aparte para ejemplos pequeños; así se comprobó el actual.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

versión optimizada en Python. Mantiene la deque monótona, codificando cada entrada como (value<<15)|index: con N<=25000 bastan 15 bits de índice. El orden entero compara primero valor y luego edad; una lectura igual más reciente sustituye a la antigua. Elimina la cabeza caducada y las colas dominadas, y obtiene el máximo con >>15. Cada entrada se inserta una vez y se elimina como máximo una vez: O(N) amortizado y O(M) entradas. El lector de 4096 bytes conserva tokens parciales y escribe lotes de 512 respuestas. Las escrituras directas y os._exit(0) dentro de main evitan la limpieza normal. La base didáctica conserva una deque de índices de su lista de lecturas.

C++ y Java optimizados procesan cada lectura inmediatamente y conservan solo O(M) elementos de deque, sin guardar todas las lecturas. C++ usa getchar; Java analiza bytes, mantiene la deque en un anillo de M celdas y escribe mediante un búfer acotado.

Rust usa un lector de 4 KB y salida acotada sin retener todo el texto de entrada y salida. Mantiene O(M) elementos de deque; la base legible guarda las lecturas y la salida formateada.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go sustituye
fmt.Fscan por recargas de bytes y conversión decimal propias. Ambos Go
ya leen la entrada cruda incrementalmente con un lector con búfer; ambos
guardan todas las lecturas decodificadas en values y reservan hasta N
índices de cola. El analizador optimizado añade un arreglo recargable de
8192 bytes y una capacidad de token interna de 128 bytes con nombre,
conservando lecturas parciales y el tratamiento del fin de archivo.

Ambos usan el mismo escritor con búfer y la conversión strconv.Itoa.
El algoritmo de deque y O(N) almacenamiento de lecturas/cola no cambian;
este cambio de analizador no vuelve incremental el algoritmo de ventanas.

La revisión Go optimizada solo nombra la capacidad intacta de token
inline de 128 bytes. Memoria de ventanas, valores del parser, base y
comentarios sustantivos no cambian.

## Notas por lenguaje

- En las soluciones simples, Go y Java guardan la cola en un arreglo con
  un frente que avanza; C++, Rust y Python usan las colas dobles de su
  biblioteca.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1126_two_pointers.cpp](1126_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(N) | AC | 0.015 s | 776 KB | 11279323 |
| [1126_two_pointers.go](1126_two_pointers.go) | Go 1.14 x64 | two_pointers | O(N) | AC | 0.062 s | 2896 KB | 11279328 |
| [1126_two_pointers.java](1126_two_pointers.java) | Java 1.8 | two_pointers | O(N) | AC | 0.156 s | 2332 KB | 11279331 |
| [1126_two_pointers.py](1126_two_pointers.py) | Python 3.12 x64 | two_pointers | O(N) | AC | 0.14 s | 3448 KB | 11279329 |
| [1126_two_pointers.rs](1126_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(N) | AC | 0.046 s | 1192 KB | 11279332 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1126_two_pointers_optimized.cpp](1126_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(N) | AC | 0.015 s | 224 KB | 11303561 |
| [1126_two_pointers_optimized.java](1126_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(N) | AC | 0.125 s | 588 KB | 11336063 |
| [1126_two_pointers_optimized.py](1126_two_pointers_optimized.py) | Python 3.12 x64 | two_pointers | O(N) amortized; O(M) deque + bounded buffers | AC | 0.093 s | 1380 KB | 11335948 |
| [1126_two_pointers_optimized.rs](1126_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(N) | AC | 0.031 s | 332 KB | 11303711 |
| [1126_two_pointers_parsing_implementation_optimized.go](1126_two_pointers_parsing_implementation_optimized.go) | Go 1.14 x64 | two_pointers, parsing, implementation | O(N) | AC | 0.031 s | 2356 KB | 11330993 |
