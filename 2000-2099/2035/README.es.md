# 2035. Dividir un total bajo dos cotas superiores

[Timus 2035](https://acm.timus.ru/problem.aspx?space=1&num=2035) · dificultad 78 · math

Problema original de Kirill Borozdin, del Concurso Regional de Programación por Equipos de los Urales 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados enteros `X,Y,C`, con `0 ≤ X,Y,C ≤ 1000000000`, encuentra cualquier
pareja entera `A,B` tal que `0 ≤ A ≤ X`, `0 ≤ B ≤ Y` y `A+B=C`.
Límites: 0,5 segundos y 64 MB.

## Entrada

Una línea `X Y C`, una sola instancia sin cantidad inicial de pruebas.

## Salida

Cualquier pareja válida `A B` o la palabra exacta `Impossible` si no existe.
La pareja `0 0` es válida cuando `C=0`.

## Evaluación

El comprobador local exige una sola línea de respuesta, con LF o CRLF final opcional. Acepta dos sumandos enteros que respeten ambas cotas y la suma pedida, o la palabra exacta Impossible solo cuando no exista tal pareja. Admite espacios y tabulaciones horizontales dentro de la línea y en sus extremos; rechaza otros separadores de control.

## Ejemplos

```
6 11 13
```

```
4 9
```

```
8 14 25
```

```
Impossible
```

En el primer ejemplo, 4+9=13 respeta las cotas 6 y 11; el código voraz puede imprimir 6 7, también válido. En el segundo, la capacidad conjunta es solo 8+14=22, menor que 25, por lo que no existe pareja.

## Solución

Se toma A lo mayor posible, A = min(X, C), y B = C − A. Si B ≤ Y, el
par sirve; si no, no sirve ninguno, porque cualquier otro A es menor y
solo hace mayor a B. `O(1)`.

Detalles a tener en cuenta:

- tomar A = X sin limitarlo por C puede dejar B negativo;
- se admiten sumandos cero, y se acepta cualquier par válido.

## Soluciones optimizadas

La alternativa Python conserva A=min(X,C), B=C-A y rechaza solo B>Y. C=0 da0 0. Integra solve/main y analiza tokens de bytes, con O(1) aritmética acotada y O(I) entrada adicional. Vacía stdout antes de os._exit(0); la finalización no garantiza ahorros portables. Se conserva la versión legible.

versión optimizada en Rust. Conserva A=min(X,C), B=C-A. Son no negativos y A<=X; si B>Y no existe pareja válida, si no, la emite. C=0 da 0 0. Solo usa tres entradas y pocos enteros acotados, O(1) tiempo y estado. Lee tres i64 directamente y emite números sin String ni formato. El dominio no negativo del enunciado garantiza restas seguras. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

La alternativa C++ lee los tres números con getchar directamente en vez de iostream, conservando la construcción acotada y el estado numérico constante.

## Notas por lenguaje

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): normalmente diez primeros o 15% superior, sustituidos por referencia/tick prescritos con 1–10 rivales exactos; nuestra memoria bajo 1024 KB queda exenta. Se excluyen tiempos ajenos inferiores a 0.015 s antes de contar/seleccionar; solo se normalizan nuestros tiempos inferiores. No hay primer puesto separado ni admisión por mejora del 30%.

CPython básico ya cubre Python conforme a la política común. La alternativa PyPy sigue Accepted con asterisco por tiempo; menor memoria no exime tiempo. C++ y Rust cumplen con bases y alternativas, y también las bases Java y Go. Go compara ambas métricas en un grupo exacto pequeño. Rust recurre explícitamente a versiones antiguas de su familia por falta de rivales actuales: rango numérico ordinario, no una referencia exacta inventada.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2035_math.cpp](2035_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 400 KB | 11293165 |
| [2035_math.go](2035_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.046 s | 1088 KB | 11293168 |
| [2035_math.java](2035_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 492 KB | 11303531 |
| [2035_math.py](2035_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 436 KB | 11293171 |
| [2035_math.rs](2035_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 228 KB | 11293174 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2035_math_optimized.cpp](2035_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 100 KB | 11303670 |
| [2035_math_optimized.py](2035_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.14 s | 200 KB | 11324848 |
| [2035_math_optimized.rs](2035_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 68 KB | 11324857 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.
