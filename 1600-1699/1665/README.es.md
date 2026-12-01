# 1665. La pirámide financiera del decano

[Timus 1665](https://acm.timus.ru/problem.aspx?space=1&num=1665) · dificultad 440 · number_theory

Problema original de Alex Samsonov, del Ural SU Contest en el campus de invierno de Petrozavodsk, enero de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Al final del día 1 hay una solicitud sobre la mesa. Cada día siguiente
el número de solicitudes se multiplica por un factor entero que es 2 o
un impar mayor que 1, quizá distinto cada día. El dinero solo se paga
en un día par y solo si esa tarde hay exactamente N solicitudes. Para
cada N hay que decidir si esto puede ocurrir.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

T (1 ≤ T ≤ 100) y luego T números N (1 ≤ N ≤ 2²⁵ − 1).

## Salida

`YES` o `NO` para cada N.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
1
2
4
8
6
18
12
30
```

Salida:

```
NO
YES
NO
YES
NO
YES
YES
YES
```

## Solución

El día d la cantidad es un producto de d − 1 factores y d debe ser par,
así que la pregunta es si N es producto de un número impar de factores,
cada uno 2 o un impar mayor que 1. Sea N = 2ᵃ · r con r impar. Solo los
factores 2 aportan doses, así que hay exactamente a factores iguales a 2
y los factores impares multiplican r.

- Si r = 1, hay exactamente a factores: `YES` cuando a es impar (N = 1
  es el día 1 y nunca se paga).
- Si a es par y r > 1, los a doses y el propio r dan a + 1 factores, un
  número impar: `YES`.
- Si a es impar, r debe partirse en un número par de factores impares
  mayores que 1, lo que es posible exactamente cuando r no es primo (dos
  factores, o más si hace falta): `YES` si r es compuesto, `NO` si es
  primo.

La primalidad se comprueba dividiendo por impares hasta √r, a lo sumo
unos 2900 divisores. `O(T · √N)`.

Detalles a tener en cuenta:

- N = 1 y N = 2ᵃ con a par son `NO`; 2ᵃ con a impar es `YES` (prueba 02);
- una potencia de dos de exponente impar por un primo es `NO` (6 en el
  ejemplo, 2²³ · 3 en la prueba 03).

La verificación local propaga desde 1 todas las paridades alcanzables del número de factores usando cada multiplicador permitido para todo N≤10000, sin quitar doses ni clasificar primalidad. En el límite superior se prueban potencias de dos, primos grandes, cuadrados primos y partes impares compuestas. Se vincula a fuentes actuales intactas; las métricas del juez siguen siendo las filas Accepted.

## Soluciones optimizadas

`1665_number_theory_optimized.java`. Conserva la clasificación por paridad del número de factores. Cuenta doses con numberOfTrailingZeros y desplaza para obtener la parte impar. Resuelve potencias puras de dos, exponente par y divisibilidad por 3; solo el caso restante necesita división tentativa. Recorre 6 k-1/6 k+1 con pasos 2,4 y divisor<=odd/divisor, sin cuadrado. Misma decisión, no test probabilístico. Para N positivo hasta 2^25-1, peor tiempo O(T sqrt N), estado O(1) y búferes; añade cada respuesta al búfer de bytes y hace flush al final, sin StringBuilder global.

Frente a `1665_number_theory.java`: tiempo 0.14 s → 0.093 s; memoria 420 KB → 508 KB.

Go mantiene la clasificación por paridad de factores y criba los primos impares una vez por lote. Solo prueba primalidad cuando el exponente de dos es impar: ya se quitó al menos un 2, dejando un impar menor que 2²⁴ y raíz menor que R=4096. Todo resto compuesto tiene un divisor primo en la lista. La prueba p²≤resto incluye cuadrados de primos. Las potencias puras de dos se tratan antes; una solicitud el primer día sigue dando NO. Criba y primos de 16 bits usan O(R), con O(R log log R+T·π(R)) trabajo. Se sustituye fmt por manejadores estándar. Se conservan las bases; Java necesita el optimizado, según se detalla abajo.

C++/Python didácticos ya cubren sus familias sin copias optimizadas idénticas. Java sencillo se conserva por corrección y explicación; cubre el ranking el optimizado. Ambos Rust pasan con el tick actual. Las decisiones concretas aparecen en las notas por lenguaje.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1665_number_theory_optimized.rs`. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

Accepted #11328584 (Rust 1.75 x64): **0.015 s / 216 KB**. Comparación archivada: `1665_number_theory.rs` (Rust 1.75 x64) — 0.046 s / 192 KB (#11325612).

## Notas por lenguaje

La cobertura actual sigue los [criterios comunes](../../RATING_CRITERIA.md) y Accepted de fuente exacta. No hay admisión aparte por primer puesto ni mejora del 30%. Estrictamente bajo 1024 KB solo se compara tiempo; desde 1024 KB se exigen ambas métricas. Los empates comparten puesto. Se excluyen rivales más rápidos que 0,015 s antes de elegir grupo; nuestros tiempos menores se elevarían a 0,015 s. Con 1–10 rivales del compilador exacto se elige primera, segunda o tercera referencia para uno, dos o al menos tres rivales, con tolerancia de tick.

Cubren C++/Python didácticos, Java optimizado y cualquiera de las respectivas versiones para cada familia Go y Rust. C++ tiene puesto temporal 1/37 y Python 2/17; ambos bajo 1024 KB no necesitan rango de memoria. Java didáctico #11325559 a 0,14 s / 420 KB ocupa 12/13 en tiempo, fuera de los diez primeros y del 15%; se conserva por corrección y claridad pero no cubre el conjunto rápido. Java #11325020 a 0,093 s / 508 KB ocupa 3/13 y cubre sin exigir primer puesto. No hacen falta copias idénticas de bases que ya cumplen.

Go no tiene rival elegible en Go 1.14, pero hay uno Go 1.3 al ampliar versiones del mismo lenguaje. Se usan puestos ordinarios, no muestra vacía ni referencia exacta pequeña. Go didáctico de 1084 KB cumple ambas; su alternativa distinta con criba y 288 KB solo compara tiempo. Rust tiene un rival exacto Rust 1.75, #10814623 a 0,031 s / 236 KB: límite max(0,03565 s, tick adicional mostrado hasta 0,046 s)=0,046 s. Rust didáctico a 0,046 s / 192 KB y alternativa de parser a 0,015 s / 216 KB pasan solo tiempo. No cambian ocho fuentes, comentarios ni pares Accepted/compilador/tiempo/memoria.

### Muestra histórica: 18 de noviembre de 2026

Se conservan debajo los puestos históricos de Java. El informe usaba primer puesto para familias distintas de C++ y admisión aparte por mejora del 30%; esas reglas antiguas ya no determinan cobertura. Se aplica el mapa actual anterior.

`1665_number_theory_optimized.java`: puesto de tiempo 3/13 y de memoria 2/13 en esta muestra comparable.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1665_number_theory.cpp](1665_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T sqrt N) | AC | 0.015 s | 112 KB | 11325587 |
| [1665_number_theory.go](1665_number_theory.go) | Go 1.14 x64 | number_theory | O(T sqrt N) | AC | 0.015 s | 1084 KB | 11288647 |
| [1665_number_theory.java](1665_number_theory.java) | Java 1.8 | number_theory | O(T sqrt N) | AC | 0.14 s | 420 KB | 11325559 |
| [1665_number_theory.py](1665_number_theory.py) | Python 3.12 x64 | number_theory | O(T sqrt N) | AC | 0.078 s | 452 KB | 11325597 |
| [1665_number_theory.rs](1665_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T sqrt N) | AC | 0.046 s | 192 KB | 11325612 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1665_number_theory_optimized.go](1665_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(R log log R + T·π(R)) | AC | 0.015 s | 288 KB | 11315121 |
| [1665_number_theory_optimized.java](1665_number_theory_optimized.java) | Java 1.8 | number_theory | O(T·sqrt N) | AC | 0.093 s | 508 KB | 11325020 |
| [1665_number_theory_optimized.rs](1665_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(T sqrt N) | AC | 0.015 s | 216 KB | 11328584 |
