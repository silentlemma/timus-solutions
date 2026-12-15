# 1756. Plantilla mínima

[Timus 1756](https://acm.timus.ru/problem.aspx?space=1&num=1756) · dificultad 179 · math

Problema original de Magaz Asanov, del XI Concurso Individual Abierto de la Universidad Estatal de los Urales, 13 de marzo de 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un proyecto requiere m personas trabajando todos los días durante d₁ días. Distribuye el mismo trabajo en d₂ días contratando al menor número de personas. Todas rinden lo mismo y se permiten días sin actividad.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Una línea con tres enteros m, d₁ y d₂ (1 ≤ m, d₁, d₂ ≤ 10000).

## Salida

Imprime en una línea d₂ cantidades diarias no negativas. Vale cualquier plan óptimo, incluso si termina en un día sin actividad.

## Evaluación

El verificador exige d₂ enteros ASCII sin signo en una línea y permite ceros iniciales. Comprueba directamente la suma y el máximo óptimo sin usar el plan de referencia. Una prueba pequeña enumera los totales alcanzables con cada límite de personal.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 3 8
```

Salida:

```
0 0 1 1 1 1 1 1
```

## Solución

El trabajo W = m·d₁ no supera 10⁸. Con k personas se cubren como máximo k·d₂ unidades, así que hacen falta al menos ceil(W/d₂). Sea W = q·d₂ + r con 0 ≤ r < d₂. Se usan q personas los primeros d₂−r días y q+1 los r restantes. La suma es W y el máximo alcanza la cota. Si W < d₂, como en el ejemplo, hay días sin actividad.

## Soluciones optimizadas

Java escribe grupos repetidos en bloques de hasta 16384 bytes. Omite las series vacías y empieza sin separador. Python repite dos cadenas ya formateadas y Rust las escribe mediante BufWriter. Cada variante mejora ambas medidas.

## Notas por lenguaje

Con cifras acotadas la salida tarda O(d₂). Java, Python y Rust básicos y Python compacto construyen O(d₂) de salida. C++, Go, Java y Rust compactos usan búferes de salida fijos. Ambas versiones de Rust y de Python también conservan O(I) bytes de entrada.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math.cpp](1756_math.cpp) | G++ 13.2 x64 | math | O(d2) | AC | 0.015 s | 124 KB | 11304258 |
| [1756_math.go](1756_math.go) | Go 1.14 x64 | math | O(d2) | AC | 0.031 s | 1060 KB | 11289576 |
| [1756_math.java](1756_math.java) | Java 1.8 | math | O(d2) | AC | 0.125 s | 2020 KB | 11304259 |
| [1756_math.py](1756_math.py) | Python 3.12 x64 | math | O(d2) | AC | 0.125 s | 1148 KB | 11289577 |
| [1756_math.rs](1756_math.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.031 s | 620 KB | 11304260 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math_optimized.java](1756_math_optimized.java) | Java 1.8 | math | O(d2) time; O(1) auxiliary space | AC | 0.093 s | 444 KB | 11327526 |
| [1756_math_optimized.py](1756_math_optimized.py) | Python 3.12 x64 | math | O(d2) | AC | 0.078 s | 460 KB | 11307291 |
| [1756_math_optimized.rs](1756_math_optimized.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.015 s | 196 KB | 11307300 |
