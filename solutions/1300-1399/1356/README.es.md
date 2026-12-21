# 1356. Algo más fácil

[Timus 1356](https://acm.timus.ru/problem.aspx?space=1&num=1356) · dificultad 298 · number_theory

Problema original de Aleksandr Bikbaev, del Campeonato Escolar, marzo de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Para cada uno de T ≤ 20 números N, 2 ≤ N ≤ 10⁹, hay que escribir N como
suma del menor número posible de primos e imprimir esos primos.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el número de casos T (0 ≤ T ≤ 20). Cada una de las T líneas siguientes contiene un entero N.

## Salida

Para cada N, una línea con los primos. Se acepta cualquier suma con el
menor número de términos.

## Comprobación

Verificador propio (`judging: checker`): T líneas no vacías en orden, cada una con el mínimo número de primos cuya suma sea N. Acepta otras descomposiciones mínimas y separadores blancos; ignora líneas vacías. T=0 no tiene líneas de respuesta.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
11
4
21
35
42
49
9
25
```

Salida:

```
11
2 2
2 19
3 3 29
5 37
2 47
2 7
2 23
```

## Solución

- Si N es primo, basta uno.
- Si N es par, bastan dos: la conjetura de Goldbach no está demostrada,
  pero se ha comprobado mucho más allá de 10⁹. Se prueba p = 2, 3, 4, …
  hasta que p y N − p sean primos.
- Si N es impar, una suma de dos primos tiene que contener el 2, porque
  dos primos impares suman un par. Así que dos primos sirven justo
  cuando N − 2 es primo.
- Si no, hacen falta tres y bastan: se toma el mayor primo p ≤ N − 4. El
  resto N − p es par y al menos 4, y se parte en dos primos como antes.

Para N ≤ 10⁹ se usa Miller–Rabin con bases fijas 2,3,5,7. Las comprobaciones históricas informaron huecos menores que 300 y primo mínimo de Goldbach no mayor que 919 sobre 200000 pares cerca de 10⁹. La muestra no acota toda consulta. Sea g el máximo de candidatos probados en todas las ramas de una consulta: O(Tg log N) operaciones modulares, conservadoramente O(TN log N) en peor caso, contando multiplicación/resto de palabra acotada como constantes.

Estado de primalidad y hasta tres términos: O(1) palabras. C++/Go sencillos transmiten salida con búferes acotados; Java retiene O(T log N) caracteres. Python/Rust guardan entrada y respuestas, O(I+T log N) bytes para I bytes de entrada. La versión rápida de Go usa arreglos fijos de entrada de 64 y de salida de 1024 bytes, O(1) con T≤20,N≤10⁹; caben hasta 660 bytes de salida. Leer todos los bytes añade O(I).

Detalles a tener en cuenta:

- un N impar nunca se parte en dos primos impares, así que el caso con
  2 debe comprobarse aparte (`21 = 2 + 19` en el ejemplo);
- 4 = 2 + 2 es la única partición par que usa el 2 (prueba 03);
- el resto tras el mayor primo debe ser al menos 4, porque 2 no es suma
  de dos primos;
- T puede ser 0 (prueba 04).

Se comprobó que las respuestas son primos con la suma correcta y el
menor número de términos para todo N hasta 20 000 y para 2 000 N
aleatorios hasta 10⁹, y la prueba de Miller–Rabin se comparó con la
división por tanteo en 203 000 números. Las pruebas se juzgan con un
verificador que acepta cualquier suma mínima.

## Soluciones optimizadas

Go trata 4=2+2 directamente. Para pares mayores ambos primos deben ser impares, así que solo prueba impares desde 3. Si un compuesto impar no admite 2 más un primo, fija 3 y descompone el resto par N−3. Así evita buscar otro primo en orden descendente. Se conservan el argumento de existencia para el intervalo dado y la prueba de primalidad.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — menos tiempo, menos memoria.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Los productos de Miller–Rabin quedan por debajo de 10¹⁸, así que los
  enteros de 64 bits bastan en todos los lenguajes.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1356_number_theory.cpp](1356_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T·g·log N) | AC | 0.015 s | 192 KB | 11285274 |
| [1356_number_theory.go](1356_number_theory.go) | Go 1.14 x64 | number_theory | O(T·g·log N) | AC | 0.031 s | 1100 KB | 11285275 |
| [1356_number_theory.java](1356_number_theory.java) | Java 1.8 | number_theory | O(T·g·log N) | AC | 0.109 s | 516 KB | 11285277 |
| [1356_number_theory.py](1356_number_theory.py) | Python 3.12 x64 | number_theory | O(T·g·log N) | AC | 0.109 s | 664 KB | 11285276 |
| [1356_number_theory.rs](1356_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T·g·log N) | AC | 0.015 s | 224 KB | 11285279 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1356_number_theory_optimized.go](1356_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(T·g·log N) | AC | 0.015 s | 308 KB | 11311220 |
