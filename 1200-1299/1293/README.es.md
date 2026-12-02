# 1293. Cubrir ambas caras

[Timus 1293](https://acm.timus.ru/problem.aspx?space=1&num=1293) · dificultad 14 · math

Problema original de Den Raskovalov, de la Novena Competición Abierta por Equipos de Programación para Escolares, 13 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales verificados.** Estos archivos revisados tienen Accepted propios con fuentes cotejadas: `1293_math_optimized.go` — #11334924, 0.015 s / 260 KB; `1293_math_optimized.rs` — #11334937, 0.001 s / 52 KB. Las tablas toman tiempo y memoria de una sola entrega indicada. Las comparaciones y posiciones marcadas como históricas se refieren a entregas anteriores y no sustituyen las tablas actuales. Se conservan las versiones básicas legibles.

**Comprobación de ranking actual con tablas guardadas.** Familias cubiertas: cpp, go, java, python, rust. Por debajo de 1024 KB se omite memoria; desde 1024 KB se comprueban ambas métricas. Se conservan las bases didácticas aunque sean lentas si otro archivo cubre el lenguaje.

## Tarea

Hay que tratar por ambas caras N paneles rectangulares de A por B
metros, y cada metro cuadrado necesita un nanogramo de producto
(1 ≤ N, A, B ≤ 100). ¿Cuántos nanogramos hacen falta?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Tres enteros N, A y B en una línea, cada uno en `[1, 100]`.

## Salida

El número de nanogramos.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 4 7
```

Salida:

```
168
```

## Solución

Cada panel tiene dos caras de A · B metros cuadrados, así que la
respuesta es 2 · N · A · B. `O(1)`.

Detalles a tener en cuenta:

- cuentan ambas caras: olvidar el factor 2 da 84 en vez de 168 en
  nuestro ejemplo (prueba 01);
- la mayor respuesta es 2 000 000, que cabe de sobra en 32 bits
  (prueba 03).

## Soluciones optimizadas

Todas las versiones calculan el área entera exacta `2*N*A*B`, a lo sumo
2000000. Se conservan las fórmulas sencillas; se optimizan E/S y sobrecostes.

**Mediciones históricas.** Go usa `syscall.Read/Write` y búferes fijos de 64 bytes en lugar de `fmt`.
Reintenta lecturas con EINTR y trata progreso parcial/EINTR al escribir.
Pares Accepted de entonces: base #11284602 `0.031 s / 1152 KB`, optimizado
#11326972 `0.015 s / 272 KB`: 51.6% menos tiempo y 76.4% menos memoria.
La comparación anterior `0.031 s / 1152 KB → 0.031 s / 796 KB` no tiene
archivo optimizado ni envío identificado aquí: es histórica y no acredita
el Go de entonces. Los puestos Go 1/32 en ambas métricas del 20 de noviembre
de 2026 también son históricos; la auditoría congelada ligada al fuente
ahora registra tiempo 1/30.

Python llama realmente a `open(0, "rb", buffering=0).read().split()`, lee
toda la entrada y reserva una lista de tokens de bytes. `map(int, ...)`
desempaqueta después exactamente tres enteros: no es un analizador numérico
por flujo. Con longitud I, lectura/división usan `O(I)` tiempo y espacio
auxiliar; la aritmética es `O(1)`. Para tres números acotados en el formato
especificado es `O(1)`, pero relleno blanco arbitrario aumentaría I. Imprime,
vacía stdout y llama a `os._exit(0)`; salir así no cambia el algoritmo ni
garantiza una mejora temporal.

**Mediciones históricas.** El archivo Python seleccionado intacto tiene CPython 3.12 #11327023
`0.062 s / 596 KB`; base #11284604 `0.078 s / 344 KB`: más rápido pero
con más memoria. El PyPy 3.10 anterior documentado del mismo archivo,
#11324826 `0.109 s / 188 KB`, usa menos memoria pero es más lento que
la base. No se mezclan estos pares. Los puestos Python del 20 de noviembre
35/1017 temporal y 897/1017 de memoria describen CPython; los anteriores
PyPy 935/1017 y 3/1017 son históricos. Otro compilador no requiere copia.

**Mediciones históricas.** Rust usa `getchar`/`putchar` del entorno C, conversión entera directa y
un array fijo de 20 bytes, sin String de entrada/vector de la base.
Base #11284608 `0.031 s / 224 KB`; optimizado #11324850 `0.015 s / 48 KB`.
Sus puestos anteriores 1/12 en ambas métricas son históricos. Java lee
`System.in` byte a byte en lugar de `Scanner`: base #11284606
`0.093 s / 1596 KB`, optimizado #11303733 `0.093 s / 312 KB`.
Go, Java y Rust rápidos por flujo usan almacenamiento auxiliar de E/S acotado.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md) rigen todos los
lenguajes: diez primeros o 15% superior para métricas necesarias, sustituidos
por referencia con 1–10 rivales válidos del mismo compilador. Por debajo
de 1024 KB solo se exige tiempo. Se excluyen rivales menores de `0.015 s`;
solo nuestro tiempo se eleva a ese mínimo para comparar. Los pares Accepted
originales no cambian. No hay corte por ID/fecha, primer puesto separado ni
admisión solo por mejorar un 30%.

**Mediciones históricas.** La auditoría guardada ligada a fuentes exactos admite C++ y los cuatro
optimizados. CPython #11327023 tiene tiempo 35/1017, dentro del 15%; no
hay otra meta de lenguaje ni asterisco obsoleto pendiente. Ambos Rust
cumplen el límite temporal `0.031 s` de nueve rivales del mismo compilador.
Go, Java y Python sencillos se conservan para enseñanza aunque no cumplan
sus comparaciones. Se preservan bytes, comentarios y celdas Accepted.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1293_math.cpp](1293_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 124 KB | 11303289 |
| [1293_math.go](1293_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1152 KB | 11284602 |
| [1293_math.java](1293_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1596 KB | 11284606 |
| [1293_math.py](1293_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 344 KB | 11284604 |
| [1293_math.rs](1293_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 224 KB | 11284608 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1293_math_optimized.java](1293_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 312 KB | 11303733 |
| [1293_math_optimized.go](1293_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 260 KB | 11334924 |
| [1293_math_optimized.py](1293_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 596 KB | 11327023 |
| [1293_math_optimized.rs](1293_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.001 s | 52 KB | 11334937 |
