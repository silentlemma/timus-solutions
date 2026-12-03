# 1264. Contar líneas de una función de frecuencias

[Timus 1264](https://acm.timus.ru/problem.aspx?space=1&num=1264) · dificultad 21 · math

Problema original de Den Raskovalov, de la Competición Abierta por Equipos de Programación para Escolares de la Región de Sverdlovsk, 11 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales verificados.** Estos archivos revisados tienen Accepted propios con fuentes cotejadas: `1264_math_optimized.go` — #11334923, 0.031 s / 804 KB; `1264_math_optimized.java` — #11334941, 0.078 s / 360 KB. Las tablas toman tiempo y memoria de una sola entrega indicada. Las comparaciones y posiciones marcadas como históricas se refieren a entregas anteriores y no sustituyen las tablas actuales. Se conservan las versiones básicas legibles.

**Comprobación de ranking actual con tablas guardadas.** Familias cubiertas: cpp, go, java, python, rust. Por debajo de 1024 KB se omite memoria; desde 1024 KB se comprueban ambas métricas. Se conservan las bases didácticas aunque sean lentas si otro archivo cubre el lenguaje.

## Tarea

Una función cuenta cuántas veces aparece cada valor de 0 a M en un
arreglo de N elementos, escrita con una línea `if` por cada elemento y
cada valor (0 ≤ N, M ≤ 40 000). Escribir una línea lleva un segundo.
¿Cuántos segundos lleva toda la función?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea contiene N y M.

## Salida

El número de segundos.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 3
```

Salida:

```
28
```

## Solución

Hay N elementos y M + 1 valores, así que la respuesta es N · (M + 1).
`O(1)`.

Detalles a tener en cuenta:

- los valores van de 0 a M, así que son M + 1, no M;
- la respuesta llega a 40 000 · 40 001 = 1 600 040 000, cerca del
  límite de 32 bits con signo; C++, Go, Java y Rust usan 64 bits (prueba 05);
- con N = 0 la respuesta es 0 sea cual sea M (pruebas 02, 03).

## Soluciones optimizadas

`1264_math_optimized.java`. Conserva N*(M+1), incluidos ambos límites cero. Con N, M<=40000 el resultado máximo es 1600040000 y cabe exactamente en int. Entrada fija de 256 bytes, salida de 128 y dígitos reutilizados reducen costes de lectura/formato. Aritmética y espacio auxiliar O(1), sin simulación ni cambio del conteo; conserva el fuente simple.

**Mediciones históricas.** Accepted exactoJava 1.8 #11327465 sigue 0.093 s / 340 KB. Cohorte 2026-11-20: tiempo 42/1224, memoria 11/1224. Bajo 1024 KB solo tiempo, top diez/top 15% común admite sin primer puesto/asterisco separado. #11303732 fue otra pareja histórica 0.14 s / 296 KB. Bases y parejas conservadas.

- `1264_math_optimized.java`: 0.093 s / 340 KB; base didáctica conservada `1264_math.java`: 0.109 s / 1552 KB.

**Mediciones históricas.** `1264_math_optimized.py` conserva bytes. Seleccionado exactoCPython 3.12 #11327022:0.046 s / 596 KB; cohorte 2026-11-20 tiempo 1/597, memoria 524/597. Pasa solo tiempo bajo 1024 KB. Frente a baseCPython #11284180,0.093 s / 320 KB, tiempo observado baja 50.5%, memoria sube 86.25%. Mismo archivo anteriorPyPy 3.10 #11324828 es otra pareja 0.109 s / 208 KB, no fila seleccionada. Sin mezclar memoriaPyPy con tiempoCPython ni primer puesto separado.

`1264_math_optimized.go`. Conserva N*(M+1), incluidos cero elementos y el valor cero entre las M+1 opciones. No simula un arreglo. N, M<=40000 acotan el producto a 1600040000; Go mantiene int64 y Python enteros exactos. Entrada numérica por bytes y salida directa reducen sobrecarga, con O(1) tiempo y estado auxiliar. os.Stdin.Read/os.Stdout.Write portables y conversión entera directa usan búferes fijos de entrada y salida de 4096 bytes. Se atienden escrituras parciales antes de reutilizar el búfer de salida. Se conserva la fuente sencilla original con Accepted.

Frente a `1264_math.go`: tiempo 0.031 s → 0.031 s; memoria 1060 KB → 804 KB.

`1264_math_optimized.py` mantiene `N*(M+1)`, sin simular un array.
Usa `open(0, "rb", buffering=0).read().split()`, convierte los dos tokens
de bytes con `int` e imprime con `print` a nivel de módulo; vacía stdout
antes de `os._exit(0)`. No hay búfer decimal propio ni otro algoritmo
aritmético. La aritmética es O(1) para entradas acotadas; la lectura y
división en tokens requieren O(I) de memoria máxima y trabajo lineal en
bytes, no espacio total constante para blancos arbitrarios. La salida
inmediata solo cambia la finalización; las medidas no aíslan su efecto
causal ni garantizan una mejora portable. Se conserva la base Python.

Comparación histórica baseCPython / optimizadoPyPy (intérpretes distintos): Frente a `1264_math.py`: tiempo 0.093 s → 0.109 s; memoria 320 KB → 208 KB.

## Notas por lenguaje

**Mediciones históricas.** Caché de entonces ligada a fuente: C++ base pasa tiempo ordinario, Rust tiempo escaso exacto. BasesGo 1060 KB/Java 1552 KB/Python 320 KB fallan comparaciones pero quedan docentes. Tres rápidos pasan tiempo ordinario; memorias 820/340/596 KB bajo 1024. [Reglas comunes](../../RATING_CRITERIA.md): top diez/top 15%, referencia escasa primera/segunda/tercera prescrita y 15% o tick, solo tiempo bajo 1024 KB. Sin primer puesto separado ni admisión por 30%. Puestos históricos 18 noviembre en viejas instantáneas: Go tiempo 1/16 memoria 1/16, PyPy 539/597 y 1/597; no sustituyen evidencia de entonces exacta.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1264_math.cpp](1264_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11284168 |
| [1264_math.go](1264_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11284172 |
| [1264_math.java](1264_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1552 KB | 11284181 |
| [1264_math.py](1264_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 320 KB | 11284180 |
| [1264_math.rs](1264_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 232 KB | 11284182 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1264_math_optimized.java](1264_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 360 KB | 11334941 |
| [1264_math_optimized.go](1264_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 804 KB | 11334923 |
| [1264_math_optimized.py](1264_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.046 s | 596 KB | 11327022 |
