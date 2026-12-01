# 2018. Contar Secuencias con Rachas Limitadas

[Timus 2018](https://acm.timus.ru/problem.aspx?space=1&num=2018) · dificultad 102 · dp, prefix_sums

Problema original de Olga Soboleva, preparado por Alex Samsonov, de la subregión oriental del NEERC 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cuente las secuencias de longitud `n` formadas por 1 y 2. Una racha de unos
puede tener como máximo `a` posiciones y una de doses, como máximo `b`.
Dos secuencias son distintas si difieren en alguna posición. El resultado
se pide módulo `1 000 000 007`.

Las restricciones son `1 ≤ a,b ≤ 300` y `max(a,b)+1 ≤ n ≤ 50 000`.
Límites: 2 segundos y 64 MB.

## Entrada

La única línea contiene `n a b`.

## Salida

Imprima el número de secuencias válidas módulo `1 000 000 007`.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
4 1 2
```

```
5
```

## Solución

Sea one[i] el número de secuencias válidas de longitud i que terminan
con una racha de unos, y two[i] las que terminan con una racha de doses.
Una secuencia que termina con una racha de r unos, 1 ≤ r ≤ a, es una
secuencia de longitud i − r que termina en doses, seguida de la racha;
la secuencia vacía cuenta una vez de cada lado, one[0] = two[0] = 1.
Así

- one[i] = two[i − 1] + two[i − 2] + … + two[max(0, i − a)],
- two[i] = one[i − 1] + … + one[max(0, i − b)],

y la respuesta es one[n] + two[n] módulo 10⁹ + 7. Cada suma es la
diferencia de dos sumas de prefijos del mismo arreglo, así que cada
longitud cuesta `O(1)`, `O(n)` en total. Las cinco implementaciones sencillas conservan one, two y sus dos arreglos de sumas de prefijos: cuatro arreglos de n+1 entradas, espacio auxiliar O(n). C++, Java y Python optimizados mantienen dos ventanas acotadas, con estado O(a+b) y tiempo O(n).

Hay exactamente cinco palabras válidas: 1212, 1221, 2121, 2122 y 2212. Cada símbolo 1 está aislado y ninguna racha de doses supera dos posiciones.

Detalles a tener en cuenta:

- la secuencia vacía cuenta una vez en cada suma y nunca como respuesta;
- la diferencia de dos sumas de prefijos módulo 10⁹ + 7 puede ser
  negativa.

## Soluciones optimizadas

`2018_dp_prefix_sums_optimized.py`. Mantiene DP exacto de dos sumas deslizantes y anillos acotados. Índices avanzan con comparación/vuelta a cero, sin módulo. Ventana actualizada estrictamente entre −MOD y 2*MOD: una suma/resta devuelve [0,MOD); solo la respuesta final conserva módulo. Recurrencia, expiraciones y bordes intactos. O(N) tiempo/O(A+B) estado, sin prefijos completos; conserva DP legible.

Accepted exacto CPython 3.12 #11326671: 0.093 s / 536 KB. Comparación guardada 2026-11-20 con compiladores actuales de la familia: tiempo 2/106, memoria 6/106. Por debajo de 1024 KB, admisión estricta solo por tiempo.

- `2018_dp_prefix_sums_optimized.py`: 0.093 s / 536 KB; base didáctica conservada `2018_dp_prefix_sums.py` (Python 3.12 x64): 0.156 s / 8624 KB; cambio de tiempo -40.4%; cambio de memoria -93.8%.

La solución optimizada en Java guarda solo los valores que las sumas aún
necesitan: los últimos a + 1 valores de two y los últimos b + 1 de one,
en búferes circulares, junto con las dos sumas de ventana, que se
desplazan un paso en cada longitud en lugar de salir de sumas de
prefijos. También analiza los tres números a mano en lugar de usar
`Scanner`: 0.093 s en lugar de 0.125 s y 408 KB en lugar de 3140 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2018_parsing_optimized.go` usa una DP diferente de la base Go con cuatro arreglos. Sean A=x+...+x^a y B=x+...+x^b para rachas no vacías, y U,V las funciones generadoras de palabras válidas no vacías terminadas en 1,2. Añadir la última racha da U=A(1+V), V=B(1+U); contando la palabra vacía una sola vez, F=1+U+V=(1+A)(1+B)/(1-AB). Sustituir las sumas geométricas finitas y cancelar (1-x)^2 produce `F(x)=(1-x^(a+1))(1-x^(b+1))/(1-2x+x^(a+2)+x^(b+2)-x^(a+b+2))`.

Con c_0=1, c_i=0 para i<0 e [indicador] igual a 1 si es cierto y 0 en caso contrario, comparar coeficientes para i>=1 da `c_i=2c_(i-1)-c_(i-a-2)-c_(i-b-2)+c_(i-a-b-2)-[i=a+1]-[i=b+1]+[i=a+b+2]`, módulo 1000000007. La respuesta es c_n. Las tres correcciones indicadoras proceden del numerador; si a=b se aplican ambas restas. c_0 cuenta la palabra vacía real una vez, a diferencia de los dos centinelas artificiales one[0],two[0] de la DP sencilla. El coeficiente constante del denominador es 1, por lo que la identidad determina únicamente los coeficientes siguientes y demuestra la recurrencia.

Solo se requieren el coeficiente anterior y retrasos a+2,b+2,a+b+2. El código guarda residuos uint32 en C=min(n+1,a+b+3) posiciones y calcula la actualización con signo en int64. Antes de iterar i los tres cursores apuntan a (i-a-2),(i-b-2),(i-a-b-2) módulo C; solo se lee cuando el índice original no es negativo. Cuando se alcanza el retraso completo, C es mayor y evita sobrescribir; en caso contrario n+1 posiciones retienen todo lo calculado. Guarda c_i y avanza cursores con vuelta a cero. Tiempo O(n), estado O(min(n,a+b)). Sustituye los arreglos de la base, no solo su lector.

También utiliza búfer fijo de 256 bytes, cursores locales de dígitos, acumulación decimal negativa con signos opcionales y salida decimal directa de bytes con escrituras parciales. Los comentarios existentes primero definen estados conceptuales one/two y enseguida los eliminan explícitamente mediante F e introducen el anillo. Explican la derivación, sin afirmar que se asignen esos arreglos. Se conservan todos los bytes Accepted y comentarios significativos.

Accepted #11329131 (Go 1.14 x64): **0.031 s / 800 KB**. Comparación archivada: `2018_dp_prefix_sums.go` (Go 1.14 x64) — 0.031 s / 2688 KB (#11303351).

## Notas por lenguaje

- En Python `%` ya da un resto no negativo; C++, Go y Java suman el
  módulo antes de volver a tomar el resto, y Rust usa `rem_euclid`.

Mantener las dos sumas deslizantes y guardar en búferes circulares solo los estados que aún deben salir de las ventanas. El envío aceptado 11292624 tardó 0.015 s y usó 388 KB. La versión sencilla tardó 0.015 s y usó 1368 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2018_dp_prefix_sums.cpp](2018_dp_prefix_sums.cpp) | G++ 13.2 x64 | dp, prefix_sums | O(n) | AC | 0.015 s | 1368 KB | 11303350 |
| [2018_dp_prefix_sums.go](2018_dp_prefix_sums.go) | Go 1.14 x64 | dp, prefix_sums | O(n) | AC | 0.031 s | 2688 KB | 11303351 |
| [2018_dp_prefix_sums.java](2018_dp_prefix_sums.java) | Java 1.8 | dp, prefix_sums | O(n) | AC | 0.125 s | 3140 KB | 11303352 |
| [2018_dp_prefix_sums.py](2018_dp_prefix_sums.py) | Python 3.12 x64 | dp, prefix_sums | O(n) | AC | 0.156 s | 8624 KB | 11303354 |
| [2018_dp_prefix_sums.rs](2018_dp_prefix_sums.rs) | Rust 1.75 x64 | dp, prefix_sums | O(n) | AC | 0.015 s | 1648 KB | 11303355 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2018_dp_prefix_sums_optimized.java](2018_dp_prefix_sums_optimized.java) | Java 1.8 | dp, prefix_sums | O(n) | AC | 0.093 s | 408 KB | 11303659 |
| [2018_dp_prefix_sums_optimized.cpp](2018_dp_prefix_sums_optimized.cpp) | G++ 13.2 x64 | dp, prefix_sums | O(n) | AC | 0.015 s | 388 KB | 11292624 |
| [2018_dp_prefix_sums_optimized.py](2018_dp_prefix_sums_optimized.py) | Python 3.12 x64 | dp, prefix_sums | O(n) | AC | 0.093 s | 536 KB | 11326671 |
| [2018_parsing_optimized.go](2018_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(min(n,a+b)) space | AC | 0.031 s | 800 KB | 11329131 |
