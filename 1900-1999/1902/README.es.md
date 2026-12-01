# 1902. Meeting Times

[Timus 1902](https://acm.timus.ru/problem.aspx?space=1&num=1902) · difficulty 116 · math

Original problem by Denis Dublennykh, from Ural Championship 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un objeto entra en un segmento en el instante s. Otros n objetos recorren
el mismo segmento en sentido contrario, entrando en los instantes sᵢ.
Todos llevan la misma velocidad constante y tardan t unidades de tiempo
en recorrerlo. Calcula los encuentros. Límites: 1 segundo y 64 MB.

## Entrada

La primera línea contiene los enteros n, t, s, con 1 ≤ n ≤ 100, 1 ≤ t ≤ 100 y 360 ≤ s ≤ 1200.
Después vienen n entradas enteras estrictamente crecientes:
s−t < s₁ < … < sₙ < s+t. Se cumplen todas las restricciones simultáneamente.

## Salida

Imprime n instantes de encuentro en el orden de entrada, separados por
espacios o saltos de línea. Se admite error absoluto o relativo de 10⁻⁶.

## Evaluación

Se comparan exactamente n valores finitos con tolerancia absoluta/relativa
10⁻⁶. Las pruebas usan el modo `float:1e-6`.

## Ejemplos

```
4 9 517
509 516 517 525
```

```
517.500000
521.000000
521.500000
525.500000
```

## Solución

Mide la distancia en unidades recorridas por unidad de tiempo: ambas
velocidades son 1 y el segmento mide t. En el instante de encuentro u,
el primer objeto ha recorrido u−s y el opuesto u−sᵢ. Su suma es t:

`(u − s) + (u − sᵢ) = t`, por tanto `2u = s + sᵢ + t`.

Para cada entrada imprime `(s + sᵢ + t) / 2`. Las desigualdades estrictas
garantizan `max(s, sᵢ) < u < min(s+t, sᵢ+t)`: el encuentro ocurre durante
ambos recorridos. No hace falta filtrar ni simular eventos.

La ecuación es necesaria porque los objetos ocupan el mismo punto.
La suma de las distancias aumenta estrictamente a ritmo 2, así que hay
una sola solución. Está dentro de ambos viajes y es el encuentro buscado.

El numerador es entero, por lo que la respuesta es entera o semientera.
Imprime el cociente entero y `.000000` si el numerador es par, o `.500000`
si es impar. La representación es exacta y no depende de la configuración
regional. No pierdas el resto mediante una división entera sin sufijo.
El numerador es menor que 2600; basta un entero de 32 bits.

En el ejemplo propio, las entradas 509, 516, 517 y 525 dan encuentros 517.5, 521, 521.5 y 525.5. La ventana válida está estrictamente entre 508 y 526: ambas paridades y entradas antes/en/después de s.

Tiempo `O(n)` y estado aritmético `O(1)` por encuentro. Las implementaciones
que guardan tokens de entrada o acumulan salida usan espacio total `O(n)`.

## Soluciones optimizadas

La solución optimizada en C++ lee con `scanf` e imprime con `printf` en
lugar de `std::cin` y `std::cout`, así que el programa prescinde de
`iostream` y de la memoria que este reserva; la salida es la misma:
[1902_math_optimized.cpp](1902_math_optimized.cpp).

### Mejora medida

Los pares Accepted siguientes muestran compromisos medidos, no una regla de admisión. C++ tiene igual tiempo mostrado y menos memoria. Rust compacto usa menos memoria pero su tiempo mostrado es mayor; se conserva Rust sencillo. Una base válida no requiere copia optimizada idéntica.

- `1902_math_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +71.30%; base: `1902_math.cpp`.

`1902_math_optimized.rs`. Procesa cada encuentro por separado. Guarda el doble de su tiempo como el entero exacto start+duration+opponent_start e imprime el cociente y .0 o .5. No necesita redondeo de coma flotante, lista de encuentros ni toda la salida: O(N) tiempo y O(1) espacio auxiliar. Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `1902_math.rs`: tiempo 0.015 s → 0.046 s; memoria 228 KB → 56 KB.

## Notas por lenguaje

Con L bytes de entrada, todas tardan O(L+n) y usan O(1) estado aritmético por encuentro. C++/Go leen y escriben por flujo: espacio de trabajo O(1) para tokens normales de longitud acotada. Go lee cada token como texto y usa strconv.Atoi decimal explícito: fmt.Fscan sobre un entero interpreta cero inicial como prefijo octal. Esta corrección pequeña conserva la fórmula sencilla. Python/Rust retienen entrada completa tokens/String: espacio total conservador O(L+n); Java lee por flujo pero acumula O(n) texto de salida. Rust compacto usa C getchar/putchar y estado fijo de dígitos, sin lista completa de entrada/salida. Los sufijos exactos .0/.5 son tan válidos como seis decimales. Numerador entre 721 y 2599: sin desbordamiento ni redondeo. Leer exactamente n entradas; t es duración. En Go, B es la longitud máxima de token numérico en bytes: cadena temporal/búfer del lector ocupan O(B) si no se acota el relleno; para números canónicos B es constante. La fila Go da esa cota general.

Los [criterios comunes](../../RATING_CRITERIA.md) usan top diez/top 15% del grupo elegido; con 1–10 rivales de compilador exacto se usa referencia seleccionada. Primero se excluyen tiempos ajenos menores de 0.015 s. Memoria propia estrictamente menor de 1024 KB implica solo tiempo; si no, ambas métricas. Sin exención por mejora del 30% ni primer puesto separado.

El grupo completo guardado de C++ tiene 80 rivales actuales: ambas versiones tiempo 1/81. Java 96, tiempo 10/97; Python 48 registros actuales (30 CPython 3.12, 18 PyPy 3.10), tiempo 5/49. Todas están bajo 1024 KB y pasan por tiempo. Rust no tiene rivales actuales y recurre explícitamente a dos Rust 1.25; base 1/3 y compacto 3/3 pasan top diez ordinario por tiempo. Go tiene dos exactos Go 1.14: se elige el SEGUNDO #10802635, 0.031 s / 1020 KB, límites 0.046 s (un paso del reloj) y 1173 KB. El histórico #11291222, 0.031 s / 1104 KB, pasa ambas; rango descriptivo 1/3 no sustituye prueba de referencia.

La fila Go conserva el par Accepted histórico. La revisión decimal está comprobada localmente pero necesita nuevo Accepted para sus bytes exactos; no se le asignan mediciones viejas. Los otros seis fuentes y todos los pares compilador/ID/tiempo/memoria siguen intactos. Son posiciones guardadas, no ranking en vivo.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1902_math.cpp](1902_math.cpp) | G++ 13.2 x64 | math | O(L+n) time; O(1) space | AC | 0.015 s | 432 KB | 11304061 |
| [1902_math.go](1902_math.go) | Go 1.14 x64 | math | O(L+n) time; O(B) space | AC | 0.015 s | 1108 KB | 11333027 |
| [1902_math.java](1902_math.java) | Java 1.8 | math | O(L+n) time; O(n) space | AC | 0.109 s | 444 KB | 11304348 |
| [1902_math.py](1902_math.py) | Python 3.12 x64 | math | O(L+n) time/space | AC | 0.078 s | 336 KB | 11291224 |
| [1902_math.rs](1902_math.rs) | Rust 1.75 x64 | math | O(L+n) time/space | AC | 0.015 s | 228 KB | 11291229 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1902_math_optimized.cpp](1902_math_optimized.cpp) | G++ 13.2 x64 | math | O(L+n) time; O(1) space | AC | 0.015 s | 124 KB | 11304349 |
| [1902_math_optimized.rs](1902_math_optimized.rs) | Rust 1.75 x64 | math | O(L+n) time; O(1) space | AC | 0.046 s | 56 KB | 11324873 |
