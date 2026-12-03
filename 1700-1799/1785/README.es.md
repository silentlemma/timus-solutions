# 1785. Nombrar ejércitos según su número de monstruos

[Timus 1785](https://acm.timus.ru/problem.aspx?space=1&num=1785) · dificultad 16 · implementation

Problema original del folclore, del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales verificados.** Estos archivos revisados tienen Accepted propios con fuentes cotejadas: `1785_implementation.cpp` — #11334960, 0.015 s / 364 KB; `1785_implementation.go` — #11334925, 0.031 s / 1088 KB; `1785_implementation.java` — #11334959, 0.125 s / 1576 KB; `1785_implementation.py` — #11334933, 0.093 s / 432 KB; `1785_implementation.rs` — #11334958, 0.031 s / 216 KB; `1785_implementation_optimized.go` — #11334926, 0.031 s / 840 KB. Las tablas toman tiempo y memoria de una sola entrega indicada. Las comparaciones y posiciones marcadas como históricas se refieren a entregas anteriores y no sustituyen las tablas actuales. Se conservan las versiones básicas legibles.

**Comprobación de ranking actual con tablas guardadas.** Familias cubiertas: cpp, go, java, python, rust. Por debajo de 1024 KB se omite memoria; desde 1024 KB se comprueban ambas métricas. Se conservan las bases didácticas aunque sean lentas si otro archivo cubre el lenguaje.

## Tarea

Un juego nombra el tamaño de un ejército con una palabra en lugar de un
número: 1–4 es "few", 5–9 "several", 10–19 "pack", 20–49 "lots", 50–99
"horde", 100–249 "throng", 250–499 "swarm", 500–999 "zounds", y 1000 o
más "legion". Imprimir la palabra para un número dado de monstruos.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

n (1 ≤ n ≤ 2000).

## Salida

La palabra para n.

## Evaluación

Imprimir exactamente una palabra en minúsculas de los nueve nombres. Las pruebas comparan tokens exactamente e ignoran los espacios alrededor; importan la escritura y las mayúsculas, y se rechazan tokens extra o ausentes. La respuesta es única, sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
249
```

Salida:

```
throng
```

### Ejemplo 2

Entrada:

```
500
```

Salida:

```
zounds
```

## Solución

Guardar los nueve límites inferiores en orden descendente: 1000, 500, 250, 100, 50, 20, 10, 5, 1. Omitir los mayores que n; el primero restante es el límite del único intervalo que contiene n, y su palabra es la respuesta. Como n≥1, el último límite siempre coincide y el índice queda en 0..8.

Se omiten como máximo ocho límites y se elige una palabra: O(1) tiempo y O(1) estado algorítmico para nueve intervalos fijos. Python y Rust leen toda la entrada física, añadiendo O(I) espacio para longitud I; Python optimizado también lee toda la entrada. Go optimizado usa dos búferes fijos de 4096 bytes. Son diferencias de entrada, no un nuevo algoritmo de clasificación.

Ejemplos propios: 249 es el último throng y 500 el primer zounds. Cada límite inferior pertenece a la categoría mayor: 5 es several, 250 es swarm y 1000 es legion. Todo n entre 1000 y 2000 es legion. Una enumeración independiente de intervalos ascendentes verifica los 2000 valores legales en la función docente real de Python y el programa optimizado intacto, interceptando entrada, salida y terminación; los MAIN y analizadores nativos se prueban aparte. Los casos cubren ambos lados de las ocho transiciones y ambos extremos del dominio.

## Soluciones optimizadas

**Mediciones históricas.** Se conservan intactas las cinco fuentes docentes. C++ optimizado mantiene la tabla de nueve entradas y sustituye iostream por scanf/puts: Accepted #11303636, 0.015 s / 116 KB, frente a #11303506, 0.015 s / 376 KB. Java mantiene la tabla pero analiza bytes de System.in en vez de Scanner: #11303777, 0.093 s / 340 KB, frente a #11303507, 0.125 s / 1600 KB.

**Mediciones históricas.** Go usa condiciones switch descendentes en vez de arreglos paralelos. Analiza un entero mediante os.Stdin.Read y escribe palabra y salto de línea mediante os.Stdout.Write, atendiendo escrituras parciales antes de reutilizar el búfer. Ambos búferes fijos tienen 4096 bytes. Accepted de fuente exacta #11328304, 0.015 s / 820 KB, frente a base #11289797, 0.031 s / 1080 KB.

**Mediciones históricas.** Python usa las mismas condiciones descendentes, vacía stdout y llama os._exit(0), evitando la finalización normal del intérprete. La clasificación sigue siendo O(1), las nueve palabras no cambian y no se garantiza una mejora temporal portable. El único archivo optimizado existente queda intacto. Accepted seleccionado en CPython 3.12 #11327034, 0.078 s / 704 KB, frente a base #11289798, 0.093 s / 424 KB: más rápido pero más memoria. El Accepted histórico distinto en PyPy 3.10 #11325075, 0.14 s / 196 KB, es más lento pero usa menos memoria que esa base. Mantener separados estos pares: la fila seleccionada es CPython, no el PyPy anterior.

## Notas por lenguaje

Los [criterios actuales](../../RATING_CRITERIA.md) usan los diez primeros O el 15% superior para toda familia, y solo tiempo si nuestra memoria es menor de 1024 KB. Con 1–10 envíos ajenos del compilador exacto se usa la referencia escasa prevista y el mayor límite entre tolerancia relativa y un tick mostrado. Se excluyen tiempos ajenos inferiores a 0.015 s. No hay meta independiente de primer puesto, asterisco conservado ni admisión por mejora del 30%.

**Mediciones históricas.** En los grupos guardados C++ tiene 502 rivales y ambas fuentes están en tiempo 1/503. Go tiene 20: optimizado 1/21 pasa; la base docente falla memoria 20/21 y no debe cubrir la versión rápida. Java tiene 1297: optimizado 14/1298 pasa el 15%, la base falla ambas métricas. Python tiene 581 rivales de entonces de la familia (523 CPython, 58 PyPy): CPython seleccionado 18/582 pasa el 15%, base 248/582 no. Son puestos de familia, no 581 rivales del CPython exacto. Con 704 KB se ignora memoria 494/582 del Python optimizado; no corresponde asterisco. Los puestos históricos PyPy 566/582 en tiempo y 2/582 en memoria solo describen aquella ejecución.

Rust tiene cuatro rivales exactos. La tercera referencia #11188401 mide 0.015 s / 456 KB y permite un límite efectivo de 0.031 s con el tick adicional. La única fuente Rust, #11334958 con 0.031 s / 216 KB, pasa solo tiempo y cubre tanto la versión legible como la rápida; no necesita duplicado optimizado. Los grupos son observaciones en caché, no puestos en vivo ni cambios de métricas Accepted.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1785_implementation.cpp](1785_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 364 KB | 11334960 |
| [1785_implementation.go](1785_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1088 KB | 11334925 |
| [1785_implementation.java](1785_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.125 s | 1576 KB | 11334959 |
| [1785_implementation.py](1785_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.093 s | 432 KB | 11334933 |
| [1785_implementation.rs](1785_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 216 KB | 11334958 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1785_implementation_optimized.cpp](1785_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 116 KB | 11303636 |
| [1785_implementation_optimized.java](1785_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.093 s | 340 KB | 11303777 |
| [1785_implementation_optimized.go](1785_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 840 KB | 11334926 |
| [1785_implementation_optimized.py](1785_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 704 KB | 11327034 |
