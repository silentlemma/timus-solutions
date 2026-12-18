# 1135. Contar los giros de reclutas cara a cara hasta que la fila se estabiliza

[Timus 1135](https://acm.timus.ru/problem.aspx?space=1&num=1135) · dificultad 160 · math

Problema original del cuarto de final de la región central de Rusia, Rybinsk, 17–18 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`1 ≤ N ≤ 30000` reclutas están en fila, cada uno mirando a la izquierda
(`<`) o a la derecha (`>`). Cada segundo, todas las parejas de vecinos
que se miran (`><`) se dan la vuelta a la vez. Cuenta los giros de
parejas hasta que nada cambia, o imprime `NO` si el proceso no termina
nunca.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero N. El resto contiene exclusivamente `<`, `>` y saltos de línea, con exactamente N símbolos de dirección en total y como máximo 255 caracteres por línea.

## Salida

Imprime el total de giros de parejas, o NO si no puede estabilizarse. La demostración siguiente prueba que NO nunca aparece con entrada válida.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
>>><<<
```

Salida:

```
9
```

## Solución

Una pareja que gira cambia `><` por `<>`. Los reclutas permanecen en sus posiciones, pero los símbolos intercambian lugares adyacentes. El potencial cuenta pares de posiciones con `>` antes de `<`. Cada posición externa conserva su contribución agregada con ambos símbolos porque su multiconjunto no cambia. Desaparece la inversión interna: el potencial disminuye exactamente uno en total, aunque puedan aparecer o desaparecer pares de personas concretas. Las parejas que giran simultáneamente son disjuntas; sus intercambios conmutan y la reducción total es su cantidad. El potencial no negativo acaba en cero: una fila estable tiene todos los `<` antes de los `>`, y toda fila inestable contiene algún `><`. La terminación está garantizada, `NO` no se necesita y el total de giros de parejas es el potencial inicial. Una pasada suma, en cada `<`, la cantidad de `>` anteriores, en O(N) tiempo.

Sea I el número de bytes leídos, con cabecera y separadores. El núcleo
cuenta N direcciones, pero leerlas cuesta O(I): trabajo completo O(I+N),
no solo O(N) si espacios o líneas vacías crecen independientemente.
C++/Go en streaming y Java/Rust optimizados usan contadores constantes
y búferes acotados; Java simple retiene una línea de longitud acotada.
Python/Rust simples y Python optimizado leen todo, con O(I) espacio
y copias split/join en Python base. Solo cuentan los primeros N símbolos.

Detalles a tener en cuenta:

- se cuentan giros de parejas, no segundos transcurridos: la prueba `01`
  tiene nueve giros de parejas en cinco segundos;
- la fila está repartida en varias líneas, quizá con alguna vacía, así
  que se leen caracteres hasta reunir `N`;
- la respuesta llega a `15000² = 2,25·10⁸`, que aún cabe en 32 bits, pero
  los contadores de 64 bits no cuestan nada;
- el orden de los giros dentro de un segundo no afecta a la cuenta.

## Soluciones optimizadas

Todas las versiones conservan el invariante de inversiones. Java usa un búfer reutilizable de cuatroKiB en lugar de BufferedReader y líneas decodificadas. Go usa256 bytes de entrada y64 de salida con syscall.Read/Write, reintentaEINTR y escrituras parciales y reconoce la lectura cero comoEOF. Rust emplea entrada/salida de caracteres del entornoC sin conservar entrada decodificada ni formatoRust. Estas tres variantes compactas tienen memoria de trabajo constante.

Python aún lee toda la entrada binaria, separa encabezado y resto y cuenta exactamenteN bytes significativos con contadores locales. Vacía la respuesta antes de os._exit(0). Reduce el cierre, pero no vuelve constante el espacio de entrada. Ninguna versión incorpora una secuencia pregenerada.

Java y Rust mejoran ambas métricas registradas; Go tiene igual tiempo mostrado y menor memoria. Python es más rápido pero usa más memoria; sus dos registros están bajo1024KB, por lo que la política solo evalúa tiempo. Las bases se conservan; compiladores y pares exactos de tiempo/memoria/envío figuran solo en las tablas.

## Notas por lenguaje

C++ y las bases Go/Rust aptas ya cubren sus familias sin copias optimizadas idénticas. Java, Go, Rust y CPython compactos tienen fuentes aptas según los [criterios compartidos](../../RATING_CRITERIA.md). Java/Python legibles siguen como bases pedagógicas aunque no alcancen el objetivo rápido. Se excluye memoria solo estrictamente bajo1024KB; en otro caso se evalúan ambas métricas.

Los programas completos necesitanO(I+N) tiempo paraI bytes de entrada. C++/Go y Java/Rust compactos transmiten con memoria acotada; Java básico retiene una línea física acotada. Python/Rust básicos y Python compacto guardan toda la entrada; Python básico también crea copias split/join. La respuesta no excede floor(N²/4)=225000000, cabe en signed32bits y pueden usarse contadores mayores.

`tests/test_turns.py` compara reproduciblemente inversiones con giros vecinos simultáneos para todas las filas de longitud1..8 y doscientas filas aleatorias con semilla de hasta300 reclutas; también verifica referencias guardadas. Las suites de compilador ejecutan aparte todos los casos generados máximos y de división en líneas.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1135_math.cpp](1135_math.cpp) | G++ 13.2 x64 | math | O(I+N) | AC | 0.015 s | 132 KB | 11279403 |
| [1135_math.go](1135_math.go) | Go 1.14 x64 | math | O(I+N) | AC | 0.031 s | 1100 KB | 11279405 |
| [1135_math.java](1135_math.java) | Java 1.8 | math | O(I+N) | AC | 0.125 s | 532 KB | 11279408 |
| [1135_math.py](1135_math.py) | Python 3.12 x64 | math | O(I+N) | AC | 0.078 s | 420 KB | 11279406 |
| [1135_math.rs](1135_math.rs) | Rust 1.75 x64 | math | O(I+N) | AC | 0.031 s | 248 KB | 11279409 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1135_math_optimized.java](1135_math_optimized.java) | Java 1.8 | math | O(I+N) | AC | 0.078 s | 364 KB | 11307457 |
| [1135_math_optimized.rs](1135_math_optimized.rs) | Rust 1.75 x64 | math | O(I+N) | AC | 0.015 s | 56 KB | 11325144 |
| [1135_math_optimized.go](1135_math_optimized.go) | Go 1.14 x64 | math | O(N+I) time; O(1) space | AC | 0.031 s | 332 KB | 11325651 |
| [1135_math_optimized.py](1135_math_optimized.py) | Python 3.12 x64 | math | O(I) time; O(I) space | AC | 0.062 s | 628 KB | 11326692 |
