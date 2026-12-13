# 1785. Nombrar ejércitos según su número de monstruos

[Timus 1785](https://acm.timus.ru/problem.aspx?space=1&num=1785) · dificultad 16 · implementation

Problema original del folclore, del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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

Se conservan intactas las cinco fuentes docentes. C++ optimizado mantiene la tabla de nueve entradas y sustituye iostream por scanf/puts. Java mantiene la tabla pero analiza bytes de System.in en vez de Scanner.

Go usa condiciones switch descendentes en vez de arreglos paralelos. Analiza un entero mediante os.Stdin.Read y escribe palabra y salto de línea mediante os.Stdout.Write, atendiendo escrituras parciales antes de reutilizar el búfer. Ambos búferes fijos tienen 4096 bytes.

Python usa las mismas condiciones descendentes, vacía stdout y llama os._exit(0), evitando la finalización normal del intérprete. La clasificación sigue siendo O(1), las nueve palabras no cambian y no se garantiza una mejora temporal portable. El único archivo optimizado existente queda intacto.

En la pareja de Python de las tablas, la entrega optimizada registra menos tiempo, pero más memoria que la básica. Son observaciones de dos ejecuciones reales: no demuestran que los cambios de entrada/salida o terminación causaran esas diferencias ni garantizan una aceleración reproducible.

## Notas por lenguaje

Todas las implementaciones clasifican el número en los mismos nueve intervalos. En Rust una implementación legible sirve tanto de base como de versión rápida, sin duplicar archivos. Las demás versiones optimizadas cambian la lectura del número o la escritura de la palabra fija.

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
