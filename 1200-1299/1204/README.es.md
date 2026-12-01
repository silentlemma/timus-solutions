# 1204. Idempotentes módulo un producto de dos primos

[Timus 1204](https://acm.timus.ru/problem.aspx?space=1&num=1204) · dificultad 230 · number_theory

Problema original de Pavel Atnashev, del Concurso por Equipos de la Universidad Estatal de los Urales, marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un número `x` es idempotente módulo `n` si `x·x ≡ x (mod n)`. Para hasta
1000 valores `n < 10⁹`, cada uno producto de dos primos distintos `p` y
`q`, hay que listar todos los idempotentes de `0` a `n − 1` en orden
creciente.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero k, 1 ≤ k ≤ 1000. Cada una de las k siguientes contiene n < 10⁹, garantizado como producto de dos primos distintos.

## Salida

Para cada prueba, sus idempotentes en una línea en orden creciente.

## Evaluación

Se comparan los tokens; los espacios adicionales no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
14
65
143
```

Salida:

```
0 1 7 8
0 1 26 40
0 1 66 78
```

## Solución

`x(x − 1) ≡ 0 (mod pq)` significa que cada uno de `p` y `q` divide a `x`
o a `x − 1`, así que módulo cada primo `x` vale 0 o 1. Por el teorema
chino del resto eso da exactamente cuatro idempotentes: 0, 1, el número
que vale 1 módulo `p` y 0 módulo `q`, y el que vale 0 módulo `p` y 1
módulo `q`. El tercero es `x = q·(q⁻¹ mod p)`, con el inverso obtenido
por el algoritmo de Euclides extendido, y el cuarto es `n + 1 − x`,
porque ambos suman 1 módulo los dos primos.

Para factorizar `n` se prueban los primos hasta `√10⁹ < 31623`, hallados
una vez con una criba; el factor menor está entre ellos. Como mucho unas
3400 divisiones por prueba.

Sean R = 31623, P = π(R) y N el módulo mayor. En aritmética de palabra fija, las versiones por prueba tardan O(R log log R + k(π(√N) + log N)): criba única, divisiones y Euclides extendido. Criba y primos ocupan O(R + P). Java base guarda O(k log N) caracteres de salida; Python/Rust sencillos conservan además entrada y consultas, sumando O(I + k log N) para I bytes. Java optimizado reserva salida fija para el lote máximo. C++/Go/Rust optimizado en flujo no guardan todas las respuestas. Se incluye la preparación y se separa entrada/salida del estado de factorización.

`1204_number_theory_trees.py` prueba primero S = 25 primos hasta 100; los restantes forman t bloques de B = 64. Sean L los bits del producto total, h = 1 + ceil(log₂ t) y b ≤ 30 los bits del módulo. Se cuentan criba, productos de hojas y multiplicaciones internas. Si M(u,v) es el coste de multiplicar u y v bits, el trabajo de productos es la suma de M de esas operaciones. Cada consulta hace hasta S pruebas pequeñas, h GCD con operando grande de hasta L bits, B pruebas de hoja y una inversa de b bits. O(log P) cuenta llamadas GCD, no tiempo en bits. Bajo multiplicación/división escolar y Euclides elemental, cotas conservadoras son O(L²h) para construir productos y O(h(Lb + b³) + (S+B)b²) por consulta. Son cotas de ese modelo aritmético, no una afirmación del núcleo CPython ni cotas ajustadas. Los productos retenidos ocupan O(Lh) bits por niveles, más O(P) referencias a primos, O(kb) caracteres de respuesta y trabajo aritmético; la criba tiene pico O(R).

Detalles a tener en cuenta:

- los dos idempotentes no triviales deben imprimirse en orden creciente,
  y cualquiera de los dos puede ser el menor;
- solo hay que hallar por división el factor menor; el mayor, de hasta
  `5·10⁸`, es simplemente `n / p`;
- `p` puede ser tan pequeño como 2.

Las respuestas se compararon con una solución escrita aparte en 3000
productos generados de los tres tipos.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1204_number_theory_optimized.rs` se ha revalidado individualmente frente a `1204_number_theory.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

`1204_number_theory_optimized.rs`. Conserva factorización por prueba de n=pq y construcción CRT de cuatro raíces idempotentes con Euclides extendido. Criba solo impares compuestos y guarda primos u16 en vez de i64. Procesa consultas y raíces en flujo sin buffers completos. R=31623, Q consultas: O(R log log R+Q(pi(R)+log N)) tiempo, O(R+pi(R)) espacio; primos distintos garantizan inversa. Mantiene orden 0,1,min(x,y),max(x,y).

Frente a `1204_number_theory.rs`: tiempo 0.015 s → 0.015 s; memoria 268 KB → 92 KB.

La reconstrucción mediante CRT no cambia. Java usa un arreglo primitivo de primos, divisiones enteras y salida ASCII acotada en vez de objetos y cadenas por respuesta. Python usa un árbol de productos de primos: un MCD examina un bloque completo y dirige los factores no triviales hacia bloques menores; las hojas terminan por división de prueba. Cada divisor se verifica exactamente, sin hipótesis probabilísticas. Se contabilizan la construcción y los costes del MCD y la multiplicación de enteros grandes, no como operaciones constantes.

- `1204_number_theory_optimized.java`: 0.109 s / 484 KB; base `1204_number_theory.java`: 0.171 s / 1088 KB; cambio respecto a la base: tiempo -36.3%, memoria -55.5%.
- `1204_number_theory_trees.py`: 0.093 s / 1084 KB; base `1204_number_theory.py`: 0.312 s / 1016 KB; cambio respecto a la base: tiempo -70.2%, memoria +6.7%.

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md) y la auditoría guardada de fuentes exactas. Cumplen C++, Go, ambas Java y ambas Python. Bajo 1024 KB solo cuenta tiempo; Go, Java base y Python árbol usan al menos 1024 KB y requieren ambas métricas. Go/Python usan referencias exactas aplicables con margen de un tic temporal, sin primer puesto o mejora del 30% separados. Rust carece de rivales en todas las versiones; ninguna fuente tiene puesto numérico. La revisión guardada de Rust optimizado asistida por modelo y adjudicación manual de excepciones del lote es cualitativa aparte, no prueba individual independiente ni admisión solo por memoria. Los bytes candidato/referencia no cambian; la entrada revisada requiere revisar el vínculo del enunciado en la auditoría final. Se conservan bases y pares Accepted.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1204_number_theory.cpp](1204_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.031 s | 228 KB | 11283581 |
| [1204_number_theory.go](1204_number_theory.go) | Go 1.14 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.031 s | 1320 KB | 11283582 |
| [1204_number_theory.java](1204_number_theory.java) | Java 1.8 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.171 s | 1088 KB | 11283585 |
| [1204_number_theory.py](1204_number_theory.py) | Python 3.12 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.312 s | 1016 KB | 11283583 |
| [1204_number_theory.rs](1204_number_theory.rs) | Rust 1.75 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.015 s | 268 KB | 11283586 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1204_number_theory_optimized.java](1204_number_theory_optimized.java) | Java 1.8 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.109 s | 484 KB | 11309381 |
| [1204_number_theory_trees.py](1204_number_theory_trees.py) | Python 3.12 x64 | number_theory, trees | O(R log log R + build + k·query); see bit bounds | AC | 0.093 s | 1084 KB | 11309380 |
| [1204_number_theory_optimized.rs](1204_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.015 s | 92 KB | 11325500 |

\* Marca Rust histórica conservada con ranking numérico desconocido; no demuestra fallo del umbral. La evaluación cualitativa guardada es aparte y su vínculo revisado requiere comprobación.
