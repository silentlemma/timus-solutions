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

El comparador local exact aplica rstrip() a las salidas completas real y esperada y luego compara exactamente. Los espacios y saltos iniciales o internos siguen siendo significativos; no analiza enteros ni normaliza ceros iniciales.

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

- `2073_implementation_optimized.cpp`: 0.015 s / 112 KB; base `2073_implementation.cpp`: 0.001 s / 356 KB; cambio respecto a la base: tiempo +1400.0%, memoria -68.5%.
- `2073_implementation_optimized.java`: 0.093 s / 440 KB; base `2073_implementation.java`: 0.093 s / 2224 KB; cambio respecto a la base: tiempo -0.0%, memoria -80.2%.
- `2073_implementation_optimized.py`: 0.078 s / 464 KB; base `2073_implementation.py`: 0.062 s / 1196 KB; cambio respecto a la base: tiempo +25.8%, memoria -61.2%.
- `2073_implementation_optimized.rs`: 0.015 s / 224 KB; base `2073_implementation.rs`: 0.015 s / 732 KB; cambio respecto a la base: tiempo -0.0%, memoria -69.4%.

Cambio aritmético de tiempo C++ mostrado 0.001→0.015 s: +1400.0%; tras max(time,0.015), ambos son 0.015 s y el cambio de comparación es 0.0%. Valores inferiores al tick no prueban aceleración ni lentitud algorítmica. Conservar las dos parejas reales y el cambio medido de memoria.

## Notas por lenguaje

Se aplican los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior en todas las métricas requeridas y familias. Bajo 1024 KB solo tiempo; en otro caso ambas. Con 1–10 rivales del compilador exacto se sustituyen puestos por referencia min(3,count), margen 15% y al menos un tick mostrado para tiempo; se toma el mayor límite, no su suma. Se excluyen resultados AJENOS inferiores a 0.015 s antes de contar/elegir compiladores y comparar memoria; solo NUESTRO tiempo se limita inferiormente a 0.015 s. Compiladores actuales primero; sin rivales se registra recurso al mismo lenguaje histórico. Ni primer puesto separado ni mejora 30% son ya admisión.

Los puestos del 1–2 de noviembre de 2026 siguientes son HISTÓRICOS; las barras separan tiempo/memoria o recuentos, no puesto y denominador. Cohortes vacías antiguas y cobertura Java anterior no prueban admisión actual.

- C++: base didáctica preferida `2073_implementation.cpp`; versión que cubre `2073_implementation_optimized.cpp`; puestos tiempo/memoria 1/1, registros de otros autores 32/32.

- Go: base didáctica preferida `2073_implementation.go`; versión que cubre `2073_implementation.go`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

- Java: base didáctica preferida `2073_implementation.java`; versión que cubre `2073_implementation.java`; puestos tiempo/memoria 1/1, registros de otros autores 2/2.

- Python/PyPy: base didáctica preferida `2073_implementation.py`; versión que cubre `2073_implementation_optimized.py`; puestos tiempo/memoria 1/2, registros de otros autores 9/9.

- Rust: base didáctica preferida `2073_implementation.rs`; versión que cubre `2073_implementation.rs`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

C++ base 356 KB y optimizado 112 KB cumplen SOLO TIEMPO 1/33; NUESTRO 0.001 s se limita a 0.015 s para comparar, mientras 148 resultados AJENOS inferiores a 0.015 s se excluyen antes de seleccionar cohorte. UN rival exacto Go 1.14 #10220556 (0.015 s /2424 KB) da límites 0.031 s /2787.60 KB, base 0.015 s /1832 KB cumple AMBAS. Java base 2224 KB tiempo 8/76 y memoria 16/76 falla; optimizado 440 KB SOLO TIEMPO 8/76 cumple. SEIS rivales exactos CPython 3.12 eligen TERCERO #11232041 (0.093 s /456 KB), límites 0.109 s /524.40 KB. Base 0.062 s /1196 KB falla MEMORIA aunque referencia menor a 1 MiB: depende de NUESTRA memoria. Optimizado 0.078 s /464 KB SOLO TIEMPO cumple, límite 0.109 s. Rust tiene CERO rivales exactos 1.75 válidos tras excluir dos resultados ajenos inferiores a 0.015 s y UN histórico 1.58: recurso explícito al mismo lenguaje, puestos ordinarios 1/2. Base 732 KB y optimizado 224 KB cumplen SOLO TIEMPO. No aplicar la sustitución escasa exacta a otra versión. Bases suficientes cubren sin duplicarse; se conservan todas las didácticas y alternativas distintas.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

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
| [2073_implementation_optimized.py](2073_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I+W) time; O(L) space | AC | 0.078 s | 464 KB | 11308735 |
| [2073_implementation_optimized.rs](2073_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 224 KB | 11308736 |
