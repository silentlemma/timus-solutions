# 1640. Un círculo que cubre todos los puntos y toca al menos uno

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

El verificador acepta cualquier centro distinto de todos los puntos dados. Lee tres números decimales ASCII finitos y comprueba el límite del radio, la cobertura y el contacto con la circunferencia con tolerancia absoluta local de 10⁻⁹. Rechaza radios negativos.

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

Java lee enteros con signo mediante un búfer de 4096 bytes y conserva Math.hypot y el formato independiente de la configuración local. Rust lee enteros mediante funciones de C y calcula una sola raíz del máximo de x²+y². El cuadrado no supera 2 000 000 y se representa exactamente incluso en binary64. Ambas versiones mejoran tiempo y memoria.

## Notas por lenguaje

C++, Go y Java básicos usan estado numérico constante más los búferes. Python conserva la entrada y sus campos en O(I) y Rust básico guarda texto y números en O(I+n). Las versiones compactas usan estado constante y búferes de biblioteca. Diez decimales mantienen el error de redondeo por debajo de la tolerancia.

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
