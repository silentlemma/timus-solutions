# 1640. Anillo de frío

[Timus 1640](https://acm.timus.ru/problem.aspx?space=1&num=1640) · dificultad 178 · geometry

Problema original de Dmitry Ivankov (preparado por Alexander Ipatov), del USU Junior Contest, octubre de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados n puntos de la red distintos y ninguno en el origen, construye un círculo de radio como máximo 10000 metros. Su centro debe diferir de todos los puntos, todos deben estar dentro o sobre la circunferencia y al menos uno en ella. No se pide minimizar el radio. Se acepta cualquier centro y radio válidos; se garantiza solución.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene n, 1≤n≤100. Las siguientes n líneas dan coordenadas enteras x,y en metros, |x|,|y|≤1000. Los puntos son distintos y se excluye (0,0).

## Salida

El centro y el radio con precisión 10⁻⁹. Se acepta cualquier respuesta
válida.

## Evaluación

El repositorio usa `judging: checker`, sin comparar exactamente el círculo del ejemplo. Exige tres números finitos x,y,r y 0≤r≤10000+10⁻⁶. El centro debe distar al menos 10⁻⁶ de cada punto; todas las distancias son ≤r+10⁻⁶ y alguna difiere de r en ≤10⁻⁶. Son tolerancias locales; el contrato solicita además precisión de 10⁻⁹. Pueden variar blancos y escrituras numéricas equivalentes; rechaza tokens extra/ausentes, números no finitos y círculos inválidos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
3 4
-3 4
0 -5
1 1
-2 0
```

Salida:

```
0 0 5
```

### Ejemplo 2

Entrada:

```
2
1 1
-1 -1
```

Salida:

```
0 0 1.4142135624
```

## Solución

Elige el origen, garantizado fuera del conjunto, y como radio la máxima distancia a un punto. El más lejano queda en la frontera y los demás dentro o sobre ella. El radio es como máximo 1000·√2<10000: siempre es válido. Una pasada cuesta O(n) de trabajo numérico; analizar I bytes añade O(I). No hace falta el círculo mínimo envolvente, cuyo centro podría coincidir con un punto.

## Soluciones optimizadas

Java [1640_geometry_optimized.java](1640_geometry_optimized.java) lee enteros con signo mediante un búfer recargable de 4096 bytes, en vez de Scanner. Aún llama a Math.hypot por punto y a String.format con Locale.US y diez decimales; no usa un formateador propio. #11307283 registra 0,093 s / 916 KB frente a #11288469 con 0,140 s / 2032 KB: reducciones históricas de 33,57% tiempo y 54,92% memoria. Son observaciones, no otra regla de admisión.

Rust [1640_geometry_optimized.rs](1640_geometry_optimized.rs) lee pares enteros con C getchar, mantiene max(x²+y²) exactamente en i64 y calcula una raíz al final. La suma no supera 2000000 y su conversión a f64 es exacta. C printf emite diez decimales sin String de entrada decodificado ni String Rust formateado. Estado numérico O(1), tiempo O(n); siguen existiendo búferes de C. #11325103 registra 0,031 s / 96 KB frente al didáctico #11304017 con 0,062 s / 268 KB. Se conservan todas las fuentes sencillas.

## Notas por lenguaje

C++/Go/Java didácticos procesan puntos en flujo y conservan el mayor radio, O(1) de estado numérico más búferes de biblioteca. Python guarda todos los tokens, O(I); Rust didáctico guarda String completo y Vec<f64>, O(I+n). El otro Java tiene un búfer fijo de 4096 bytes y sigue usando formato general con configuración regional fija. Rust alternativo evita la entrada/vector y n llamadas hypot; cuadrados i64 y diez decimales son seguros en los límites.

La muestra del 18 de noviembre de 2026 es histórica: entonces faltaban rivales Rust comparables y no probaba un puesto numérico. Esa ausencia y la mejora sobre la base no son motivos actuales de admisión. La caché actual admite C++, Go, Python y Rust didácticos y ambas alternativas optimizadas, cubriendo Java. Java sencillo se conserva por claridad sin exigirle velocidad optimizada. Rigen los [criterios comunes](../../RATING_CRITERIA.md): solo tiempo estrictamente bajo 1024 KB, reglas de muestras pequeñas/ticks y ninguna regla separada de primer puesto o mejora del 30%. Las siete fuentes exactas, comentarios útiles y mediciones Accepted emparejadas siguen intactos.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1640_geometry.cpp](1640_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 148 KB | 11288466 |
| [1640_geometry.go](1640_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.015 s | 1112 KB | 11288467 |
| [1640_geometry.java](1640_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.140 s | 2032 KB | 11288469 |
| [1640_geometry.py](1640_geometry.py) | Python 3.12 x64 | geometry | O(n) | AC | 0.078 s | 488 KB | 11288468 |
| [1640_geometry.rs](1640_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.062 s | 268 KB | 11304017 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1640_geometry_optimized.java](1640_geometry_optimized.java) | Java 1.8 | geometry | O(n) | AC | 0.093 s | 916 KB | 11307283 |
| [1640_geometry_optimized.rs](1640_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.031 s | 96 KB | 11325103 |
