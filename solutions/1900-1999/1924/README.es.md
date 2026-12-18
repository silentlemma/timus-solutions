# 1924. Un juego de signos con paridad invariable

[Timus 1924](https://acm.timus.ru/problem.aspx?space=1&num=1924) · dificultad 39 · math

Problema original de folclore, del concurso regional por equipos de programación de los Urales de 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los enteros de 1 a n están en orden. Dos equipos alternan colocando
un signo + o − en un espacio aún libre entre enteros consecutivos. El primero,
`black`, desea un resultado par; `grimy` desea uno impar. Ambos juegan
óptimamente y black empieza. Determinar quién gana. Para n=1 no hay
espacios y la expresión vale 1. Límites: 1 segundo y 64 MB.

## Entrada

Un entero n, 1≤n≤50.

## Salida

Escribir exactamente `black` si gana el objetivo par; en otro caso `grimy`.

## Evaluación

Se compara exactamente el único token, escrito en minúsculas.

## Ejemplos

```
9
```

```
grimy
```

```
28
```

```
black
```

## Solución

Cambiar el signo delante de un número x de + a − cambia el resultado en
2 x, un número par. Así que toda expresión que puedan formar los
jugadores tiene la misma paridad que 1 + 2 + … + n = n(n + 1)/2, y
ninguna jugada cambia el ganador: gana black si esta suma es par y grimy
si es impar. `O(1)`.

Detalle: con n = 1 no hay ninguna jugada, y aun así decide la paridad
de 1.

## Soluciones optimizadas

La solución optimizada en C++ lee con `scanf` e imprime con `puts` en lugar de `iostream`. La fórmula no cambia.

La solución optimizada en Java analiza el número byte a byte desde `System.in` en lugar de `Scanner`. Aplica la misma prueba de paridad.

La versión optimizada de Python usa el período de paridad cuatro: n mod 4 en {0,3} significa black. Es la misma invariancia con aritmética constante para n<=50. Lee toda la entrada con `open(0,"rb",buffering=0).read()`, imprime la palabra, vacía stdout y llama a `os._exit(0)`. Abrir sin búfer no convierte la lectura completa en incremental: el espacio incluye los bytes de entrada. Saltarse la finalización normal cambia la salida del proceso, no el algoritmo, y no garantiza ventajas portables de tiempo o memoria. Se conserva la base de suma triangular.


versión optimizada en Go. Se lee el entero acotado con un pequeño autómata y se clasifica su residuo módulo cuatro. Equivale a comprobar la paridad de la suma triangular sin multiplicación ni análisis numérico general. Se escribe la respuesta completa antes de salir.

Este código exacto tiene su propio Accepted y cumple los [criterios compartidos](../../RATING_CRITERIA.md). El tiempo y la memoria siguientes proceden de una misma ejecución; las mediciones repetidas pueden variar. Se conservan las versiones sencillas y optimizadas distintas existentes.

## Notas por lenguaje

Cambiar cualquier signo altera un número par 2 x: TODAS las expresiones finales comparten paridad, sin efecto de estrategia/orden. n<=50 implica producto≤2550 y suma≤1275, seguros en 32 bits. Independientemente sirven contar términos impares o todos los totales con signos; n=1 sin turnos sigue grimy.

Entrada canónica de una/dos cifras: tiempo/aritmética/memoriaO(1). Con L bytes arbitrarios y B token numérico máximo, tiempo acotado O(L). Ambos Python y Rust guardan entrada completa: O(L) espacio; Go básico revisado guarda tokenB y bufio fijo, Scanner Java tiene cota conservadora O(L). C++/Java byte/Go incremental usan buffers fijos y O(1) estado. Go rápido lee 256 bytes hasta primer entero, prueba n&3, completa palabra≤6 bytes mediante escrituras parciales y syscall.Exit(0), sin retener L entero. Difiere I/O, no juego; open sin buffer seguido de.read() aún lee todo.

La base Go lee el token como texto y lo convierte explícitamente en decimal con strconv.Atoi; conserva el algoritmo didáctico de suma triangular. Java y Python sencillos permanecen como versiones legibles, mientras que la base Rust sin cambios también cubre el papel rápido.

Se aplican los [criterios compartidos](../../RATING_CRITERIA.md), con referencia del mismo compilador en muestras pequeñas, margen de un tick y solo tiempo por debajo de 1024 KB. Las tablas conservan métricas emparejadas de sus Accepted respectivos.

Ejemplos propios 9 y 28 suman 45 y 406. Los 50 valores canónicos cubren TODO el dominio finito, incluidos el caso sin turnos n=1 y n=4, de residuo 0 módulo 4: cobertura exhaustiva, no una copia adicional de ejemplo. El nuevo caso 51 comprueba el valor 9 con ceros iniciales al cruzar el límite de recarga del búfer. Pruebas independientes propagan TODOS los totales con signos y resuelven juego literal por minimax eligiendo cualquier hueco para n pequeño, sin fórmula ni módulo cuatro. Salida por texto de tokens: espacios flexibles, mayúsculas/grafía exactas.

Los pares de las tablas registran menos tiempo y más memoria para Python optimizado. Una observación favorable no demuestra una aceleración general.

El par C++ empata tras aplicar el mínimo de tiempo compartido, y la entrega optimizada registra menos memoria. Estas observaciones justifican su papel sin demostrar una aceleración general.

Comparaciones actuales de pares con el mínimo de tiempo compartido: C++: igual tiempo de comparación con menor memoria registrada; Java: menores tiempo y memoria registrados; Python: menor tiempo registrado a costa de más memoria; Go: menores tiempo y memoria registrados. Son observaciones del proceso completo, distintas de las cotas asintóticas anteriores; no demuestran aceleraciones causales ni generales reproducibles.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1924_math.cpp](1924_math.cpp) | G++ 13.2 x64 | math | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.015 s | 380 KB | 11291523 |
| [1924_math.go](1924_math.go) | Go 1.14 x64 | math | O(L) input time, O(1) arithmetic; O(B) space | AC | 0.031 s | 1072 KB | 11333016 |
| [1924_math.java](1924_math.java) | Java 1.8 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.125 s | 1616 KB | 11291534 |
| [1924_math.py](1924_math.py) | Python 3.12 x64 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.093 s | 396 KB | 11291532 |
| [1924_math.rs](1924_math.rs) | Rust 1.75 x64 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.031 s | 236 KB | 11291542 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1924_math_optimized.cpp](1924_math_optimized.cpp) | G++ 13.2 x64 | math | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.015 s | 104 KB | 11335447 |
| [1924_math_optimized.java](1924_math_optimized.java) | Java 1.8 | math | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.109 s | 336 KB | 11303788 |
| [1924_math_optimized.py](1924_math_optimized.py) | Python 3.12 x64 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.078 s | 684 KB | 11327041 |
| [1924_math_parsing_optimized.go](1924_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.015 s | 276 KB | 11329532 |
