# 1924. Un juego de signos con paridad invariable

[Timus 1924](https://acm.timus.ru/problem.aspx?space=1&num=1924) · difficulty 39 · math

Problema original de folclore, del concurso regional por equipos de programación de los Urales de 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1924_math_optimized.cpp` — #11335447, 0.015 s / 104 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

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

El archivo intacto seleccionado `1924_math_optimized.py` tiene Accepted exacto CPython 3.12 #11327041:0.078 s/684 KB. Grupo actual Python completo guardado: tiempo 4/125;684 KB estrictamente bajo 1024 KB permite solo tiempo y pasa criterio común. No hay meta aparte ni asterisco real en la fila. PyPy 3.10 anterior #11325078 es OTRO par:0.125 s/192 KB; antiguas observaciones de ahorro se refieren a él. Frente a base CPython 0.093 s/396 KB, seleccionado CPython 0.078 s/684 KB usa más memoria y menos tiempo mostrado. No aísla una causa de la diferencia temporal.

**Mediciones históricas anteriores al reenvío de comentarios.** La solución optimizada en C++ lee con `scanf` e imprime con `puts` en
lugar de `iostream`: 116 KB en lugar de 380 KB. La fórmula es la
misma.

La solución optimizada en Java analiza el número byte a byte desde
`System.in` en lugar de usar `Scanner`: 336 KB en lugar de 1616 KB. Tiempos medidos base 0.125 s y alternativa 0.109 s, no iguales; una sola pareja no prueba aceleración causal.

`1924_math_optimized.py` usa período cuatro: n mod 4 en{0,3} significa black, misma invariancia con aritmética constante para n<=50. Lee TODA la entrada con open(0,"rb",buffering=0).read(), imprime, vacía stdout y llama os._exit(0). Open sin buffer no convierte .read() en lectura incremental; memoria incluye bytes completos. Cambia finalización del proceso, no algoritmo; beneficio temporal/de memoria no es portable. Distinguir PyPy histórico 192 KB y CPython elegido 684 KB. Base de suma triangular intacta.

Comparación histórica PyPy con `1924_math.py`: tiempo 0.093→0.125 s; memoria 396→192 KB. CPython seleccionado: tiempo 0.093→0.078 s; memoria 396→684 KB. Cada extremo conserva la pareja de una ejecución real.


`1924_math_parsing_optimized.go`. Se lee el entero acotado con un pequeño autómata y se clasifica su residuo módulo cuatro. Equivale a comprobar la paridad de la suma triangular sin multiplicación ni análisis numérico general. Se escribe la respuesta completa antes de salir.

Este código exacto tiene su propio Accepted y cumple los [criterios compartidos](../../RATING_CRITERIA.md). El tiempo y la memoria siguientes proceden de una misma ejecución; las mediciones repetidas pueden variar. Se conservan las versiones sencillas y optimizadas distintas existentes.

Accepted #11329532 (Go 1.14 x 64): **0.015 s / 276 KB**.

## Notas por lenguaje

Cambiar cualquier signo altera un número par 2 x: TODAS las expresiones finales comparten paridad, sin efecto de estrategia/orden. n<=50 implica producto≤2550 y suma≤1275, seguros en 32 bits. Independientemente sirven contar términos impares o todos los totales con signos; n=1 sin turnos sigue grimy.

Entrada canónica de una/dos cifras: tiempo/aritmética/memoriaO(1). Con L bytes arbitrarios y B token numérico máximo, tiempo acotado O(L). Ambos Python y Rust guardan entrada completa: O(L) espacio; Go básico revisado guarda tokenB y bufio fijo, Scanner Java tiene cota conservadora O(L). C++/Java byte/Go incremental usan buffers fijos y O(1) estado. Go rápido lee 256 bytes hasta primer entero, prueba n&3, completa palabra≤6 bytes mediante escrituras parciales y syscall.Exit(0), sin retener L entero. Difiere I/O, no juego; open sin buffer seguido de.read() aún lee todo.

Go sencillo ahora lee cadena y strconv.Atoi decimal. fmt.Fscan entero deducía octal: n 9 como 0009 daba black en vez de grimy. Solo cambia lectura, suma sencilla conservada. #11291530 y métricas son Accepted HISTÓRICO; bytes nuevos requieren Accepted propio. Otros ocho fuentes, pares compilador/ID/tiempo/memoria y marcas intactos. Java/Python básicos lentos se conservan didácticos con alternativas; Rust básico ya cubre rápido sin copia.

[Política común](../../RATING_CRITERIA.md): top diez/top 15% todas;1..10 rivales exactos sustituyen puestos por referencia y paso. Ajenos ESTRICTAMENTE bajo 0.015 s se EXCLUYEN antes de elegir grupo; solo tiempo propio menor se fija en 0.015. Empates comparten puesto; memoria propia estrictamente bajo 1024 KB solo tiempo. Sin primer lugar aparte ni exención 30%. Instantáneas 18/20 noviembre son históricas; abajo grupos completos guardados, no puestos vivos.

C++ 266 actuales tras 519 exclusiones, ambos tiempos 1/267 pasan solo tiempo. Java 538, rápido 64/539 pasa top 15% corte 81, no top 10;336 KB ignorados. Base 279/539 y memoria 237/539 fallan. Python 124 actuales(90 CPython,34 PyPy): elegido 4/125 pasa solo tiempo,684 KB ignorados; base 41/125 falla tiempo y queda legible. PyPy anterior 110/125 y 2/125 son puestos descriptivos históricos, no fila elegida ni otro criterio. Go SIETE exactos 1.14: TERCERO #10517462,0.015 s/1024 KB, límites 0.031 s/1177.60 KB cuando memoria aplica; base histórica 0.031 s/1100 KB pasa AMBAS antes de cambiar bytes, rápida 0.015 s/276 KB solo TIEMPO. Rust DOS exactos 1.75: SEGUNDO #11199614,0.046 s/108 KB, límite 0.062 s; propia 0.031 s/236 KB pasa solo TIEMPO. Puestos descriptivos no reemplazan referencias exactas.

Ejemplos propios 9 y 28 suman 45 y 406. Los 50 valores canónicos cubren TODO el dominio finito, incluidos el caso sin turnos n=1 y n=4, de residuo 0 módulo 4: cobertura exhaustiva, no una copia adicional de ejemplo. Nuevo 51 prueba 0009 cruzando buffers. Pruebas independientes propagan TODOS los totales con signos y resuelven juego literal por minimax eligiendo cualquier hueco para n pequeño, sin fórmula ni módulo cuatro. Salida por texto de tokens: espacios flexibles, mayúsculas/grafía exactas.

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
