# 1286. La nave de la fábrica VAZ

[Timus 1286](https://acm.timus.ru/problem.aspx?space=1&num=1286) · dificultad 654 · number_theory

Problema original de Alexander Klepinin, del Concurso Individual de la Universidad Estatal de los Urales 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una nave en el punto entero (x, y) solo puede saltar como un caballo
generalizado: (±p, ±q) o (±q, ±p). ¿Puede llegar a (x1, y1)? Todos los
números son enteros con valor absoluto como mucho 2 · 10⁹.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

p y q, luego x e y, y luego x1 e y1.

## Salida

`YES` o `NO`.

## Comprobación

Como en `tests.json`, se exige un único token `YES` o `NO` que indique
alcanzabilidad, respetando mayúsculas. Se ignoran espacios alrededor;
los tokens adicionales no coinciden.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 10
-3 5
13 21
```

Salida:

```
YES
```

### Ejemplo 2

Entrada:

```
6 10
-3 5
13 23
```

Salida:

```
NO
```

## Solución

Sea g = mcd(|p|, |q|). Cada salto cambia ambas coordenadas en múltiplos
de g, así que el desplazamiento (dx, dy) debe ser divisible por g. Al
dividirlo todo por g quedan pasos coprimos a y b. Los saltos (a, b) y
(a, −b) suman (2a, 0), igual se alcanza (2b, 0), y por Bézout se
alcanzan (2, 0) y (0, 2). Entonces:

- si a y b son impares, cada salto cambia x + y en una cantidad par, así
  que dx/g + dy/g debe ser par; y el salto (a, b) desplazado por
  múltiplos de (2, 0) y (0, 2) da (1, 1), así que todos esos puntos se
  alcanzan;
- si no, pongamos a impar y b par: el salto (a, b) desplazado igual da
  (1, 0), el salto (b, a) da (0, 1), y se alcanza cualquier punto.

Si p = q = 0 la nave no puede moverse. Sean `U = max(2, |p|, |q|)`,
`I` los bytes de entrada y `B` los búferes fijos de E/S. El mcd y las
comprobaciones toman `O(log U)` operaciones aritméticas, `O(I+log U)`
con lectura; la cota incluye pasos nulos. Es una cota de operaciones
de palabra, no de bits para enteros Python ilimitados. Dentro de los
límites, pasos, desplazamientos hasta 4·10⁹ y sumas hasta 8·10⁹ caben
en enteros con signo de 64 bits. Java y Rust sencillos usan
`O(log U)` marcos del mcd recursivo. Rust conserva además la entrada,
con espacio `O(I+B+log U)`; Java usa `O(B+log U)`. Python sencillo
usa `O(I+B)` de pico para texto y tokens; C++ y Go usan búferes
acotados y un número constante de palabras. Los seis enteros acotados
del formato fijan un límite para toda esta memoria.

Detalles a tener en cuenta:

- p y q pueden ser ambos cero (pruebas 03, 04), o solo uno de ellos
  (prueba 05);
- los pasos pueden ser negativos (prueba 11);
- el desplazamiento llega a 4 · 10⁹, más que 32 bits (pruebas 08, 09);
- en los lenguajes tipo C el resto de un impar negativo es −1, así que
  la imparidad se comprueba con `% 2 != 0`.

Una base entera de la retícula certifica todos los resultados. Se coteja
también con BFS para cada par de pasos en `0..4` y cada destino con
ambas coordenadas en `[-8,8]`, incluyendo la frontera a distancia 8.

## Notas por lenguaje

- Todos los lenguajes calculan el mismo mcd y la misma prueba de paridad.
  C++, Go, Java y Rust usan enteros con signo de 64 bits; Python usa
  enteros de precisión arbitraria.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1286_number_theory_optimized.go` se ha revalidado individualmente frente a `1286_number_theory.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Go, Java y Python optimizados expresan la paridad normalizada mediante
restos módulo el doble del mcd, conservando las unidades originales.
Go usa un búfer recargable de 64 bytes y lecturas/escrituras `syscall`;
Java analiza números con signo mediante `BufferedInputStream` en lugar
de `Scanner` y hace iterativo el mcd. Python lee y divide entrada binaria
del descriptor 0 en lugar de texto decodificado; conserva la lectura
completa y un pico `O(I+B)`. Son mejoras de conversión, no del criterio.

Rust compara los ceros finales de los pasos absolutos para decidir si
ambos pasos normalizados son impares. Su mcd binario usa `u32`, seguro
para |p|,|q| ≤ 2·10⁹; desplazamientos y sumas siguen en `i64`. Utiliza
una entrada C y llamadas C de lectura/escritura según plataforma, con
búfer recargable de 128 bytes y seis valores analizados, sin una cadena
decodificada completa. Go y Rust cambian comodidad de flujos por E/S
explícita de plataforma. Las versiones nativas rápidas usan palabras
aritméticas constantes y búferes fijos, sin pila de mcd recursivo.

Python 3.12 x64, envío 11318499. Tiempo 0,109 → 0,078 s, memoria 400 → 436 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322401 · Go 1.14 x64 №11322465 · Java 1.8 №11322466 · Python 3.12 x64 №11322467 · Rust 1.75 x64 №11322468.

Java 1.8, envío 11322444. Tiempo 0,093 → 0,093 s, memoria 1560 → 360 KB.

Go 1.14 x64, envío 11322469. Tiempo 0,015 → 0,015 s, memoria 1068 → 304 KB.

Rust usa el MCD binario para la divisibilidad y compara las potencias de dos para saber si ambos pasos normalizados son impares. Rust 1.75 x64, envío 11323306. Tiempo 0,015 → 0,015 s, memoria 208 → 52 KB.

La auditoría guardada admite C++ y Python optimizado por ranking ordinario
de tiempo, y Java optimizado y ambos Rust por referencia del grupo pequeño
del mismo compilador solo por tiempo; todas estas mediciones están por
debajo de 1024 KB. Java y Python sencillos se conservan para enseñanza
aunque no cumplan la comparación. Go no tiene referencia numérica; su
fuente optimizado intacto tiene una aprobación cualitativa previa asistida
por modelo. Añadir Comprobación cambia su hash de enunciado inglés: exige
revisar expresamente la vinculación, no renovarla automáticamente. Se
retiene la marca Go; ranking numérico desconocido no significa fallo.
Los hashes de fuentes y pares Accepted no cambian.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1286_number_theory.cpp](1286_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I + log U) | AC | 0.015 s | 112 KB | 11322401 |
| [1286_number_theory.go](1286_number_theory.go) | Go 1.14 x64 | number_theory | O(I + log U) | AC | 0.015 s | 1068 KB | 11322465 |
| [1286_number_theory.java](1286_number_theory.java) | Java 1.8 | number_theory | O(I + log U) | AC | 0.093 s | 1560 KB | 11322466 |
| [1286_number_theory.py](1286_number_theory.py) | Python 3.12 x64 | number_theory | O(I + log U) | AC | 0.109 s | 400 KB | 11322467 |
| [1286_number_theory.rs](1286_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I + log U) | AC | 0.015 s | 208 KB | 11322468 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1286_number_theory_optimized.py](1286_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(I + log U) | AC | 0.078 s | 436 KB | 11318499 |
| [1286_number_theory_optimized.java](1286_number_theory_optimized.java) | Java 1.8 | number_theory | O(I + log U) | AC | 0.093 s | 360 KB | 11322444 |
| [1286_number_theory_optimized.go](1286_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(I + log U) | AC | 0.015 s | 304 KB | 11322469 |
| [1286_number_theory_optimized.rs](1286_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(I + log U) | AC | 0.015 s | 52 KB | 11323306 |

\* Go tiene Accepted, sin referencia numérica de ranking. La revisión cualitativa previa requiere el seguimiento de su vínculo con el enunciado descrito arriba; esta marca no afirma un fallo medido.
