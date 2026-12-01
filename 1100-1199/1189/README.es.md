# 1189. Pares X + Y = N donde Y es X con un dígito tachado

[Timus 1189](https://acm.timus.ru/problem.aspx?space=1&num=1189) · dificultad 501 · math

Problema original de Vladimir Lelyukh y Roman Elizarov, del concurso regional ACM ICPC del noreste de Europa 2001–2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dado `10 ≤ N ≤ 10⁹`, hay que hallar todos los pares `X + Y = N` donde `X`
tiene al menos dos dígitos y ningún cero inicial, e `Y` es `X` con un
dígito tachado, escrito con un dígito menos que `X` (así que puede empezar
por ceros). Se imprime su número y los pares en orden creciente de `X`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N`.

## Salida

Primera línea: número de pares distintos. Luego un par por línea,
en X creciente, exactamente X + Y = N, con un espacio ASCII a
cada lado de + y =. X sin cero inicial; Y se rellena con ceros
hasta exactamente digits(X)−1 cifras, incluso cuando vale cero.

## Evaluación

El repositorio compara lines: orden y tokens coinciden con la
referencia, normalizando separadores blancos. Esto solo no exige
un único espacio. Sigue vigente el formato de arriba; los
programas emiten esos espacios literalmente.

## Ejemplos

### Ejemplo 1

Entrada:

```
100
```

Salida:

```
3
91 + 9 = 100
95 + 5 = 100
100 + 00 = 100
```

## Solución

Se tacha de `X` el dígito `d` en la posición `k` (contando desde la
derecha y desde 0). Escribiendo `X = (10a + d)·10ᵏ + b` con `b < 10ᵏ`,
resulta `Y = a·10ᵏ + b` y

`X + Y = (11a + d)·10ᵏ + 2b = N`.

Así que `2b` es congruente con `N` módulo `10ᵏ`. Como `2b < 2·10ᵏ`, es
`N mod 10ᵏ` o eso más `10ᵏ`, y debe ser par con `b < 10ᵏ`. El resto,
`(N − 2b)/10ᵏ`, es `11a + d`, que da `a` y `d` al dividir entre 11; el
resto de la división debe ser un dígito de verdad, no 10. Se guarda `X`
si tiene al menos dos dígitos y empieza por un dígito no nulo, es decir,
`a > 0` o `d > 0`. Como mucho dos candidatos por posición; incluida la
salida, `O((log N)^2)` en total.

Detalles a tener en cuenta:

- el mismo par puede salir de tachar dígitos iguales distintos, como en
  `11 + 1 = 12`, así que los candidatos van a un conjunto;
- `Y` se imprime con exactamente un dígito menos que `X`, con ceros
  iniciales, como en `301 + 01`;
- el resto `d` de la división entre 11 puede ser 10, que no es un dígito.

Las respuestas se compararon con una búsqueda directa sobre todos los `X`
para cada `N` hasta 1199 y para 150 `N` aleatorios hasta 200000, y con una
solución escrita aparte en todas las pruebas.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1189_math_optimized.go` se ha revalidado individualmente frente a `1189_math.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Go y Rust conservan dos acarreos por posición decimal. N≤10⁹ tiene hasta diez posiciones y veinte candidatos: inserción ordenada en arreglo fijo elimina duplicados sin map/BTreeSet. División entera obtiene el ancho y Y se imprime con exactamente digits(X)−1 cifras, incluidos ceros iniciales. En Go el conteo y hasta veinte pares caben en 1024 bytes porque cada línea de un par ocupa a lo sumo 36 bytes. Go usa directamente los manejadores estándar, lee en un bloque fijo y escribe los dígitos en el búfer. Rust usa entrada C y E/S de caracteres bufferizada por CRT, arreglos de dígitos sin formatos. Tiempo O((log N)²), espacio O(log N). Se conservan bases; C++/Java/Python reutilizan las admitidas.

El envío aceptado en Rust 1.75 x64 tarda 0.046 s frente a 0.015 s de la base y usa 60 KB frente a 236 KB.

La caché ligada a fuentes confirma bases C++/Java/Python y ambas
versiones Python. Bajo 1024 KB solo tiempo; Java 1872 KB cumple ambas.
Rust básico/optimizado cumple recurso conocido a dos rivales
Rust 1.58 del mismo lenguaje. Go no tiene rivales de ninguna
versión: puesto desconocido. Su revisión optimizada asistida por
modelo con adjudicación manual de excepciones del lote es aparte
del puesto, sin afirmar prueba independiente de cada fuente.
Output/Checking ampliados cambian el vínculo, a renovar en la
auditoría final. Marca Go histórica sin afirmar fracaso conocido.
Bases y pares Accepted crudos conservados; bases aptas sin copias.
Rigen los [criterios compartidos](../../RATING_CRITERIA.md).

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1189_math_optimized.py`. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328517 (Python 3.12 x64): **0.078 s / 736 KB**. Comparación archivada: `1189_math.py` (Python 3.12 x64) — 0.093 s / 448 KB (#11283427).

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes imprimen `Y` con un ancho tomado de la longitud de
  `X` y relleno de ceros.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1189_math.cpp](1189_math.cpp) | G++ 13.2 x64 | math | O((log N)^2) | AC | 0.015 s | 188 KB | 11283417 |
| [1189_math.go](1189_math.go) | Go 1.14 x64 | math | O((log N)^2) | AC | 0.031 s | 1124 KB | 11283420 |
| [1189_math.java](1189_math.java) | Java 1.8 | math | O((log N)^2) | AC | 0.109 s | 1872 KB | 11283428 |
| [1189_math.py](1189_math.py) | Python 3.12 x64 | math | O((log N)^2) | AC | 0.093 s | 448 KB | 11283427 |
| [1189_math.rs](1189_math.rs) | Rust 1.75 x64 | math | O((log N)^2) | AC | 0.015 s | 236 KB | 11283431 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1189_math_optimized.rs](1189_math_optimized.rs) | Rust 1.75 x64 | math | O((log N)²) | AC | 0.046 s | 60 KB | 11315434 |
| [1189_math_optimized.go](1189_math_optimized.go) \* | Go 1.14 x64 | math | O((log N)²) | AC | 0.015 s | 312 KB | 11315840 |
| [1189_math_optimized.py](1189_math_optimized.py) | Python 3.12 x64 | math | O((log N)^2) | AC | 0.078 s | 736 KB | 11328517 |

\* Marca Go histórica conservada con puesto desconocido; no demuestra fracaso. Revisión cualitativa y renovación del vínculo son comprobaciones aparte.
