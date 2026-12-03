# 1638. Distancia entre páginas en una estantería

[Timus 1638](https://acm.timus.ru/problem.aspx?space=1&num=1638) · dificultad 66 · math

Problema original de Alex Samsonov, del XIII Campeonato Abierto de Programación por Equipos de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1638_math_optimized.java` — #11335717, 0.109 s / 372 KB; `1638_math_optimized.py` — #11335711, 0.078 s / 392 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Cien tomos encuadernados están juntos, numerados de izquierda a derecha y con los lomos hacia fuera. Cada uno tiene un bloque de páginas de grosor p y dos tapas de grosor c cada una. Calcula la distancia recta perpendicular a las páginas entre el límite de la primera página del tomo a y el de la última del tomo b; a y b pueden coincidir. Con esta orientación, la primera página mira a la derecha y la última a la izquierda. Las medidas son milímetros.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea contiene cuatro enteros p,c,a,b, cada uno de 1 a 100: grosor del bloque, grosor de cada tapa, tomo inicial y final.

## Salida

La longitud del camino.

## Comprobación

El repositorio usa `judging: tokens`: exige un token entero decimal con la escritura esperada. Ignora blancos al principio/final; rechaza tokens extra o ausentes, notación con punto decimal y otras escrituras del entero. No hay tolerancia flotante ni testigo alternativo.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 3 4 6
```

Salida:

```
19
```

## Solución

El truco está en dónde quedan las páginas. Un libro colocado en la
estantería con el lomo hacia fuera tiene la primera página a la derecha
y la última a la izquierda, así que la primera página del tomo a toca la
tapa que mira al tomo a + 1, y la última página del tomo b toca la tapa
que mira al tomo b − 1. Con w = páginas + 2 · tapa para un tomo entero:

- a < b: solo la tapa derecha de a, los tomos intermedios y la tapa
  izquierda de b: 2 · cover + (b − a − 1) · w;
- a > b: el trayecto inverso atraviesa además todas las páginas de ambos tomos:
  2 · pages + 2 · cover + (a − b − 1) · w;
- a = b: solo las páginas de ese tomo.

`O(1)`.

Detalles a tener en cuenta:

- la respuesta intuitiva para los tomos 1 y 2 es un libro entero o dos,
  pero el trayecto directo solo atraviesa las dos tapas;
- en sentido contrario el camino es mucho más largo (prueba 02).

Las respuestas coinciden con una implementación aceptada independiente
en 200 pruebas aleatorias.

## Soluciones optimizadas

`1638_math_optimized.java`. Java mantiene los tres casos de orientación de los libros. Con whole=pages+2*cover, avanzar atraviesa 2*cover+(stop-start-1)*whole; retroceder, 2*pages+2*cover+(start-stop-1)*whole; dentro del mismo volumen, pages. Un búfer de entrada de 256 bytes y otro de salida directa de 128 bytes evitan Scanner y el formato general de cadenas. Los límites permiten aritmética int; tiempo y espacio auxiliar O(1). Todos los pares de volúmenes inicial y final, en las cuatro combinaciones extremas de grosores, se verificaron con coordenadas absolutas de páginas: 40000 comparaciones.

**Mediciones históricas anteriores al reenvío de comentarios.** El Accepted de la fuente exacta Java 1.8 #11327466 es 0,109 s / 368 KB. La muestra guardada del 20 de noviembre de 2026 dio tiempo 33/359 y memoria 2/359. Son puestos históricos; la versión cumple la política actual y no tiene asterisco. El anterior #11303627 fue 0,140 s / 380 KB, otro par histórico. Las fuentes didácticas conservan sus mediciones.

**Mediciones históricas anteriores al reenvío de comentarios.** - `1638_math_optimized.java`: 0.109 s / 368 KB; base didáctica conservada `1638_math.java`: 0.125 s / 1616 KB.

**Mediciones históricas anteriores al reenvío de comentarios.** Multiplicar la distancia entre índices por el grosor completo y ajustar el resultado por un bloque de páginas según la dirección. El envío aceptado 11324252 tardó 0.140 s y usó 228 KB. La versión sencilla tardó 0.078 s y usó 364 KB. El tiempo registrado es mayor que el de la versión sencilla.

## Notas de lenguaje

Todas las versiones usan aritmética entera acotada: un tomo mide como máximo 300 y la distancia 29800, por lo que bastan 32 bits. O(1) en la tabla describe la aritmética de cuatro valores. Leer I bytes cuesta O(I); la división por línea/entrada completa de Python y read_to_string de Rust retienen O(I) bytes. C++ usa scanf, Go fmt.Scan, Java didáctico Scanner; el otro Java tiene arreglos fijos de entrada 256, salida 128 y dígitos 20 bytes. Su distance conserva tres casos; la versión compacta de Python usa la diferencia de índices y ajusta un bloque de páginas.

Las fuentes actuales verificadas de C++, Go, Rust y CPython didáctico cumplen los criterios; Java optimizado cubre Java y se conserva la versión sencilla por claridad. El Python compacto está ahora verificado con CPython 3.12 mediante #11335711 (0.078 s / 392 KB). También cumple los [criterios compartidos](../../RATING_CRITERIA.md), por lo que se retira su antiguo asterisco. Como este envío usa menos de 1024 KB, la admisión solo compara el tiempo. Las mediciones anteriores de PyPy son históricas; la revisión del Python compacto solo añade un comentario sobre la orientación de las páginas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1638_math.cpp](1638_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11288456 |
| [1638_math.go](1638_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1060 KB | 11288457 |
| [1638_math.java](1638_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1616 KB | 11288459 |
| [1638_math.py](1638_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 364 KB | 11288458 |
| [1638_math.rs](1638_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 240 KB | 11303473 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1638_math_optimized.java](1638_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 372 KB | 11335717 |
| [1638_math_optimized.py](1638_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 392 KB | 11335711 |
