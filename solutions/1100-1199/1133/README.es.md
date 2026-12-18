# 1133. Hallar un término de una sucesión de tipo Fibonacci a partir de otros dos

[Timus 1133](https://acm.timus.ru/problem.aspx?space=1&num=1133) · dificultad 225 · number_theory

Problema original del cuarto de final de la región central de Rusia, Rybinsk, 17–18 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una sucesión entera, infinita en ambos sentidos, cumple
`F(k + 2) = F(k + 1) + F(k)` para todo `k`. Dados `F(i)` y `F(j)` con
`i ≠ j`, halla `F(n)`. Todos los índices están en `[−1000, 1000]`, y cada
término desde el menor hasta el mayor de `i, j, n` está dentro de
`±2·10⁹`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Cinco enteros: `i`, `F(i)`, `j`, `F(j)`, `n`.

## Salida

`F(n)`.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 13 0 2 -2
```

Salida:

```
1
```

## Solución

Ordena los términos conocidos por índice, `i < j`, y toma `D=j−i`.
Sean `H(0)=0,H(1)=1` los Fibonacci ordinarios. Sustituir la recurrencia da
`F(j)=H(D−1)·F(i)+H(D)·F(i+1)`. Como `D≥1`, `H(D)>0`: la división entera
exacta determina un único siguiente término. Se avanza sumando o se
retrocede con `F(k−1)=F(k+1)−F(k)` hasta el índice pedido. Esto prueba
la reconstrucción y unicidad cuando la secuencia existe, como se garantiza.

Los nuevos archivos `math` de Python, Go y Java usan enteros de precisión
arbitraria directamente. No necesitan elegir un primo, invertir residuos
ni demostrar que el denominador es invertible; son la base didáctica
preferida en esos tres lenguajes. Con `W=max(i,j,n)−min(i,j,n)` hacen
`O(W)` operaciones con enteros de `O(W)` bits. Una cota conservadora es
`O(W²)` de tiempo en bits y `O(W)` bits auxiliares vivos, con el límite
fijo de los valores de entrada. No son operaciones de coste constante.

Las fuentes conservadas `number_theory` calculan lo mismo módulo el primo
`P=4294967291`, mayor que los `4·10⁹+1` resultados posibles. Un residuo
mayor que `P/2` representa un valor negativo. Se comprobó por recurrencia
exacta que ningún denominador Fibonacci de índices 1 a 2000 es cero módulo
`P`, por lo que vale invertir mediante Fermat. Los productos de residuos reducidos caben en 64 bits sin signo. Así se obtiene tiempo `O(W)` con enteros de tamaño fijo
y almacenamiento numérico constante, sin bibliotecas externas en C++/Rust.

Se leen cinco tokens, independientemente de los saltos de línea. Los
índices pueden estar invertidos, ser negativos, consecutivos o quedar fuera
del intervalo dado. La secuencia nula permite incluso los índices más
lejanos. Ambas formas se contrastaron con recurrencias independientes,
incluidos rangos nulos largos y consultas fuera del intervalo.

## Soluciones optimizadas

Go reconstruye con aritmética modular de ancho fijo. Java mantiene el cálculo exacto con BigInteger y termina si ambos términos conocidos son cero. Como H(D) es positivo, el término adyacente desconocido también es cero. Tanto la suma hacia delante como la resta hacia atrás producen solo ceros. Para las demás consultas se conservan la recurrencia de coeficientes y la división.

## Notas por lenguaje

La versión modular de Go igualó el tiempo de la variante con enteros grandes y usó menos memoria. La salida anticipada de Java también mejoró ambas medidas frente a las otras dos variantes Java. En Java modular el producto puede superar el rango de long con signo, pero cabe en 64 bits sin signo. La multiplicación conserva esos bits y remainderUnsigned calcula el resto correcto.

La versión modular de Python multiplica la diferencia sin reducir por el inverso antes de tomar el resto. Este resultado intermedio puede superar los 64 bits. Los enteros de Python lo representan exactamente y su tamaño está acotado independientemente de W.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1133_number_theory.cpp](1133_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(W) | AC | 0.001 s | 112 KB | 11341837 |
| [1133_math.go](1133_math.go) | Go 1.14 x64 | math | O(W²) bit time | AC | 0.031 s | 1472 KB | 11341832 |
| [1133_math.java](1133_math.java) | Java 1.8 | math | O(W²) bit time | AC | 0.109 s | 788 KB | 11341834 |
| [1133_math.py](1133_math.py) | Python 3.12 x64 | math | O(W²) bit time | AC | 0.078 s | 432 KB | 11341835 |
| [1133_number_theory.rs](1133_number_theory.rs) | Rust 1.75 x64 | number_theory | O(W) | AC | 0.015 s | 216 KB | 11341842 |
| [1133_number_theory.java](1133_number_theory.java) | Java 1.8 | number_theory | O(W) | AC | 0.125 s | 1700 KB | 11341839 |
| [1133_number_theory.py](1133_number_theory.py) | Python 3.12 x64 | number_theory | O(W) | AC | 0.078 s | 460 KB | 11341840 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1133_number_theory_optimized.go](1133_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(W) | AC | 0.031 s | 1072 KB | 11341845 |
| [1133_math_optimized.java](1133_math_optimized.java) | Java 1.8 | math | O(W²) bit time | AC | 0.093 s | 524 KB | 11341843 |
