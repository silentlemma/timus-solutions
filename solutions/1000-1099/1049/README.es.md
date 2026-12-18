# 1049. La última cifra del número de divisores de un producto

[Timus 1049](https://acm.timus.ru/problem.aspx?space=1&num=1049) · dificultad 249 · number_theory

Problema original de Stanislav Vasiliev, del concurso universitario de programación de la Universidad Estatal de los Urales, 25 de marzo de 2000.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan diez enteros `a1 … a10`, cada uno de 1 a 10000. Halla la última
cifra del número de divisores positivos del producto `a1 · … · a10`.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

Diez enteros, uno por línea.

## Salida

Una cifra: la última cifra del número de divisores.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
12
18
5
1
1
1
1
1
1
1
```

Salida:

```
2
```

### Ejemplo 2

Entrada:

```
1
1
1
1
1
1
1
1
1
1
```

Salida:

```
1
```

## Solución

Si `P = p1^e1 · p2^e2 · … · pk^ek`, un divisor de `P` elige cada
exponente de forma independiente entre `0` y `ei`, así que `P` tiene
`(e1 + 1)(e2 + 1)…(ek + 1)` divisores.

El producto puede tener 40 cifras, pero no hace falta: se factoriza cada
número por división de prueba hasta su raíz cuadrada (como mucho 100
pasos), se suman los exponentes de los primos iguales y se multiplican los
`(e + 1)` módulo 10. `O(10 · √10000)`.

Las bases guardan O(D) registros de primos/exponentes, donde D es el
número de factores distintos en C=10 entradas, no un arreglo de V=10000.
Los seis primos menores multiplican 30030: cada entrada aporta como mucho
cinco primos distintos, D≤5C. C++ usa mapa ordenado y las otras bases,
mapas hash. Python/Rust también guardan O(I) entrada, siendo I su longitud.
Estos costes de espacio son distintos del trabajo de división.

Detalles a tener en cuenta:

- los exponentes deben sumarse sobre los diez números antes del `+ 1`:
  `2 · 2` tiene 3 divisores, no `2 · 2`;
- un factor primo mayor que la raíz cuadrada queda tras la división de
  prueba y también cuenta;
- la última cifra puede ser 0 (48 = `2^4 · 3` tiene 10 divisores).

## Soluciones optimizadas

Java elimina un factor de los diez residuos antes de usar su exponente. Cuando el cuadrado del siguiente divisor supera el residuo máximo, los residuos mayores que uno son primos. Se agrupan los iguales. Solo un exponente definitivo permite detenerse si la última cifra es cero. Con C = 10 y V = 10000 se tarda O(C√V+C²) y se usa O(C) espacio.

Las cuatro variantes acumulan los exponentes de cada primo antes de multiplicar los conteos incrementados en uno módulo diez. Go prueba el dos y después solo candidatos impares para cada número. Rust prueba todos los enteros desde dos. Al llegar a un compuesto, sus factores primos menores ya se han eliminado del residuo. En ambos recorridos, cuando el cuadrado del candidato supera al residuo, todo residuo mayor que uno es primo.

Go guarda los exponentes en bytes y mantiene una lista de los primos encontrados. El máximo exponente es 10 × 13 = 130. El producto de los seis primos más pequeños es 30030, así que cada entrada aporta como máximo cinco primos distintos. Los arreglos requieren O(V) de espacio e inicialización y la factorización cuesta O(C√V).

CPython extrae las potencias de dos con el bit inferior activo, elimina los tres y prueba 6k±1. El diccionario de exponentes usa como máximo O(C log V) entradas.

## Notas por lenguaje

La versión optimizada de Rust lee cada número mediante la biblioteca de C y acumula los exponentes en un arreglo de bytes. Un mismo primo aparece a lo sumo 130 veces entre las diez factorizaciones. Se recorren los V+1 contadores y se multiplica el resultado por cada contador más uno, módulo diez. Se requieren O(C√V+V) de tiempo y O(V) de espacio. Rust igualó el tiempo de la versión básica con menos memoria. Go y Java mejoraron ambas medidas. CPython fue más rápido pero utilizó más memoria que la versión básica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1049_number_theory.cpp](1049_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(10 · √10000) | AC | 0.015 s | 184 KB | 11278665 |
| [1049_number_theory.go](1049_number_theory.go) | Go 1.14 x64 | number_theory | O(10 · √10000) | AC | 0.031 s | 1108 KB | 11278667 |
| [1049_number_theory.java](1049_number_theory.java) | Java 1.8 | number_theory | O(10 · √10000) | AC | 0.140 s | 3880 KB | 11278675 |
| [1049_number_theory.py](1049_number_theory.py) | Python 3.12 x64 | number_theory | O(10 · √10000) | AC | 0.078 s | 456 KB | 11278673 |
| [1049_number_theory.rs](1049_number_theory.rs) | Rust 1.75 x64 | number_theory | O(10 · √10000) | AC | 0.015 s | 416 KB | 11278679 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1049_number_theory_optimized.go](1049_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(C sqrt(V)+V) time; O(V) space | AC | 0.015 s | 308 KB | 11328262 |
| [1049_number_theory_optimized.java](1049_number_theory_optimized.java) | Java 1.8 | number_theory | O(C sqrt(V)+C^2) time; O(C) space | AC | 0.078 s | 332 KB | 11342306 |
| [1049_number_theory_optimized.py](1049_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(C sqrt(V)) time; O(C log V) prime records | AC | 0.062 s | 556 KB | 11342247 |
| [1049_number_theory_optimized.rs](1049_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(10√M+M), M=10000 | AC | 0.015 s | 56 KB | 11342274 |
