# 1690. Ejército de magos

[Timus 1690](https://acm.timus.ru/problem.aspx?space=1&num=1690) · dificultad 638 · constructive

Problema original de Eugene Kurpilyanskiy, del Ural SU Contest en el campus de invierno de Petrozavodsk, febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay 5 n candidatos que viven en puntos enteros distintos. Dos magos se
respetan cuando el segmento entre sus casas pasa por otro punto entero.
Elegir n candidatos que se respeten todos entre sí, o informar de que
es imposible.

Límite de tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

n (1 ≤ n ≤ 5000), y luego las 5 n casas, enteros de valor absoluto a lo
sumo 10000.

La primera línea contiene n; cada una de las siguientes 5 n líneas da las dos coordenadas de una casa. Los candidatos se numeran de 1 a 5 n según la entrada.

## Salida

OK y los números de los candidatos elegidos, o IMPOSSIBLE. Se acepta
cualquier ejército válido.

Para un ejército, OK en la primera línea y n índices distintos desde 1 en la segunda, en cualquier orden. IMPOSSIBLE solo es el formato sin solución, excluido por la prueba siguiente para entrada válida.

## Evaluación

El manifiesto usa `judging: checker`. checker.py ignora el argumento de salida esperada y valida el ejército directamente: token OK exacto, exactamente n índices enteros distintos en 1..5 n y respeto por pares. Una clase de paridades común prueba el punto medio entero; en otro caso comprueba cada par mediante gcd(|dx|,|dy|)≥2. Igual paridad basta pero no es necesaria: acepta ejércitos mixtos válidos, como nuestro ejemplo y prueba 09. Ignora distribución de blancos y no exige las dos líneas indicadas. Rechaza IMPOSSIBLE, repetidos/fuera de rango, cantidad errónea o par incompatible. El ejemplo anterior se conserva 12.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
0 0
3 0
0 3
1 1
2 1
1 2
2 2
-3 0
0 -3
-1 -1
-2 -1
-1 -2
-2 -2
4 5
5 4
```

Salida:

```
OK
3 1 2
```

## Solución

El segmento de (x 1, y 1) a (x 2, y 2) tiene un punto entero interior
exactamente cuando gcd(|x 1 − x 2|, |y 1 − y 2|) ≥ 2. En particular, dos
casas con la misma paridad de x y de y difieren en cantidades pares,
así que el punto medio de su segmento es entero.

Solo hay cuatro clases de paridad, y 5 n casas en cuatro clases ponen al
menos ⌈5 n / 4⌉ ≥ n casas en una de ellas. Así que la respuesta siempre
es OK: se toman n casas cualesquiera de la clase mayor. `O(n)`.

Espacio auxiliar: vectores C++ y listas Java de Integer boxed guardan los 5 n índices; Java añade cadena de salida. Go/Rust guardan 5 n índices decimales como cadenas y respuesta unida; Rust retiene también entrada String completa. Python didáctico lee/separa todo en 10 n+1 enteros, luego guarda 5 n índices de grupos, slice elegido y cadenas de salida. Para entrada I y respuesta B: O(I+n+B) en rutas read-all, O(n+B) en streaming. Con n≤5000, cada índice tiene≤5 dígitos y B≤6 n+3: O(n) con formato acotado habitual; los blancos extra cuentan en I. Agrupación O(n), I/O de caracteres O(I+B); ninguna solución construye grafo por pares o matriz cuadrática.

Antes de alcanzar n, cada clase tiene≤n−1: prefijo exitoso≤4(n−1)+1≤19997, así que índices caben en unsigned 16 (incluso 5 n≤25000). Java/Go/Rust reservan 4 n entradas de dos bytes más contadores y búferes. C++ reserva siempre 4×5000×2=40000 bytes de índices, incluso n=1, parser 8192 y cuatro contadores. Python usa cuatro array("H") crecientes (dos bytes por elemento en intérprete comprobado),≤4 n−3 entradas lógicas más capacidad sobrante, una línea y respuesta O(B); Java también construye salida O(B). La lectura anticipada puede consumir bytes extra sin analizar casas posteriores.

Trampas:

- IMPOSSIBLE nunca ocurre;
- la paridad de una coordenada negativa debe salir 0 o 1: −3 es impar,
  lo que `x & 1` resuelve bien en complemento a dos, mientras que
  `x % 2` da −1 en los lenguajes tipo C (test 03).

El verificador acepta cualesquiera n candidatos distintos que se
respeten por pares, comprobando todos los pares salvo que compartan
clase de paridad. Las respuestas de una implementación aceptada
independiente también lo pasan.

## Soluciones optimizadas

La versión en C++ devuelve la primera clase de paridad que reúne n casas. Entre las primeras 4(n − 1) + 1 casas, al menos una de las cuatro clases alcanza ese tamaño, así que se pueden omitir las coordenadas restantes. Los índices se guardan en 16 bits. El tiempo y el espacio son O(n). Las métricas corresponden al envío 11316979.

La versión en Java también se detiene cuando la primera clase de paridad reúne n casas. Lee las coordenadas directamente del búfer y guarda los índices en un solo arreglo compacto de 16 bits. El tiempo y el espacio adicional son O(n). Las métricas corresponden al envío 11317072.

La versión en Rust también se detiene cuando la primera clase de paridad reúne n casas. Lee las coordenadas directamente del búfer y guarda los índices en un solo arreglo compacto de 16 bits. El tiempo y el espacio adicional son O(n). Las métricas corresponden al envío 11317069.

La versión en Go también se detiene cuando la primera clase de paridad reúne n casas. Lee las coordenadas directamente del búfer y guarda los índices en un solo arreglo compacto de 16 bits. El tiempo y el espacio adicional son O(n). Las métricas corresponden al envío 11317064.

La versión en Python también se detiene cuando la primera clase de paridad reúne n casas. Lee las coordenadas línea por línea y guarda los índices en arreglos compactos de 16 bits. El tiempo y el espacio adicional son O(n). Las métricas corresponden al envío 11317060.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11317205 · Java 1.8 №11317207 · Rust 1.75 x64 №11317211.

## Notas por lenguaje

Se usan [criterios comunes](../../RATING_CRITERIA.md). C++ didáctico/optimizado cumplen solo tiempo con puestos ordinarios 7/23 y 1/23. Java tiene seis rivales exactos: tercero #6864331 (0.140 s /5496 KB), límites 0.1610 s /6320.40 KB; didáctico 0.125 s /1832 KB cumple ambas, optimizado 0.125 s /744 KB solo tiempo también cumple. La antigua afirmación de fallo Java está obsoleta.

CPython: cuatro rivales exactos, tercero #10866487 (0.140 s /2680 KB), límite temporal 0.1610 s y memoria 3082 KB cuando aplica. Didáctico 0.125 s /6128 KB falla memoria; optimizado 0.078 s /952 KB cumple solo tiempo. Rust: un rival exacto #11117171 (0.062 s /956 KB), límites 0.078 s /1099.40 KB; didáctico 0.046 s /2116 KB falla memoria, optimizado 0.046 s /248 KB cumple solo tiempo. Top diez ordinario no sustituye estas comparaciones. Se guardan sencillos por claridad; bases C++/Java pueden cubrir sin copias.

Go no tiene rivales elegibles ni ampliando versiones del mismo lenguaje: clasificación numérica desconocida, no fallo medido. El registro privado aprueba cualitativamente la fuente optimizada exacta frente al C++ Accepted exacto; la aprobación se revalida con la descripción actual del enunciado/checker. Se conserva asterisco Go porque desconocido no cambia marcas automáticamente. Pares Accepted/compilador/tiempo/memoria intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1690_constructive.cpp](1690_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.031 s | 292 KB | 11317205 |
| [1690_constructive.go](1690_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.046 s | 4436 KB | 11322031 |
| [1690_constructive.java](1690_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 1832 KB | 11317207 |
| [1690_constructive.py](1690_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.125 s | 6128 KB | 11322032 |
| [1690_constructive.rs](1690_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 2116 KB | 11317211 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1690_constructive_optimized.cpp](1690_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 132 KB | 11316979 |
| [1690_constructive_optimized.py](1690_constructive_optimized.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.078 s | 952 KB | 11317060 |
| [1690_constructive_optimized.go](1690_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 948 KB | 11317064 |
| [1690_constructive_optimized.rs](1690_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 248 KB | 11317069 |
| [1690_constructive_optimized.java](1690_constructive_optimized.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 744 KB | 11317072 |

\* Accepted. Go no tiene rival elegible: clasificación numérica desconocida. Aprobación cualitativa privada; la marca conservada no afirma fallo medido.
