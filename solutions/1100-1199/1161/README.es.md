# 1161. El resultado más ligero de fusionar criaturas con el doble de la media geométrica

[Timus 1161](https://acm.timus.ru/problem.aspx?space=1&num=1161) · dificultad 93 · greedy

Problema original de Nick Durov, de la subregión norte del concurso regional ACM ICPC del noreste de Europa 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`1 ≤ N ≤ 100` criaturas tienen pesos enteros de 1 a 10000. Dos de ellas
pueden fusionarse en una de peso `2·√(m₁·m₂)`, y las fusiones siguen
hasta que queda una. Halla el menor peso final posible, con dos cifras
decimales.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero N, 1<=N<=100. Cada una de las N líneas
siguientes contiene un peso entero en 1..10000.

## Salida

El menor peso final.

## Evaluación

El comprobador local exige un único decimal con exactamente dos cifras fraccionarias y diferencia absoluta de la referencia no mayor que 0.005. La tolerancia no se escala por la magnitud; rechaza valores no finitos, tokens extra y otros formatos.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
9
16
```

Salida:

```
24.00
```

### Ejemplo 2

Entrada:

```
3
81
25
9
```

Salida:

```
56.92
```

## Solución

Se fusionan los dos pesos mayores y después el resultado con el siguiente.
En un árbol binario de fusiones fijo, una hoja a profundidad d contribuye
con exponente 2^-d; los demás factores dependen solo de la forma del árbol.
En un árbol óptimo se eligen dos hojas hermanas a profundidad máxima.
Intercambiar los dos pesos mayores con esas posiciones no aumenta el
resultado: el peso mayor recibe un exponente no mayor. Se contrae la pareja.
El árbol restante debe ser óptimo para la instancia reducida, pues su valor
crece estrictamente con el peso contraído. Para los dos mayores a>=b,
su fusión 2*sqrt(a*b)>=2*b es al menos cualquier peso restante. Repitiendo
el argumento, el resultado se fusiona con el siguiente peso original mayor.
Esto demuestra el pliegue descendente. Ordenación y recorrido: O(N log N).

Las bases guardan N pesos: O(N). Python conserva tokens y copias
de ordenación; Rust I bytes de entrada y espacio de orden estable.
Total O(N+I), incluido O(N) temporal; las otras bases nativas usan
O(N) palabras. El acumulador solo añade O(1). C++ optimizado reserva
100 enteros independientemente de N y pila logarítmica de ordenación.
Ambos Java usan Arrays.sort(int[]) primitivo de Java 8: típico
O(N log N), peor caso conservador O(N²), indicado en la tabla. Las
otras ordenaciones tienen tiempo O(N log N) en el peor caso.

Detalles a tener en cuenta:

- con una sola criatura, su peso es la respuesta;
- el orden importa: fusionar primero las ligeras puede dar un resultado más
  pesado;
- el peso matemático permanece por debajo de 40000, lo que evita desbordar double; esto no garantiza la última centésima impresa.

Limitación numérica aceptada: estas implementaciones conservan la aritmética binary64. En entradas válidas extremadamente cercanas a una frontera de media centésima, el redondeo durante las fusiones puede colocar el resultado al otro lado de esa frontera. En dos casos verificados de 52 criaturas, los resultados matemáticos están justo por encima y por debajo de 4122.125, pero ambos se convierten en 4122.125 en binary64. La centésima impresa depende entonces de la regla de desempate del formateador y puede diferir del redondeo correcto del resultado matemático. Se acepta expresamente esta limitación en vez de añadir aritmética de precisión arbitraria; la elección voraz sigue siendo válida. La tolerancia del comprobador local no demuestra el redondeo correcto para toda entrada válida.

Las respuestas se compararon con probar todos los órdenes de fusión en 150
colonias aleatorias de hasta siete criaturas.

## Soluciones optimizadas

La aprobación cualitativa anterior de versión básica en Rust se ha revalidado individualmente frente a versión optimizada en C++ con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

La solución optimizada en C++ guarda los a lo sumo 100 pesos en un
arreglo de tamaño fijo en lugar de un `vector`, así que no reserva
memoria en el montón. La ordenación y el
redondeo son los mismos.

La solución optimizada en Java lee la entrada en bloques de 4 KB y
analiza los números a mano en lugar de usar `Scanner`, y redondea sin
`BigDecimal`. Un `double` es exactamente una mantisa entera menor que
`2^53` dividida por `2^shift`. Cada fusión da como mucho `2·√(x·10000)`,
así que el total real queda por debajo de 40000, aunque binary64 puede
redondearlo a 40000. El desplazamiento sigue entre 37 y 52; 100 veces
la mantisa es menor que `100·2^53` y sigue
cabiendo en un `long`. Por eso 100 veces el total es una fracción exacta
de dos `long`, y el código redondea ese binary64 ya calculado con empates al par. Esta conversión no recupera la precisión perdida durante las fusiones.

## Notas por lenguaje

Se excluyen tiempos rivales bajo 0,015 s; solo el nuestro tiene suelo comparativo. Bajo 1024 KB solo cuenta tiempo, de lo contrario ambas métricas. Se usan puestos ordinarios o comparación pequeña de versión exacta.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Rust; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1161_greedy.cpp](1161_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 216 KB | 11281794 |
| [1161_greedy.go](1161_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.031 s | 1096 KB | 11281809 |
| [1161_greedy.java](1161_greedy.java) | Java 1.8 | greedy | O(N²) worst case | AC | 0.140 s | 1912 KB | 11281833 |
| [1161_greedy.py](1161_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.078 s | 364 KB | 11281821 |
| [1161_greedy.rs](1161_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 248 KB | 11281889 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1161_greedy_optimized.cpp](1161_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 136 KB | 11303573 |
| [1161_greedy_optimized.java](1161_greedy_optimized.java) | Java 1.8 | greedy | O(N²) worst case | AC | 0.093 s | 448 KB | 11335994 |
