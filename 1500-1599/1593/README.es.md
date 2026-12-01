# 1593. El país cuadrado. Versión 2

[Timus 1593](https://acm.timus.ru/problem.aspx?space=1&num=1593) · dificultad 725 · math

Problema original preparado por Fedor Menshikov, con agradecimiento especial a Svyatoslav Demidov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

La tierra se vende en parcelas cuadradas de lado entero positivo, y una parcela de
lado a cuesta a². Hay que gastar exactamente N ≤ 10¹⁵ en el menor número
posible de parcelas e imprimir cuántas hacen falta. Es el
[problema 1073](../../1000-1099/1073/README.es.md) con un N mucho mayor.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Un entero positivo N, 1 ≤ N ≤ 10¹⁵.

## Salida

El menor número de cuadrados que suman N.

## Evaluación

Las pruebas comparan toda la salida quitando solo blancos finales. Emita un entero decimal de 1 a 4, mínimo de cuadrados de enteros positivos. Blancos iniciales, texto interno alterado y tokens extra siguen significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
28
```

Salida:

```
4
```

## Solución

Por el teorema de Lagrange todo N es suma de cuatro cuadrados, así que la
respuesta va de 1 a 4, y teoremas clásicos dicen cuál:

- 1 cuando N es un cuadrado perfecto;
- 2 cuando cada primo de la forma 4 k + 3 divide a N un número par de
  veces (teorema de Fermat sobre sumas de dos cuadrados);
- 4 cuando N = 4ᵃ(8 b + 7), tras quitar todos los factores 4 (teorema de
  los tres cuadrados de Legendre);
- 3 en otro caso.

Solo la prueba de dos cuadrados necesita factorizar N. En C++, Go, Java
y Rust basta la división por tanteo entre impares hasta √N, como mucho
unos 1,6·10⁷; lo que queda al final es 1 o un primo. En Python ese bucle
es demasiado lento, así que los divisores pequeños hasta 1000 se quitan
por tanteo y el resto se parte con el método ρ de Pollard, con una
prueba de Miller–Rabin con los doce primeros primos como bases, que es
exacta mucho más allá de 10¹⁵.

La complejidad de Python es una estimación esperada para el método ρ
aleatorio; sus reintentos no dan una cota determinista del peor tiempo.

Las respuestas se contrastaron con una programación dinámica sobre todos
los N hasta 20000.

Detalles a tener en cuenta:

- la raíz cuadrada exige cuidado: la raíz en coma flotante de un número
  cercano a 10¹⁵ puede fallar por uno, así que se corrige con pasos
  enteros;
- el producto de dos primos cercanos a √N, ambos 4 k + 3, no tiene
  factores pequeños y deja resto 1 módulo 4, así que parar la división
  por tanteo en la raíz cúbica y adivinar el resto da una respuesta
  errónea (prueba 06);
- el factor que queda tras la división por tanteo también hay que
  comprobarlo: si N es él mismo un primo 4 k + 3, nada lo divide por
  debajo de √N (prueba 08); el primo 2 nunca importa, porque
  2 = 1 + 1.
- los datos generados también deben respetar N ≤ 10¹⁵: hay que limitar
  la búsqueda de primos del modo 2 y reservar el +7 antes de multiplicar
  por 4ᵃ en el modo 4. Ningún test numerado guardado presenta estos fallos.

La división por tanteo C++/Go/Java/Rust usa O(1) estado numérico vivo, sin tabla hasta N ni lista de divisores probados. Rust conserva O(I) entrada completa; lectores por línea guardan temporalmente su línea, I bytes crudos. La factorización guarda O(log N) factores/paridades y marcos recursivos: cada división no trivial reduce el operando y hay como máximo floor(log₂N) factores primos con multiplicidad. Cada paseo rho usa O(1) residuos; los lotes acumulan un producto, no puntos. Python sencillo guarda además la lista de factores; los conjuntos optimizados solo paridades impares relevantes. Se cuentan palabras acotadas para N≤10¹⁵; los costes de bits arbitrarios fuera del rango exigirían otro modelo.

## Soluciones optimizadas

Las versiones optimizadas comprueban los cuadrados perfectos y el criterio de Legendre antes de factorizar. Miller–Rabin identifica los factores primos y el método rho de Pollard descompone los compuestos restantes. Se omiten los factores cuadrados porque aportan exponentes pares.

La estimación rho supone comportamiento de mapa pseudoaleatorio módulo un primo mínimo p: la colisión de cumpleaños sugiere O(√p) iteraciones y O(N^(1/4)) para compuesto equilibrado. Es un modelo heurístico, como en [Pollard](https://pages.cs.wisc.edu/~cs812-1/pollardrho.pdf) y [Brent](https://maths-people.anu.edu.au/brent/pd/rpb051a.pdf).

Los optimizados prueban c=1,2,… determinísticamente, duplican ciclos, agrupan 64 pasos y limitan el ciclo por intento a 65536; el número de reintentos externos no está acotado. Python sencillo elige parámetros aleatorios tras tanteo bajo 1000. Ninguno tiene garantía demostrada de peor tiempo determinista. O(N^(1/4) log N) es una estimación heurística convencional de operaciones de palabra con sobrecoste gcd/primalidad, no teorema para esas secuencias fijas ni cota de bits. Doce bases fijas Miller–Rabin usan O(log N) multiplicaciones modulares por prueba. Comprobaciones tempranas de cuadrado/Legendre/residuo evitan a menudo factorizar, sin cambiar garantías de reintentos.

G++ 13.2 x64, envío 11322019. Tiempo 0,171 → 0,031 s, memoria 116 → 172 KB.

Go 1.14 x64, envío 11322020. Tiempo 0,203 → 0,031 s, memoria 1072 → 1104 KB.

Java 1.8, envío 11322021. Tiempo 0,578 → 0,109 s, memoria 1624 → 524 KB.

Python 3.12 x64, envío 11322023. Tiempo 0,109 → 0,093 s, memoria 944 → 780 KB.

Rust 1.75 x64, envío 11322024. Tiempo 0,156 → 0,046 s, memoria 220 → 216 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322314 · Go 1.14 x64 №11322315 · Java 1.8 №11322316 · Python 3.12 x64 №11322319 · Rust 1.75 x64 №11322320.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Se conservan tanteo y factorización distintos. C++/Java/Rust tienen optimizados exactos que cumplen; ambos Python cumplen por tiempo con menos de 1024 KB. Go carece de rival tras fallback de compilador/lenguaje: su optimizado intacto se revisa individualmente contra C++ optimizado intacto, aprobación cualitativa ligada a fuente sin inventar puesto. Conserva estrella numérica desconocida. C++/Rust usan productos ampliados de 128 bits, Go `Mul64`/`Div64`, Java su rutina acotada strictfp de cociente/resto y Python enteros exactos. Cada par fuente/compilador/Accepted conserva su observación.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1593_math.cpp](1593_math.cpp) | G++ 13.2 x64 | math | O(√N) | AC | 0.171 s | 116 KB | 11322314 |
| [1593_math.go](1593_math.go) | Go 1.14 x64 | math | O(√N) | AC | 0.203 s | 1072 KB | 11322315 |
| [1593_math.java](1593_math.java) | Java 1.8 | math | O(√N) | AC | 0.578 s | 1624 KB | 11322316 |
| [1593_math.py](1593_math.py) | Python 3.12 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.109 s | 944 KB | 11322319 |
| [1593_math.rs](1593_math.rs) | Rust 1.75 x64 | math | O(√N) | AC | 0.156 s | 220 KB | 11322320 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1593_math_optimized.cpp](1593_math_optimized.cpp) | G++ 13.2 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.031 s | 172 KB | 11322019 |
| [1593_math_optimized.go](1593_math_optimized.go) \* | Go 1.14 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.031 s | 1104 KB | 11322020 |
| [1593_math_optimized.java](1593_math_optimized.java) | Java 1.8 | math | O(N^(1/4) log N) heuristic | AC | 0.109 s | 524 KB | 11322021 |
| [1593_math_optimized.py](1593_math_optimized.py) | Python 3.12 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.093 s | 780 KB | 11322023 |
| [1593_math_optimized.rs](1593_math_optimized.rs) | Rust 1.75 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.046 s | 216 KB | 11322024 |

\* Accepted; Go no tiene comparación numérica elegible. La fuente intacta tiene aprobación cualitativa contra C++; se conserva la marca numérica desconocida.
