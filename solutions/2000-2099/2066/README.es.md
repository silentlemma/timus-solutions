# 2066. El menor valor con tres números

[Timus 2066](https://acm.timus.ru/problem.aspx?space=1&num=2066) · dificultad 28 · bruteforce

Problema original de Kirill Borozdin, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Tres enteros no negativos pueden escribirse en cualquier orden con uno
de los signos +, − o × entre cada dos vecinos; la multiplicación va
primero y no hay paréntesis ni menos unario. Hallar el menor valor
posible de una expresión así. Los límites son 1 segundo y 64 MB.

## Entrada

Los números a ≤ b ≤ c, 0 ≤ a, cada uno en su línea, c ≤ 100.

## Salida

El menor valor.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
4
7
```

Salida:

```
-26
```

## Solución

Hay como máximo 6 órdenes y 9 pares de signos, así que los programas prueban
hasta 54 expresiones. Se evalúa x op₁ y op₂ z con la precedencia usual: si
solo el segundo signo es ×, primero se calcula y × z; si no, se va de
izquierda a derecha.

La búsqueda siempre termina con la misma forma: el menor número menos el
mayor de b + c y b × c, es decir, a − max(b + c, b × c). Restar al menor
número tanto como sea posible es lo mejor, y b + c supera a b × c solo
cuando uno de ellos es 0 o 1. Comprobar las 176 851 entradas confirma la
fórmula, pero la búsqueda directa no necesita ninguna demostración.

En el ejemplo propio 2-4*7=-26, frente a 2-4-7=-9; gana el candidato con producto.

**Python: alternativa matemática básica.** Sustituye la enumeración de permutaciones y operadores por dos expresiones. Para a<=b<=c no negativos, el mínimo aditivo es a-b-c. Si se resta un producto, conviene incluir los dos mayores, dando a-b*c; productos positivos y otras posiciones mixtas no mejoran a ambos candidatos. Devuelve el mínimo. Tiempo y espacio O(1). El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia. Es una alternativa matemática básica. Su ejecución registrada con PyPy usa menos memoria y más tiempo que la enumeración con CPython; los distintos intérpretes impiden atribuir ese compromiso únicamente al algoritmo.

## Soluciones optimizadas

La solución optimizada en Java analiza los números byte a byte desde `System.in` en lugar de usar `Scanner`. Los bucles de operadores también reutilizan un arreglo estático de caracteres, evitando conversiones repetidas de una cadena con toCharArray.

**Rust.** En lugar de enumerar seis órdenes y nueve pares de operadores como Rust sencillo, devuelve min(a-b-c,a-b*c) para la entrada no negativa ya ordenada. Sin producto, restar ambos mayores es mínimo. Restar un producto se minimiza con a-b*c: cambiar el primer a por b aumenta (b-a)(1+c), y análogamente para c. Un producto no negativo menos un operando es al menos -c, mientras a-b-c<=-c; las expresiones con términos no negativos tampoco mejoran ambos candidatos. Así se cubren todos los signos. Cambia read_to_string de la base por read_to_end y sigue conservando todos los I bytes; convierte directamente dígitos de slices prestados, frente a String/análisis general/Vec numérico de la base. Formatea un solo resultado firmado en 64 bytes de pila y usa write_all bloqueado, frente a println. Con #![no_main], la entrada C invoca el solucionador, vacía Rust stdout y devuelve 0. Aritmética O(1); lectura y retención de texto arbitrario O(I), aunque tres números canónicos tienen tamaño acotado. Un tick no aísla los efectos de fórmula, I/O o entrada ni prueba aceleración causal.

Comparaciones registradas: Java: menos tiempo y memoria; Rust: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

Las versiones con fórmula de Python y Rust difieren de la enumeración legible: aprovechan la entrada ordenada y no negativa para reducir la respuesta a dos expresiones. Java conserva la enumeración y cambia el analizador numérico. La memoria de entrada se cuenta aparte del estado aritmético constante.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2066_bruteforce.cpp](2066_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 176 KB | 11303806 |
| [2066_bruteforce.go](2066_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1080 KB | 11294375 |
| [2066_bruteforce.java](2066_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.140 s | 1584 KB | 11303807 |
| [2066_bruteforce.py](2066_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.078 s | 532 KB | 11294380 |
| [2066_bruteforce.rs](2066_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.046 s | 224 KB | 11303808 |
| [2066_math.py](2066_math.py) | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 212 KB | 11334957 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2066_bruteforce_optimized.java](2066_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(1) | AC | 0.093 s | 400 KB | 11303798 |
| [2066_math_optimized.rs](2066_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 156 KB | 11334939 |
