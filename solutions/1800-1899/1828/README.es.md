# 1828. Aproximación por una progresión

[Timus 1828](https://acm.timus.ru/problem.aspx?space=1&num=1828) · dificultad 478 · math

Problema original de Alexey Samsonov, del XII Concurso Individual Abierto de la Universidad Estatal de los Urales, 19 de marzo de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados los enteros a₁, …, aₙ, hallar la progresión aritmética b₁, …, bₙ,
no necesariamente entera, que minimiza Σ(aᵢ − bᵢ)².

Tiempo límite: 0.5 segundos. Memoria límite: 64 MB. El óptimo es único para n≥2.

## Entrada

n (2 ≤ n ≤ 10⁴), luego a₁, …, aₙ, cada uno de valor absoluto no mayor
que 10⁴.

## Salida

El primer término y la diferencia, con error absoluto o relativo de
como mucho 10⁻⁶.

## Evaluación

El juez permite error absoluto o relativo de hasta 10⁻⁶ en cada número. El modo local float:1e-6 exige exactamente dos tokens numéricos finitos, cada uno con |resultado−referencia|≤10⁻⁶·max(1,|referencia|). Admite espacios y notación científica; rechaza tokens extra, NaN e infinito.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
3 -1 4 8 6
```

Salida:

```
1.000000000 1.500000000
```

### Ejemplo 2

Entrada:

```
5
-3 -3 -3 -3 -3
```

Salida:

```
-3.000000000 0.000000000
```

## Solución

Una progresión es bᵢ = b + d·xᵢ con xᵢ = i − 1, así que se trata de la
recta de mínimos cuadrados ajustada a los puntos (xᵢ, aᵢ). Igualar a cero las
derivadas respecto de b y d da las ecuaciones normales, cuya solución
es

d = (n·Σxa − Σx·Σa) / (n·Σx² − (Σx)²),  b = (Σa − d·Σx) / n.

Las cuatro sumas son enteros que caben en 64 bits (n·Σxa queda por
debajo de 10¹⁶). Después C++, Go, Java y Rust usan coma flotante;
Python conserva fracciones exactas hasta la salida. El denominador
vale n²(n² − 1)/12, nunca 0 para n ≥ 2. `O(n)`.

El determinante normal es positivo para n≥2: el objetivo cuadrático es estrictamente convexo y el punto estacionario es el mínimo único. C++, Go y Java didácticos acumulan al leer con estado O(1). Python didáctico guarda todos los enteros y un corte O(n); Rust didáctico guarda vector y String de entrada. Para I bytes, Python/Rust retienen además O(I) de entrada en el pico. Los cuatro compactos son de flujo y espacio auxiliar O(1). Leer cuesta O(I); con enteros acotados en formato ordinario I=O(n), como el tiempo O(n) de la tabla.

En el primer ejemplo propio, x̄=2 y ā=4. La covarianza centrada es 15 y la suma de cuadrados de posiciones 10: d=1.5 y b=4−1.5·2=1. El segundo es constante: b=−3, d=0.

Trampas:

- la progresión se ajusta a las posiciones 0 … n − 1, no solo a los
  valores: la media no basta;
- Σx² ronda 3·10¹¹ y n·Σx² ronda 3·10¹⁵, más allá de 32 bits;
- el primer término es b₁, el valor en la primera posición, no la
  ordenada en otro origen.

## Soluciones optimizadas

C++/Go/Java/Rust acumulan solo A=Σaᵢ y B=Σ(i−1)aᵢ. Las mismas ecuaciones dan first=((4n−2)A−6B)/(n(n+1)) y step=(12B−6(n−1)A)/(n(n²−1)), sin acumular Σx² ni restar coeficientes ya redondeados. Numeradores bajo10¹³ en magnitud y denominadores bajo10¹²; división larga entera genera nueve decimales y redondea según el resto doble. Cada resto por diez queda bajo10¹³: cabe en64 bits con signo. Error de formato hasta0.5·10⁻⁹. Tiempo O(n), espacio O(1), E/S acotada sin formateadores flotantes. Se conservan bases; Python reutiliza la admitida.

Python didáctico cubre la familia sin una copia optimizada idéntica. Pasa mediante la comparación de muestra pequeña del compilador exacto descrita abajo, no por puestos ordinarios. Los didácticos permanecen junto a las implementaciones distintas de salida entera.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md). Bajo 1024 KB solo importa el tiempo. Una muestra ordinaria exige diez primeros O 15% superior; con 1–10 envíos ajenos del compilador exacto se usa la referencia prescrita: memoria con 15% cuando cuenta y el mayor margen temporal entre 15% y un tick mostrado. Se excluyen tiempos ajenos inferiores a 0.015 s antes de elegir muestra; los propios menores se elevan al límite. No hay admisión separada por mejora del 30%.

Python tiene tres rivales exactos CPython 3.12. La tercera referencia 10629429 mide 0.109 s/2080 KB; límites temporales max(0.12535,0.125)=0.12535 s y memoria 2392 KB. El didáctico 0.093 s/1936 KB pasa ambos. Esta comparación sustituye obligatoriamente los puestos aunque también se muestren los de la familia. Python sencillo conservado no lleva marcador de optimización.

C++ tiene 27 rivales actuales elegibles, tiempo 1/28 para ambos y menos de 1024 KB. Java tiene 13 actuales: tiempo didáctico 1/14 con 964 KB, compacto 4/14 con 388 KB, ambos pasan solo por tiempo. Go no tiene actuales y recurre a un Go 1.3: tiempo ordinario 2/2 y memoria 1/2 pasan para el didáctico de 1256 KB, el compacto de 332 KB solo necesita tiempo. Una muestra de respaldo pequeña no activa la regla del compilador exacto.

Rust no tiene envíos ajenos elegibles en ninguna versión, así que su puesto numérico es desconocido. Se conserva el asterisco histórico del compacto, que no prueba un fallo medido; una revisión individual frente al C++ aceptado de salida entera cierra la cobertura cualitativa sin inventar un puesto.

Pares elegidos: C++ 0.015 s/120 KB→0.015 s/68 KB; Go 0.031 s/1256 KB→0.031 s/332 KB; Java 0.093 s/964 KB→0.109 s/388 KB; Rust 0.031 s/536 KB→0.015 s/44 KB. Java intercambia tiempo mostrado por memoria; ticks iguales no prueban aceleración. C++/Go/Java compactos tienen entrada de 8192 bytes y salida acotada; Rust usa getchar/putchar de C, entrada C directa y memoria constante para dígitos. Los cuatro comparten fórmulas enteras. Python convierte Fraction exactas a flotante solo al formatear. Se conservan sencillos y todas las mediciones Accepted.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1828_math.cpp](1828_math.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 120 KB | 11328311 |
| [1828_math.go](1828_math.go) | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 1256 KB | 11290410 |
| [1828_math.java](1828_math.java) | Java 1.8 | math | O(n) | AC | 0.093 s | 964 KB | 11328312 |
| [1828_math.py](1828_math.py) | Python 3.12 x64 | math | O(n) | AC | 0.093 s | 1936 KB | 11328313 |
| [1828_math.rs](1828_math.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.031 s | 536 KB | 11328314 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1828_math_optimized.cpp](1828_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 68 KB | 11315311 |
| [1828_math_optimized.go](1828_math_optimized.go) | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 332 KB | 11315314 |
| [1828_math_optimized.java](1828_math_optimized.java) | Java 1.8 | math | O(n) | AC | 0.109 s | 388 KB | 11315307 |
| [1828_math_optimized.rs](1828_math_optimized.rs) \* | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 44 KB | 11315315 |

\* Rust compacto aceptado; puesto numérico desconocido por falta de rivales. Se conserva el marcador histórico y una revisión del algoritmo ligada a los fuentes cierra la cobertura cualitativa.
