# 1113. El menor combustible para un viaje de ida con depósitos

[Timus 1113](https://acm.timus.ru/problem.aspx?space=1&num=1113) · dificultad 265 · math

Problema original de la Olimpiada Nacional Búlgara de Informática, segundo día.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un vehículo debe cruzar `N` km de desierto gastando un litro por
kilómetro. Lleva como mucho `M` litros, con `M < N ≤ 5M` y `N < 32000`.
En la salida hay combustible ilimitado, y el vehículo puede dejar
cualquier cantidad de combustible en cualquier punto del camino y
recogerla después. Halla la menor cantidad total de combustible, en
litros, necesaria para llegar al destino, redondeada hacia arriba.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

`N M` en una línea.

N y M son enteros positivos.

## Salida

La menor cantidad de combustible, redondeada hacia arriba.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
372 200
```

Salida:

```
1160
```

## Solución

Se razona desde el destino. Los últimos M kilómetros consumen una carga. En el tramo anterior de M/3, dos idas y una vuelta consumen M litros de los 2M iniciales y dejan M en el siguiente depósito. En general k idas y k−1 vueltas a lo largo de M/(2k−1) consumen una carga y entregan k−1 de las k iniciales. Mientras deban pasar más de (k−1)M litros por un punto, la capacidad exige al menos k idas y k−1 vueltas. Se alcanza esta cota almacenando combustible tras cada ida y reservando el necesario para volver salvo en el último viaje.

Sean S₀ = 0 y Sⱼ = M · Σ(i=1..j) 1/(2i−1). Se elige el menor k con Sₖ ≥ N. El tramo parcial inicial cuesta (2k−1)(N−Sₖ₋₁) litros. Al incluir los demás tramos se obtiene Fₖ = (k−1)M + (2k−1)(N−Sₖ₋₁). Dado que S₃₀₉₁/M < 5 ≤ S₃₀₉₂/M, se tiene k ≤ 3092.

La versión básica de Python halla k con fracciones exactas. Las de C++, Go, Java y Rust buscan el cruce en binary64. Antes del primer cruce la suma es menor que N y al añadir un término sigue por debajo de 64000. Incluso contando un error absoluto de 2⁻³⁷ por división o suma, el error de 6184 operaciones es menor que 10⁻⁷. La suma exacta da S₃₀₉₂/M superior a 5 por más de 0,00004. Los umbrales distan al menos 1/6183, así que cerca de Sⱼ solo pueden confundirse las etapas j y j+1. Sus consumos son jM más (2j−1)(N−Sⱼ) o (2j+1)(N−Sⱼ). Ambas correcciones tienen el mismo signo y magnitud menor que uno, por lo que los techos coinciden. En la etapa elegida se corrige la estimación de la parte entera de la suma de restos mediante comparaciones racionales exactas antes de restarla.

Sea B la longitud máxima en palabras de un entero grande. Las bases
C++/Go/Java/Rust actualizan explícitamente numerador/denominador con
factores/divisores acotados: O(kB) tiempo y O(B) memoria aritmética viva.
Python usa Fraction; operar con numeradores/denominadores grandes no
es trabajo de una palabra. Aquí cada término añadido tiene denominador
a lo sumo 6183, por lo que la cancelación gcd retiene un operando
acotado. El techo final divide dos enteros multiword, pero el cociente
es como máximo 3092*M<2^27, un limb CPython de 30 bits: división O(B).
Por estas razones esa versión CPython también cumple la cota O(kB),
sin afirmar que todo segundo operando cabe en una palabra.

Detalles a tener en cuenta:

- Con N = 59 y M = 35, S₄ = 176/3. La suma secuencial en double subestima ligeramente la distancia. Tras la resta, el combustible supera por poco 143 y el redondeo hacia arriba puede dar 144.
- los tramos solo decrecen como la serie armónica de los impares, así que
  con `N = 5M` hacen falta 3092, no como máximo 3000
  ([prueba 08](tests/08.in): `5 1`); la fracción exacta crece hasta varios
  miles de cifras, por lo que contar solo iteraciones subestima el coste
  de la aritmética.

Una comprobación independiente busca por bisección la menor cantidad entera F que permite recorrer N. Con q = ⌊F/M⌋ cargas completas, la distancia alcanzable es M · Σ(i=1..q) 1/(2i−1) + (F−qM)/(2q+1). Las fracciones exactas permiten incluir la igualdad.

## Soluciones optimizadas

Se redondea hacia abajo cada distancia con escala D = 20000000. Hasta la etapa 3092 la pérdida es menor que 3092/D < 1/6185, a lo sumo la longitud de una etapa adicional incluso con M = 1. Por tanto la suma redondeada alcanza N en k o k+1. Como Fⱼ₊₁ − Fⱼ = 2(N−Sⱼ), el máximo se alcanza en k. Se toma el mayor de los techos de la etapa elegida y la anterior. Para cada Fⱼ se restan exactamente las partes enteras. Para j = 1 la suma vacía es exacta. Para j ≥ 2 la suma escalada de j−1 restos fraccionarios excede la suma de sus partes enteras en menos de j−1 unidades. Si hay duda sobre la parte entera, se calcula con fracciones exactas. Restarla del término entero da el techo exacto.

k es el número de etapas. Un paso aritmético exacto no tiene coste binario constante: el caso racional depende de la longitud de numeradores y denominadores.

## Notas por lenguaje

Comparación de las versiones optimizadas con sus respectivas versiones básicas según las mediciones de las tablas.

- C++, Rust — menos memoria con el mismo tiempo.
- Go, Java, Python — menos tiempo y memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1113_math.cpp](1113_math.cpp) | G++ 13.2 x64 | math | O(kB), k ≤ 3092 | AC | 0.015 s | 604 KB | 11342456 |
| [1113_math.go](1113_math.go) | Go 1.14 x64 | math | O(kB), k ≤ 3092 | AC | 0.031 s | 3324 KB | 11342460 |
| [1113_math.java](1113_math.java) | Java 1.8 | math | O(kB), k ≤ 3092 | AC | 0.171 s | 6308 KB | 11342465 |
| [1113_math.py](1113_math.py) | Python 3.12 x64 | math | O(kB), k ≤ 3092 | AC | 0.156 s | 956 KB | 11342468 |
| [1113_math.rs](1113_math.rs) | Rust 1.75 x64 | math | O(kB), k ≤ 3092 | AC | 0.015 s | 508 KB | 11342471 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1113_math_optimized.cpp](1113_math_optimized.cpp) | G++ 13.2 x64 | math | O(k) exact-arithmetic steps | AC | 0.015 s | 168 KB | 11309282 |
| [1113_math_optimized.go](1113_math_optimized.go) | Go 1.14 x64 | math | O(k) exact-arithmetic steps | AC | 0.015 s | 1044 KB | 11309284 |
| [1113_math_optimized.java](1113_math_optimized.java) | Java 1.8 | math | O(k) exact-arithmetic steps | AC | 0.078 s | 368 KB | 11309283 |
| [1113_math_optimized.py](1113_math_optimized.py) | Python 3.12 x64 | math | O(k) exact-arithmetic steps | AC | 0.062 s | 480 KB | 11309281 |
| [1113_math_optimized.rs](1113_math_optimized.rs) | Rust 1.75 x64 | math | O(k) exact-arithmetic steps | AC | 0.015 s | 224 KB | 11309285 |
