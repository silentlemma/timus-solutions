# 1554. Funciones multiplicativas

[Timus 1554](https://acm.timus.ru/problem.aspx?space=1&num=1554) · dificultad 639 · number_theory

Problema original del Novosibirsk SU Contest en el campus de Petrozavodsk, septiembre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados los N primeros valores (N ≤ 10⁴) de una función multiplicativa F
con valores módulo 2007, hay que hallar los N primeros valores de su
inversa G para la convolución de Dirichlet,
(F * G)(n) = Σ F(n/d)·G(d) sobre los divisores d de n, que debe valer 1
en n = 1 y 0 en el resto.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

Primero1 ≤ N ≤10000, luego N enteros F(1),…,F(N) entre0 y2006. Representan una función multiplicativa módulo2007: F(1)=1 y F(ab)=F(a)F(b) módulo2007 si gcd(a,b)=1. Emita residuos en0…2006.

## Salida

G(1), …, G(N) en una línea.

## Evaluación

Las pruebas comparan todo el texto quitando solo blancos finales. Emita N residuos enteros en una línea separados por un espacio. Blancos iniciales, separadores internos alterados o tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
1 2 3 4 5 6 7 8
```

Salida:

```
1 2005 2004 0 2002 6 2000 0
```

## Solución

En n = 1 la condición dice F(1)·G(1) = 1. Para n > 1 da
F(1)·G(n) = −Σ F(n/d)·G(d) sobre los divisores propios d de n, todos
menores que n. Una F multiplicativa tiene F(1) = 1; aun así las
soluciones dividen por F(1) mediante su inverso módulo 2007, lo que no
cuesta nada.

Así que G se rellena en orden creciente, como una criba: en cuanto se
conoce G(d), se suma F(k)·G(d) al acumulador de cada múltiplo d·k ≤ N
con k ≥ 2; cuando el bucle llega a n, su acumulador ya tiene la suma
completa sobre los divisores propios. Son O(N log N) pasos,
unos 10⁵. Los resultados se comprobaron directamente con la definición.

Detalles a tener en cuenta:

- 2007 = 9·223 no es primo, así que −1 es 2006 y los inversos requieren
  el algoritmo de Euclides extendido o una función de biblioteca;
- la inversa de 1 en todas partes es la función de Möbius (prueba 01),
  la de la identidad n·μ(n) (prueba 03) y la de la función de Liouville
  |μ| (prueba 04).

Todos usan O(N) celdas numéricas para función, inversa y/o sumas pendientes. Python sencillo no reduce cada actualización: acc[d*k] += F(k)*G(d), y solo reduce G(d) al calcularlo. Sus celdas pueden superar2006; enteros arbitrarios las conservan exactamente. En n se suman como máximo tau(n)−1 términos ≤2006², acotados para N≤10000. Los nativos reducen cada actualización; Go/Rust/Java compactos pueden guardar residuos en16bits y calcular con tipos más anchos. Texto/tokens retenidos y respuesta acumulada añaden O(I) y O(N) bytes/referencias; la criba conserva O(N log N) trabajo aritmético bajo estas cotas.

## Soluciones optimizadas

Go, Rust y Java compactos reducen cada actualización módulo2007, de modo que valores y sumas caben en16bits; el producto usa un tipo mayor. Los coeficientes cero no aportan nada y se omiten. Este argumento de almacenamiento no corresponde al acumulador Python sencillo sin reducir, descrito arriba.

El envío de Go 11317288 tardó 0.031 s y usó 968 KB frente a 0.031 s y 1676 KB en la base.

El envío de Rust 11317290 tardó 0.015 s y usó 240 KB frente a 0.015 s y 940 KB en la base.

El envío de Java 11317291 tardó 0.109 s y usó 528 KB frente a 0.109 s y 1152 KB en la base.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321745 · Go 1.14 x64 №11322093 · Java 1.8 №11322412 · Python 3.12 x64 №11321746 · Rust 1.75 x64 №11322455.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

C++, Python y Java sencillos tienen evidencia numérica que cumple; Java compacto también. Java no es un objetivo de clasificación pendiente ni tiene asterisco. Go y Rust carecen de rivales numéricos elegibles y conservan sus marcas pendientes; sus optimizados sin cambios tienen aprobaciones cualitativas revalidadas individualmente contra C++ sencillo sin cambios. Cubren el análisis algorítmico sin inventar puestos. Cada variante conserva la recurrencia de divisores propios y sus pares Accepted exactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1554_number_theory.cpp](1554_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N log N) | AC | 0.015 s | 264 KB | 11321745 |
| [1554_number_theory.go](1554_number_theory.go) | Go 1.14 x64 | number_theory | O(N log N) | AC | 0.031 s | 1676 KB | 11322093 |
| [1554_number_theory.java](1554_number_theory.java) | Java 1.8 | number_theory | O(N log N) | AC | 0.109 s | 1152 KB | 11322412 |
| [1554_number_theory.py](1554_number_theory.py) | Python 3.12 x64 | number_theory | O(N log N) | AC | 0.109 s | 2636 KB | 11321746 |
| [1554_number_theory.rs](1554_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N log N) | AC | 0.015 s | 940 KB | 11322455 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1554_number_theory_optimized.go](1554_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(N log N) | AC | 0.031 s | 968 KB | 11317288 |
| [1554_number_theory_optimized.rs](1554_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(N log N) | AC | 0.015 s | 240 KB | 11317290 |
| [1554_number_theory_optimized.java](1554_number_theory_optimized.java) | Java 1.8 | number_theory | O(N log N) | AC | 0.109 s | 528 KB | 11317291 |

\* Accepted; Go y Rust carecen de comparación numérica elegible. Sus aprobaciones cualitativas ligadas a fuente no establecen puestos; se conservan las marcas pendientes. Java cumple el objetivo común y no lleva marca.
