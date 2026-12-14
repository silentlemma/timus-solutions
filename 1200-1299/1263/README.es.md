# 1263. Porcentajes de votos por candidatura

[Timus 1263](https://acm.timus.ru/problem.aspx?space=1&num=1263) · dificultad 42 · implementation

Problema original de Den Raskovalov, de la Competición Abierta por Equipos de Programación para Escolares de la Región de Sverdlovsk, 11 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

N candidaturas (1 ≤ N ≤ 10 000) y M votantes (1 ≤ M ≤ 10 000); cada
votante elige una candidatura. Para cada una, hay que imprimir su parte
de los votos en porcentaje, con dos cifras tras el punto y el signo `%`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N y M. Cada una de las M líneas siguientes contiene un número de candidatura del 1 al N.

## Salida

Exactamente N líneas por número de candidato: línea i para candidato i, i=1..N, con 100·votes[i]/M redondeado a dos decimales y `%` inmediatamente después. Sin votos también `0.00%`. Cada cuota se redondea aparte; suma impresa no necesita ser 100%.

## Evaluación

`tests/tests.json` usa `exact`: normaliza CRLF y CR a LF al leer ambas salidas, elimina los blancos finales de cada texto completo y compara literalmente el resto. Importan saltos internos, orden, dos decimales y `%`, sin tolerancia numérica. Programas redondean el valor binary64 exacto de 100·count/M a dos cifras con mitad a par, incluidos casos límite indicados.

El caso `binary64_above_half` da un voto de 4000. El porcentaje exacto
es 0.025%, pero binary64 lo representa un poco por encima del punto medio
y la referencia imprime 0.03%. Se formatea el valor flotante almacenado,
no la fracción exacta con una regla de empate al par.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 7
1
3
3
4
3
1
3
```

Salida:

```
28.57%
0.00%
57.14%
14.29%
```

## Solución

Se cuentan los votos de cada candidatura y se imprime 100 · votos / M
con dos decimales. `O(N + M)`.

Detalles a tener en cuenta:

- las candidaturas sin votos también tienen su línea, `0.00%`
  (prueba 03);
- una parte puede terminar justo en la mitad de la última cifra
  impresa, como 1/32 = 3.125% (pruebas 04, 05). Estas soluciones
  redondean esos empates al par, como `printf` en C: 3.12%;
- N=10000 requiere salida con búfer. C++ sencillo usa stdio, Go writer con búfer; Java/Python/Rust acumulan salida. Python/Rust rápidos escriben mediante búfer sin necesitar toda cadena de salida.

I bytes de entrada, L caracteres de salida, D cantidades distintas de votos. C++/Go sencillos: N+1 contadores y búferes acotadosB, O(N+B). Java contadores/StringBuilder O(N+L+B); Python entrada dividida completa/contadores/salida unida O(I+M+N+L); Rust entrada/contadores/String de salida O(I+N+L). Python rápido contadores, D líneas cacheadas y línea actual J bytes: O(N+D+J+B), sin entrada/salida completas. Rust rápidoN+1 u16, stdin bloqueado acotado y salida 1024 bytes: O(N+B). C++ rápido reservaW=10000 fijo:10001 u 16,10001×9 bytes formateados,10001 longitudes, más dos búferes 16384, O(W+B). Inicialización estática añadeO(W); tablaO(N+M) resume conteo/salida. Línea por candidato acotada, L=O(N); lectura lineal en bytes consumidos.

## Soluciones optimizadas

Python optimizado lee los votos línea a línea mediante un generador, sin dividir toda la entrada a la vez, y formatea una sola vez cada cantidad distinta: los candidatos con la misma cantidad comparten la línea preparada. Las líneas salen una a una por `sys.stdout.write` con búfer, sin unirlas antes en una cadena de salida completa.

La versión C++ usa búferes de entrada y salida de 16 KB y contadores fijos de 16 bits. Formatea cada cantidad distinta una sola vez con `snprintf`, conservando el redondeo original en coma flotante. Usa más memoria que el envío optimizado anterior; las mediciones actuales exactas permanecen en la tabla de soluciones.

Rust optimizado analiza los números a mano desde los bytes de `stdin().lock()`, sin leer toda la entrada como cadena, cuenta votos con contadores de 16 bits y escribe mediante un búfer de 1 KB.

## Notas por lenguaje

- C++, Go, Python y Rust formatean el double directamente; los cuatro
  redondean el valor exacto del double con la mitad al par.
- `String.format` de Java redondea la mitad hacia arriba, así que Java
  toma un `BigDecimal` del mismo double y lo redondea con `HALF_EVEN`.

Comparaciones actuales de pares con el mínimo de tiempo compartido: C++: menores tiempo y memoria registrados; Python: igual tiempo de comparación con menor memoria registrada; Rust: igual tiempo de comparación con menor memoria registrada. Son observaciones del proceso completo, distintas de las cotas asintóticas anteriores; no demuestran aceleraciones causales ni generales reproducibles.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1263_implementation.cpp](1263_implementation.cpp) | G++ 13.2 x64 | implementation | O(N + M) | AC | 0.031 s | 252 KB | 11284152 |
| [1263_implementation.go](1263_implementation.go) | Go 1.14 x64 | implementation | O(N + M) | AC | 0.031 s | 1456 KB | 11284153 |
| [1263_implementation.java](1263_implementation.java) | Java 1.8 | implementation | O(N + M) | AC | 0.156 s | 5696 KB | 11284158 |
| [1263_implementation.py](1263_implementation.py) | Python 3.12 x64 | implementation | O(N + M) | AC | 0.078 s | 1948 KB | 11284154 |
| [1263_implementation.rs](1263_implementation.rs) | Rust 1.75 x64 | implementation | O(N + M) | AC | 0.015 s | 468 KB | 11284161 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1263_implementation_optimized.cpp](1263_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N + M) | AC | 0.015 s | 160 KB | 11326634 |
| [1263_implementation_optimized.py](1263_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N + M) | AC | 0.078 s | 856 KB | 11303586 |
| [1263_implementation_optimized.rs](1263_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N + M) | AC | 0.015 s | 252 KB | 11303731 |
