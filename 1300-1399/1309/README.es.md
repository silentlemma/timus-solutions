# 1309. El arte de discutir

[Timus 1309](https://acm.timus.ru/problem.aspx?space=1&num=1309) · dificultad 602 · math

Problema original con idea de Alexander Klepinin, preparado por Alexander Klepinin y Stanislav Vasiliev, del Octavo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 11–16 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

f(0) = 0 y f(n) = g(n, f(n − 1)), donde

g(x, y) = ((y − 1)x⁵ + x³ − xy + 3x + 7y) mod 9973.

Hay que calcular f(n) para 0 ≤ n ≤ 10⁸ en medio segundo.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Un entero n, 0 ≤ n ≤ 10⁸.

## Salida

f(n).

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`): un entero
de 0 a 9972; el espacio en blanco alrededor no influye.

## Ejemplos

### Ejemplo 1

Entrada:

```
73
```

Salida:

```
1463
```

## Solución

Agrupando los términos en y:

g(x, y) = y · (x⁵ − x + 7) + (x³ + 3x − x⁵) mod 9973,

así que cada paso es una aplicación afín y → a(x) · y + b(x) módulo
9973, cuyos coeficientes solo dependen de x mod 9973. Por tanto los
pasos x = 1, …, 9973 se repiten, en el mismo orden, en cada bloque de
9973 valores consecutivos de x.

- Se componen las 9973 aplicaciones de un bloque en una sola
  y → A · y + B.
- Se escribe n = q · 9973 + r. Se aplica y → A · y + B q veces
  (q ≤ 10 028) y después los pasos sueltos x = 1, …, r.

Tres bucles cortos de unos 10 000 pasos en lugar de 10⁸.
`O(9973 + n / 9973)`.

La aritmética guarda un número fijo de residuos: estado auxiliar `O(1)`.
Sean I los bytes de entrada, H la línea más larga y B los búferes
acotados. C++ y Go usan `O(B)`; Rust sencillo conserva toda la entrada,
`O(I+B)`. Python retiene una línea al convertir n: `O(H+B)`; Rust rápido
también usa `O(H+B)` por read_line. Una cota conservadora del Scanner
de Java es `O(I+B)`; el array temporal de dos elementos de cada paso
no es una tabla de N elementos. Con un entero de ancho acotado todas
usan `O(1)` espacio. Leer los bytes añade `O(I)` tiempo a la aritmética.

Detalles a tener en cuenta:

- con y = 0 la expresión es negativa para x ≥ 2, así que el resto debe
  tomarse a la manera matemática, de 0 a 9972. Un `%` que trunca, como
  el de C, daría una respuesta distinta por primera vez en n = 1893
  (prueba 04);
- x⁵ no cabe en 64 bits ni siquiera con x cerca de 9973, así que las
  potencias se reducen módulo 9973 tras cada multiplicación;
- n = 0 da 0 (prueba 02), y n justo por debajo, en y justo por encima
  de un múltiplo de 9973 comprueba las uniones (pruebas 05–07).

Un oráculo independiente evalúa el polinomio original con enteros
exactos, sin las fórmulas de coeficientes reducidas. Inicios y=0 e y=1
verifican el par guardado. Comprueba cada n hasta 60000; para n grandes
usa trayectorias finitas completas en los límites de bloque. Ambos
Python reales se ejecutan aparte sobre límites seleccionados y casos
con semilla fija; todas las respuestas guardadas y generadas se validan
independientemente.

## Notas por lenguaje

- Java sencillo usa `Math.floorMod`, Rust `rem_euclid`, y C++/Go
  normalizan los restos de los coeficientes. Go rápido suma 9973 si
  el resto del paso final es negativo tras `%`; Python rápido usa
  `%` no negativo y Rust `rem_euclid`.
- Go rápido reutiliza un array de 32 bytes con lecturas syscall,
  manejo de interrupciones y escritura completa de salida, en lugar
  del `fmt` básico. Python y Rust conservan entrada por líneas.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1309_math_optimized.go` se ha revalidado individualmente frente a `1309_math.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Los tres fuentes optimizados no construyen un período en ejecución.
Guardan `PERIOD_SCALE/periodScale = 5219` y
`PERIOD_SHIFT/periodShift = 2283`: `T(y) = 5219*y + 2283 (mod 9973)`.
Son coeficientes derivados de la recurrencia, no respuestas tabuladas:
desde `(A,B)=(1,0)`, para x=1..9973 se actualiza
`(A,B)=(a(x)*A, a(x)*B+b(x)) mod 9973`, obteniendo `(5219,2283)`.
La exponenciación binaria aplica T q veces y luego calcula r pasos.
El tiempo aritmético es `O(r + log(q+1))`, sin otra composición de
9973 pasos; los tres usan estado aritmético constante.

Rust eleva por cuadrados sucesivos la transformación afín de un período y luego evalúa los pasos restantes. El envío 11317191 tardó 0,015 s y usó 204 KB frente a 0,046 s y 216 KB en la base.

Go eleva la transformación afín de un período completo mediante exponenciación binaria y calcula directamente los pasos restantes. Go 1.14 x64, envío 11322858. Tiempo 0,031 → 0,031 s, memoria 1120 → 312 KB.

Go lee y escribe los dígitos directamente. Eleva por cuadrados sucesivos la transformación afín de un período completo y calcula los pasos restantes.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321826 · Java 1.8 №11321828 · Python 3.12 x64 №11321829 · Go 1.14 x64 №11322062 · Rust 1.75 x64 №11322063.

Python compone la transformación afín de los períodos completos por cuadrados sucesivos y luego procesa directamente los términos restantes. Python 3.12 x64, envío 11322405. Tiempo 0,109 → 0,093 s, memoria 448 → 396 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1309_math.cpp](1309_math.cpp) | G++ 13.2 x64 | math | O(9973 + n / 9973) | AC | 0.015 s | 112 KB | 11321826 |
| [1309_math.go](1309_math.go) | Go 1.14 x64 | math | O(9973 + n / 9973) | AC | 0.031 s | 1120 KB | 11322062 |
| [1309_math.java](1309_math.java) | Java 1.8 | math | O(9973 + n / 9973) | AC | 0.093 s | 2180 KB | 11321828 |
| [1309_math.py](1309_math.py) | Python 3.12 x64 | math | O(9973 + n / 9973) | AC | 0.109 s | 448 KB | 11321829 |
| [1309_math.rs](1309_math.rs) | Rust 1.75 x64 | math | O(9973 + n / 9973) | AC | 0.046 s | 216 KB | 11322063 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1309_math_optimized.rs](1309_math_optimized.rs) | Rust 1.75 x64 | math | O(n mod 9973 + log(n / 9973 + 1)) | AC | 0.015 s | 204 KB | 11317191 |
| [1309_math_optimized.go](1309_math_optimized.go) \* | Go 1.14 x64 | math | O(n mod 9973 + log(n / 9973 + 1)) | AC | 0.031 s | 312 KB | 11322858 |
| [1309_math_optimized.py](1309_math_optimized.py) | Python 3.12 x64 | math | O(n mod 9973 + log(n / 9973 + 1)) | AC | 0.093 s | 396 KB | 11322405 |

\* La tabla completa guardada de Go no tiene rivales elegibles: la clasificación numérica es desconocida, no un fallo medido. La revisión previa asistida por modelo está vinculada al enunciado anterior; las aclaraciones de restricciones y comprobación requieren una nueva revisión antes de aplicarla.
