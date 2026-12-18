# 1238. Plegar una cadena con contadores de repetición

[Timus 1238](https://acm.timus.ru/problem.aspx?space=1&num=1238) · dificultad 416 · dp

Problema original de Roman Elizarov, del concurso regional ACM ICPC del noreste de Europa 2002–2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una secuencia plegada es una letra, dos secuencias plegadas escritas una
tras otra, o `X(S)` para una secuencia plegada S y un entero X > 1, que
significa S repetida X veces. Dada una cadena de 1 a 100 letras
mayúsculas, hay que imprimir una secuencia plegada lo más corta posible
que se despliegue en ella.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La cadena.

## Salida

Una secuencia plegada mínima; sirve cualquiera.

## Evaluación

Puede haber varios plegados igual de cortos, así que el verificador
despliega la respuesta, la compara con la entrada y compara su longitud
con la longitud mínima.

## Ejemplos

### Ejemplo 1

Entrada:

```
ABABABABX
```

Salida:

```
4(AB)X
```

### Ejemplo 2

Entrada:

```
AAAAAABCAAAAAABC
```

Salida:

```
2(6(A)BC)
```

## Solución

Sea `best[i][j]` la longitud del plegado más corto de `s[i..j]`. Su nivel
superior es una concatenación, y entonces se parte en dos plegados más
cortos en algún punto k, o un único `X(S)`, y entonces el tramo es el
despliegue de S repetido X veces. Eso da la PD por intervalos, por
longitud creciente:

- `best[i][j] = min(best[i][k−1] + best[k][j])` sobre los puntos de corte;
- para cada divisor p < longitud de la longitud del tramo tal que el
  tramo tenga periodo p, además `cifras(longitud/p) + 2 + best[i][i+p−1]`.

El tramo tiene periodo p justo cuando coincide consigo mismo desplazado
p: `s[i..j−p] = s[i+p..j]`. Cada intervalo recuerda su elección y el
plegado se reconstruye desde arriba. Para un intervalo de longitud L,
cada divisor propio p requiere comparar L−p caracteres en el peor caso.
La suma sobre todos los intervalos y divisores cuesta `O(n³ log n)` tiempo;
la PD usa `O(n²)` espacio, con n ≤ 100.

Detalles a tener en cuenta:

- los contadores pueden tener dos o tres cifras, y su longitud cuenta:
  `100(A)` y `A99(A)` son igual de cortos (prueba 04);
- la parte interior de una repetición también se pliega, como en
  `2(6(A)BC)`;
- comparar subcadenas no cuesta tiempo constante: las cadenas de letras
  iguales (prueba 04) requieren una comparación completa para cada divisor
  propio, lo que aporta el factor logarítmico en el peor caso.

La versión didáctica en Python memoriza el texto plegado más corto de cada subcadena. Parte del texto literal, prueba todos los cortes y todos los bloques cuya repetición reproduce el texto, y conserva la codificación más corta contando los dígitos y paréntesis. El resultado de la entrada ya se puede imprimir. Para N caracteres, copiar, calcular hashes y comparar cadenas cuesta O(N⁴) tiempo, y guardar las cadenas requiere O(N³) espacio en el peor caso.

## Soluciones optimizadas

Las nuevas versiones C++ y Go mantienen la DP por intervalos y precalculan el prefijo común más largo de cada par de sufijos. Un intervalo de longitud L admite período p exactamente si p divide L y LCP[left][left+p]≥L−p: comprobación O(1). Se prueban cortes y períodos, contando los dígitos decimales y los dos paréntesis de cada repetición. Tiempo O(n³) y espacio O(n²). Para n≤100, longitudes y LCP caben en bytes; decisiones con signo codifican un corte positivo, un período negativo o cero para texto literal. La salida reconstruida tiene como máximo 100 caracteres. Se conservan las bases; Java, Python y Rust reutilizan las ya admitidas en el conjunto rápido.

La caché exacta y los [criterios compartidos](../../RATING_CRITERIA.md) admiten las bases reutilizadas Java/Python DP/Rust por motivos distintos. Java 1108 KB exige ambas métricas y cumple el top 10 ordinario, no necesariamente el 15% por tiempo. Python DP 696 KB solo exige tiempo frente al tercero de cinco rivales exactos; Rust 316 KB solo tiempo frente al segundo de dos, con margen de un tick hasta 0.046 s. Rust optimizado 348 KB también pasa. C++ sencillo falla tiempo y lo cubre LCP C++; ambos Go pasan con todos los compiladores del mismo lenguaje (base 1264 KB ambas, rápido 320 KB solo tiempo). Python strings 1312 KB falla tiempo y sigue como versión docente sin estrella. No hacen falta copias de bases admitidas ni se exige universalmente ambas clasificaciones o mejora 30%.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1238_dp_optimized.rs`. Se precalculan prefijos comunes máximos, divisores de longitudes y cifras decimales. Cada periodo usa una comparación LCP y las transiciones no crean cadenas numéricas temporales. Tiempo O(n³), espacio O(n²); reconstrucción sin cambios.

Accepted #11328694 (Rust 1.75 x64): **0.031 s / 348 KB**. Comparación archivada: `1238_dp.rs` (Rust 1.75 x64) — 0.046 s / 316 KB (#11283818).

## Notas por lenguaje

Los DP sencillos comparten la condición de periodo, pero difieren en operaciones: string::compare en C++, regionMatches en Java, igualdad de slices de cadenas en Go, slices prestados de bytes en Rust, y creación/comparación de dos slices de cadenas en Python. Cada operación puede examinar O(L−p) caracteres para intervalo L y periodo p; una expresión no implica tiempo constante. Java/Rust añaden la reconstrucción a un único búfer; C++/Go/Python DP concatenan recursivamente. El separado 1238_strings.py memoriza por contenido de subcadena, prueba unit*repeats==text y guarda las cadenas plegadas, no otro DP de comparación de regiones. C++/Go/Rust optimizados usan LCP; Rust guarda tablas usize/i32, frente a bytes en C++/Go.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1238_dp.cpp](1238_dp.cpp) | G++ 13.2 x64 | dp | O(n³ log n) | AC | 0.031 s | 460 KB | 11283813 |
| [1238_dp.go](1238_dp.go) | Go 1.14 x64 | dp | O(n³ log n) | AC | 0.031 s | 1264 KB | 11283814 |
| [1238_dp.java](1238_dp.java) | Java 1.8 | dp | O(n³ log n) | AC | 0.125 s | 1108 KB | 11283817 |
| [1238_dp.py](1238_dp.py) | Python 3.12 x64 | dp | O(n³ log n) | AC | 0.125 s | 696 KB | 11283815 |
| [1238_dp.rs](1238_dp.rs) | Rust 1.75 x64 | dp | O(n³ log n) | AC | 0.046 s | 316 KB | 11283818 |
| [1238_strings.py](1238_strings.py) | Python 3.12 x64 | strings | O(N⁴) | AC | 0.203 s | 1312 KB | 11315944 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1238_dp_optimized.cpp](1238_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(n³) | AC | 0.015 s | 144 KB | 11314905 |
| [1238_dp_optimized.go](1238_dp_optimized.go) | Go 1.14 x64 | dp | O(n³) | AC | 0.031 s | 320 KB | 11314912 |
| [1238_dp_optimized.rs](1238_dp_optimized.rs) | Rust 1.75 x64 | dp | O(n³) time; O(n²) space | AC | 0.031 s | 348 KB | 11328694 |
