# 1295. Ceros decimales finales mediante potencias modulares

[Timus 1295](https://acm.timus.ru/problem.aspx?space=1&num=1295) · dificultad 151 · number_theory

Problema original de Den Raskovalov, de la Novena Competición Abierta por Equipos de Programación para Escolares, 13 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

¿En cuántos ceros termina el número decimal 1ⁿ + 2ⁿ + 3ⁿ + 4ⁿ, para
1 ≤ n ≤ 300 000?

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

Un entero n, `1 ≤ n ≤ 300000`.

## Salida

La cantidad de ceros finales.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
```

Salida:

```
0
```

### Ejemplo 2

Entrada:

```
7
```

Salida:

```
2
```

## Solución

Para el mayor n la suma tiene más de 180 000 cifras, pero sus ceros
finales están limitados por la potencia de 2 que contiene. Sea
S = 1ⁿ + 2ⁿ + 3ⁿ + 4ⁿ.

- n = 1: S = 10, un cero.
- n par: 1ⁿ + 3ⁿ ≡ 1 + 1 = 2 (mod 4), y 2ⁿ, 4ⁿ son múltiplos de 4, así
  que S es divisible por 2 pero no por 4.
- n impar, n ≥ 3: 3ⁿ ≡ 3 (mod 8), luego 1ⁿ + 3ⁿ ≡ 4 (mod 8), mientras
  que 2ⁿ y 4ⁿ son múltiplos de 8; S es divisible por 4 pero no por 8.

Así que S nunca termina en tres ceros, y S mod 100 lo decide todo: dos
ceros si vale 0, un cero si termina en 0 y ninguno en otro caso. Las
cuatro potencias módulo 100 salen de la exponenciación rápida.
`O(log n)`.

De hecho la respuesta solo depende de n mod 20: 0 cuando 4 divide a n,
2 cuando n deja resto 3 módulo 4 o 5 módulo 20, y 1 en los demás
casos. Las soluciones la calculan directamente sin apoyarse en esta
tabla.

Detalles a tener en cuenta:

- un n con resto 1 módulo 4 suele dar un cero, pero n = 5, 25, … dan
  dos (pruebas 05 y 06);
- la suma completa se puede construir con enteros grandes, pero nunca
  hace falta: solo importan sus dos últimas cifras.

Los resultados se compararon con la suma exacta en enteros grandes para
todos los n hasta 3000.

Para la fórmula directa, módulo 5 la suma no es cero exactamente cuando n es múltiplo de 4: esos casos no tienen ceros finales. Un n par no múltiplo de 4 tiene exactamente un factor dos y un cero final. Para n impar≥3, al expandir 4=(5−1) y 3=(5−2) módulo 25, S≡5n(1+2^(n−1)). Si n≡3 mod4, el paréntesis es cero módulo 5; si n≡1 mod4, vale dos módulo 5 y exige n≡0 mod5, es decir n≡5 mod20. Con la cota módulo 8, exactamente esos casos impares tienen dos ceros. n=1 da uno por separado. Así se demuestra la fórmula sin secuencia de respuestas incrustada.

## Soluciones optimizadas

Java sustituye potencias modulares por la fórmula demostrada: cero si n mod4=0, dos si n mod4=3 o n mod20=5, uno en otro caso. Entrada decimal directa y bytes constantes evitan Scanner y formato general. Aritmética y estado O(1), más lectura O(I). El adaptador modular con búfer anterior se archiva en privado con comentarios; permanece el algoritmo modular Scanner legible.

Python conserva la prueba módulo 100 y calcula directamente las tres potencias modulares incorporadas en vez de un generador de bases. Vacía salida antes de salir directamente. Mantiene O(log n) trabajo modular acotado y O(1) estado, más entrada; no construye potencias enormes ni mejora la complejidad asintótica. Su CPython elegido tarda menos pero usa más memoria que la base, ambos bajo el umbral de exención. Go conserva potencia modular, cambiando fmt por conversión decimal y búfer de salida reutilizable, con los pequeños bytes de entrada completos. Su pareja empata tiempo y reduce memoria. Los costes corresponden a programas completos y entornos indicados.

## Notas por lenguaje

La auditoría numérica admite C++/Rust básicos y Java/Go/CPython optimizados conservados. Go/Java/Python básicos permanecen por legibilidad sin exigirles clasificación rápida. Las filas actuales contienen Accepted de fuentes exactas sin mezclar entornos históricos. La admisión sigue los [criterios compartidos](../../RATING_CRITERIA.md), con parejas de medidas de cada fuente y entorno. Para un candidato estrictamente por debajo de 1024 KB se compara solo tiempo. Las bases se conservan por corrección y legibilidad; una base admisible cubre su familia sin duplicado. Distintos entornos y un solo tic no demuestran una aceleración algorítmica causal.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1295_number_theory.cpp](1295_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(log n) | AC | 0.015 s | 128 KB | 11284634 |
| [1295_number_theory.go](1295_number_theory.go) | Go 1.14 x64 | number_theory | O(log n) | AC | 0.031 s | 1080 KB | 11284638 |
| [1295_number_theory.java](1295_number_theory.java) | Java 1.8 | number_theory | O(log n) | AC | 0.125 s | 1600 KB | 11284648 |
| [1295_number_theory.py](1295_number_theory.py) | Python 3.12 x64 | number_theory | O(log n) | AC | 0.093 s | 464 KB | 11284644 |
| [1295_number_theory.rs](1295_number_theory.rs) | Rust 1.75 x64 | number_theory | O(log n) | AC | 0.046 s | 240 KB | 11284651 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1295_math_optimized.java](1295_math_optimized.java) | Java 1.8 | math | O(1) arithmetic/storage + decimal input | AC | 0.078 s | 340 KB | 11327403 |
| [1295_number_theory_optimized.py](1295_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(log n) | AC | 0.062 s | 660 KB | 11327024 |
| [1295_number_theory_optimized.go](1295_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(log n) | AC | 0.031 s | 932 KB | 11331007 |

