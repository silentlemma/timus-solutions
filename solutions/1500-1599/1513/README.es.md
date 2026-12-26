# 1513. La fábula del limón

[Timus 1513](https://acm.timus.ru/problem.aspx?space=1&num=1513) · dificultad 381 · dp

Problema original de Nikita Rybak, Ilya Grebnov y Dmitry Kovalioff, de Timus Top Coders: Third Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un texto usa la palabra «limón» N veces (1 ≤ N ≤ 10000). Algunas pueden
cambiarse por «plátano» para que no haya más de K limones seguidos
(0 ≤ K ≤ N). Hay que contar exactamente las maneras de hacerlo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La única línea contiene los enteros N y K.

## Salida

El número de maneras.

## Evaluación

Las pruebas comparan todo el texto ignorando solo blancos finales. Emita un entero decimal no negativo exacto, sin módulo, blancos iniciales ni tokens adicionales.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 2
```

Salida:

```
44
```

## Solución

Sea a[i] el número de líneas de i palabras sin rachas de más de K
limones. Una línea válida de i palabras es una línea válida de i − 1
palabras más una palabra, limón o plátano, lo que da 2·a[i − 1], salvo
las líneas en que el nuevo limón forma una racha de exactamente K + 1:
esas son una línea válida de i − K − 2 palabras, un plátano y K + 1
limones, así que a[i] = 2·a[i − 1] − a[i − K − 2] para i > K, con
a[−1] = 1 para la línea de solo limones, y a[i] = 2^i para i ≤ K. No
hay módulo, así que los números son enteros grandes; Python, Go y Java
los tienen, y C++ y Rust usan cifras en base 10⁹. `O(N²)` operaciones
con cifras en el peor caso.

Detalles a tener en cuenta:

- la respuesta es exacta y llega a 2^10000, unas 3000 cifras (pruebas
  04, 07);
- con K = 0 queda una sola línea de plátanos (prueba 05);
- con K = 1 salen números de Fibonacci (prueba 06);
- la resta necesita la línea de i − K − 2 palabras aunque sea de −1
  palabras, el caso de K + 1 limones seguidos (prueba 01, gen3).

Sea D la longitud máxima de un contador en miembros de tamaño fijo: D = O(N), pues cada cuenta es como máximo 2^N. Las bases guardan N+2 cuentas: O(N·D) miembros, no O(N) bytes; la recurrencia cuesta O(N·D) operaciones sobre miembros. Los circulares Go/Java/Rust retienen R = min(K+2, N−K) cuentas antiguas más valores actual/temporal: O((R+1)·D) miembros y O(R) cabeceras. La salida guarda O(D) dígitos/caracteres; entrada retenida se cuenta aparte. Con N=10000 hay como máximo335miembros base10^9 y R≤5001. Para K=N, Rust reserva cero historial pero nunca lo indexa: no ejecuta las ramas de resta ni guardado. Go y Java tratan K=0 y K=N directamente; Rust conserva la recurrencia válida. Son cotas peores; K=0 mantiene cuentas iguales a uno.

## Soluciones optimizadas

Las versiones en Go y Rust usan la misma recurrencia y guardan los valores anteriores en un búfer circular. Después de restar un valor, se puede reutilizar su posición. Solo se guardan los valores que se usarán antes de terminar la secuencia, con un máximo de min(K + 2, N − K) posiciones. Go actualiza el entero grande en el mismo objeto. Rust guarda los bloques en enteros de 32 bits y alterna dos búferes para valores consecutivos. El historial circular reduce el almacenamiento de enteros grandes. Los envíos actuales de Go empatan en tiempo mostrado y usan menos memoria; el de Rust también muestra menos tiempo.

En la instantánea de comparación anterior, las implementaciones base C++ básico, Java básico, Python básico cumplían la regla de inclusión del 15% superior o de las diez primeras posiciones en ambas métricas. Sus mediciones se conservan en la tabla de versiones sencillas.

Guardar en un búfer circular únicamente los recuentos BigInteger que aún necesita la recurrencia. Los envíos actuales de Java muestran menos tiempo y memoria con el búfer circular; las tablas contienen las mediciones de cada envío.

## Notas por lenguaje

C++ y Python básicos también aportan sus implementaciones admisibles. Java básico separado se conserva por claridad y Java optimizado proporciona la cobertura admisible. Rust no tiene rivales elegibles ni tras recurrir a compiladores anteriores; su fuente optimizada tiene una revisión explícita del algoritmo ligada a los archivos exactos frente a la referencia C++ Accepted. Su puesto numérico sigue desconocido y no se inventa. Las mediciones permanecen emparejadas con su fuente Accepted exacta. La cobertura rápida retenida cumple los [criterios comunes](../../../docs/RATING_CRITERIA.md).

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1513_dp.cpp](1513_dp.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.031 s | 14820 KB | 11345744 |
| [1513_dp.go](1513_dp.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.031 s | 9976 KB | 11345745 |
| [1513_dp.java](1513_dp.java) | Java 1.8 | dp | O(N^2) | AC | 0.156 s | 12780 KB | 11345747 |
| [1513_dp.py](1513_dp.py) | Python 3.12 x64 | dp | O(N^2) | AC | 0.093 s | 8128 KB | 11345749 |
| [1513_dp.rs](1513_dp.rs) | Rust 1.75 x64 | dp | O(N^2) | AC | 0.046 s | 15176 KB | 11345752 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1513_dp_optimized.go](1513_dp_optimized.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.031 s | 5652 KB | 11310357 |
| [1513_dp_optimized.rs](1513_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N^2) | AC | 0.031 s | 2564 KB | 11310364 |
| [1513_dp_optimized.java](1513_dp_optimized.java) | Java 1.8 | dp | O(N^2) | AC | 0.109 s | 7080 KB | 11324211 |
