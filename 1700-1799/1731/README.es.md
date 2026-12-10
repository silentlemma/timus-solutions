# 1731. Eneldo

[Timus 1731](https://acm.timus.ru/problem.aspx?space=1&num=1731) · dificultad 106 · constructive

Problema original de Eugene Kurpilyansky (preparado por Sofia Tekhazheva), del Concurso Regional de Programación por Equipos de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

Elegir las masas de n cajas de eneldo de la primera clase y m cajas de
la segunda, todas enteros positivos distintos hasta 10⁹, de modo que no
haya forma de regalar a dos vecinos una caja de cada clase con pesos
totales iguales.

## Entrada

Una línea contiene los enteros n y m separados por espacios (2 ≤ n, m ≤ 50).

## Salida

Las n masas de la primera clase en una línea y las m de la segunda en
la siguiente. Se acepta cualquier elección válida.

## Evaluación

El repositorio usa un comprobador semántico y acepta cualquier salida que satisfaga estas condiciones. El comprobador del repositorio exige dos líneas con n y m masas enteras. Las n+m masas deben ser distintas y estar en [1,10^9], y las n*m sumas cruzadas ser distintas. Siempre existe una construcción; no se acepta un mensaje de imposibilidad.

Se eliminan blancos y líneas vacías exteriores antes de comprobar las dos filas; filas internas extra o cantidades incorrectas fallan. El comprobador recalcula a partir de la entrada y no lee la salida de referencia. Admite otras construcciones válidas y permutaciones dentro de cada fila.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 4
```

Salida:

```
1 2 3
4 7 10 13
```

## Solución

Dos regalos a + b y a′ + b′ no comparten cajas, y dos sumas con una
caja en común ya difieren porque todas las masas son distintas. Así
que la condición es que las n·m sumas a_i + b_j sean todas distintas.

Se toma a_i = i para i = 1..n y b_j = (j + 1)·n + 1 para
j = 0..m − 1. Entonces a_i + b_j = (j + 1)·n + 1 + i, y como i recorre
1..n, la suma determina tanto i como j, igual que un número en base n
determina su última cifra y el resto. Todas las masas son distintas y
la mayor es menor que 3000. `O(n + m)`.

Las masas no superan n·m+1≤2501, por lo que la anchura decimal está acotada. Todas las versiones tardan O(n+m), óptimo para escribir n+m valores.

Espacio de las implementaciones conservadas, incluyendo entrada y salida: Go/Rust/Python (básicas): `O(I+n+m)`; Java (todas las conservadas): `O(I+n+m)`; C++ (todas las conservadas): `O(1)`; Rust (alternativa separada conservada): `O(1)`. I indica bytes de entrada; N/n es el número de elementos, D el número de dígitos o nombres distintos definido arriba, L la longitud de texto/línea correspondiente y B un búfer fijo o del token más largo. Los campos canónicos acotados pueden hacer constante la parte de entrada. El algoritmo matemático y las cotas temporales de las tablas no cambian.

En nuestro ejemplo salen 1 2 3 y 4 7 10 13. Las sumas forman cuatro intervalos disjuntos: 5..7, 8..10, 11..13 y 14..16.

Trampas:

- la respuesta siempre existe, así que nunca se imprime
  "It is a lie!";
- la segunda clase no debe repetir masas de la primera, por eso empieza
  por encima de n.

El comprobador verifica las cantidades, el rango, que las masas sean
distintas y que todas las sumas difieran.

## Soluciones optimizadas

La solución optimizada en C++ lee n y m con `scanf` en lugar de
`std::cin`, así que el programa no incluye `iostream` en absoluto; las
masas se imprimen igual: versión optimizada en C++.

Java optimizado lee n y m dígito a dígito desde System.in, sin construir Scanner. Conserva la construcción y el ensamblado de salida; no se atribuye una medición separada al inicio de Scanner.

### Mejora medida

- versión optimizada en C++: reducción de tiempo +0.00%;
  reducción de memoria +67.02%; base: versión básica en C++.

- versión optimizada en Java: reducción de tiempo +45.61%;
  reducción de memoria +76.20%; base: versión básica en Java.

versión optimizada en Rust. Mantiene masas 1..n para el primer tipo y j*n+1, j=1..m, para el segundo. El primer grupo queda por debajo del segundo, y las sumas de masas sucesivas del segundo ocupan intervalos disjuntos de n valores: cada regalo pesa distinto. Con n,m<=50 ninguna masa supera 2501. Emite las dos líneas en O(n+m) operaciones numéricas acotadas. Imprime cada masa al generarla, sin los dos Vec<String> ni las líneas unidas. Estado auxiliar O(1). La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a versión básica en Rust: tiempo 0.046 s → 0.031 s; memoria 220 KB → 56 KB.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Go aún conserva ambas colecciones []string y filas unidas; reutilizar el búfer de bytes no lo convierte en salida de espacio constante.

## Notas por lenguaje

Todas las familias usan los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% en las métricas aplicables; con memoria propia menor de 1024 KB solo se compara tiempo. Con 1–10 rivales en el compilador exacto, la referencia de muestra escasa sustituye los puestos ordinarios. Se excluyen tiempos rivales inferiores a 0.015 s; no se elevan al mínimo. Se toma el mayor límite entre el relativo y el de un tick. No rigen reglas de primer puesto obligatorio ni admisión por mejorar 30%. Una base apta no necesita copia.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1731_constructive.cpp](1731_constructive.cpp) | G++ 13.2 x64 | constructive | O(n + m) | AC | 0.015 s | 376 KB | 11304041 |
| [1731_constructive.go](1731_constructive.go) | Go 1.14 x64 | constructive | O(n + m) | AC | 0.046 s | 1104 KB | 11289416 |
| [1731_constructive.java](1731_constructive.java) | Java 1.8 | constructive | O(n + m) | AC | 0.171 s | 1580 KB | 11289419 |
| [1731_constructive.py](1731_constructive.py) | Python 3.12 x64 | constructive | O(n + m) | AC | 0.093 s | 416 KB | 11289417 |
| [1731_constructive.rs](1731_constructive.rs) | Rust 1.75 x64 | constructive | O(n + m) | AC | 0.046 s | 220 KB | 11304042 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1731_constructive_optimized.cpp](1731_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n + m) | AC | 0.015 s | 124 KB | 11304262 |
| [1731_constructive_optimized.java](1731_constructive_optimized.java) | Java 1.8 | constructive | O(n + m) | AC | 0.093 s | 376 KB | 11304040 |
| [1731_constructive_optimized.rs](1731_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n+m) | AC | 0.031 s | 56 KB | 11325108 |
| [1731_constructive_optimized.go](1731_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n + m) | AC | 0.031 s | 972 KB | 11328592 |
