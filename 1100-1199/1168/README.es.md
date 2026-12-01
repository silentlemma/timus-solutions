# 1168. Contar los lugares donde un receptor oye todas las emisoras

[Timus 1168](https://acm.timus.ru/problem.aspx?space=1&num=1168) · dificultad 721 · geometry

Problema original de Mugurel Ionut Andreica, del Romanian Open Contest de diciembre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Mapa de M filas, N columnas, 1<=M,N<=50, casillas cuadradas de
un metro y altitudes enteras 0..32000 metros. Hay
1<=K<=min(MN-1,1000) emisoras en centros distintos, a la altura
del terreno, radios reales 0<=R<=100000 metros. Receptor en centro
libre a cualquier altitud entera no inferior al terreno. Cuenta
parejas casilla/altitud cuya distancia 3D a cada emisora no exceda
su radio, incluida igualdad.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Enteros M, N, K, luego M filas de N altitudes enteras. Cada una
de K líneas de estación: i j R, fila 1<=i<=M y columna 1<=j<=N
desde uno. Casillas distintas, lado un metro y altura de emisora
igual al terreno. Rangos en Tarea; K<=MN-1 deja al menos una libre.

## Salida

El número de colocaciones.

## Evaluación

Comparación exacta por tokens separados por espacios del único
entero según tests.json, referencia 1168_geometry.cpp. Se conservan
fronteras decimales exactas. Ejemplo propio 2 por 3: enumeración
independiente da ocho posiciones. Caso corregido 2 por 1 y radio
máximo: 100000 posiciones.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 3 2
0 1 0
2 0 1
1 1 2.5
2 3 2.5
```

Salida:

```
8
```

## Actualización de envíos aceptados

Archivos actualizados: [1168_geometry.cpp](1168_geometry.cpp), [1168_geometry.go](1168_geometry.go), [1168_geometry.java](1168_geometry.java), [1168_geometry.py](1168_geometry.py), [1168_geometry.rs](1168_geometry.rs), [1168_geometry_optimized.go](1168_geometry_optimized.go), [1168_geometry_optimized.java](1168_geometry_optimized.java), [1168_geometry_optimized.py](1168_geometry_optimized.py). Las tablas de soluciones muestran los nuevos Accepted correspondientes exactamente al código fuente de estos archivos. Las mediciones y posiciones comparativas anteriores pertenecen a versiones previas y se conservan como datos históricos. La caché posterior ligada a fuentes se explica abajo, separada de esta actualización histórica.

## Solución

Todas las coordenadas salvo los radios son enteras, así que la distancia
al cuadrado de una colocación a una emisora es un entero, y la condición
`distancia² ≤ R²` solo depende de `⌊R²⌋`. Se interpreta el radio decimal
exactamente y se trunca su cuadrado exacto, sin un epsilon que amplíe
la esfera. Fuera de Python solo la estimación inicial de la raíz usa
coma flotante, seguida de correcciones enteras. Convertir D dígitos
decimales requiere O(D²) tiempo y O(D) espacio temporal; el conteo
geométrico siguiente no cambia.

Para una casilla a distancia horizontal al cuadrado `d` de una emisora de
altura `z`, el receptor a altitud `a` la oye exactamente cuando
`(a − z)² ≤ ⌊R²⌋ − d`, es decir, cuando `a` está en `[z − s, z + s]` con
`s = ⌊√(⌊R²⌋ − d)⌋`, o nunca si `⌊R²⌋ < d`. Se intersecan esos
intervalos sobre todas las emisoras, empezando abajo por la altitud de la
propia casilla, y se suma el número de altitudes enteras que quedan.
`O(M·N·K)`, a lo sumo 2,5 millones de pasos.

Costes completos: I bytes de entrada, D_i precisión decimal
expandida del radio i (incluido exponente), D=max D_i. Tiempo
conservador O(I+sum(D_i²)+MNK), análisis previo al barrido. Python
ordena K restricciones antes de podar, O(K log K), dominado por MNK
en mapas válidos; Java/Go seleccionan mínimo en O(K). Terreno,
ocupación, emisoras y bandas usan O(MN+K) palabras, no O(MNK).
Análisis exacto añade O(D) dígitos temporales y lectores completos
hasta I bytes: cota conjunta O(MN+K+D+I). Go optimizado reserva
tres arreglos de 2500 elementos y lector de 4096 bytes más token
actual; no se reducen en mapas pequeños. No hay tabla por altitudes.

Detalles a tener en cuenta:

- el receptor no puede bajar de su casilla, así que el extremo inferior
  empieza en la altitud de la casilla, no en 0;
- una distancia exactamente igual al radio cuenta; el cuadrado decimal
  exacto conserva la igualdad sin ampliar la esfera;
- las casillas con emisora no se permiten aunque todas las emisoras
  lleguen a ellas.

Las respuestas se compararon en 150 mapas pequeños aleatorios con un
conteo directo sobre todas las altitudes usando fracciones exactas para
los radios, y en una de las pruebas generadas.

## Notas por lenguaje

- C++, Go, Java y Rust calculan la raíz cuadrada entera a partir de una en
  coma flotante y la corrigen un paso si hace falta; Python usa
  `math.isqrt`.

Los [criterios compartidos](../../RATING_CRITERIA.md) separan
admisión numérica y revisión cualitativa. La caché de fuentes
confirma C++/Rust simples, CPython simple y Java optimizado. Bases
Go/Java fallan métricas pero siguen didácticas. Python optimizado
cumple tiempo, pero 1616 KB excede límite pequeño de 1522,60 KB; queda
marcado, mientras base CPython de 1296 KB cumple. Java con 992 KB solo tiempo.

Go carece de rivales incluso ampliando compiladores: número
desconocido, no fallo medido. Una revisión guardada asistida por
modelo, con validación ejecutada y adjudicación manual, aprobó
algoritmo Go optimizado intacto frente a Accepted C++; no acredita
puesto numérico. Su registro liga hashes de enunciado/comprobación
ingleses: estos cambios README requieren renovar vínculo en
auditoría final. Se conserva marcador Go según política de desconocidos.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1168_geometry_optimized.go` se ha revalidado individualmente frente a `1168_geometry.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Se omiten las estaciones cuya esfera de cobertura contiene la esfera más pequeña. Se reutiliza la contribución de cada fila y se evita la raíz cuadrada si ambos extremos del intervalo ya están cubiertos. Las celdas con estaciones siguen excluidas.

El envío 11318011 en Python tardó 0.437 s y usó 1452 KB. La versión sencilla tardó 0.781 s y usó 1076 KB.

El envío 11318028 en Java tardó 0.093 s y usó 732 KB. La versión sencilla tardó 0.125 s y usó 1208 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321897 · Rust 1.75 x64 №11321898 · Go 1.14 x64 №11322196 · Java 1.8 №11322197 · Python 3.12 x64 №11322198.

Go guarda el terreno y los datos de las estaciones en arreglos fijos y reutiliza las máscaras de cobertura por fila. Go 1.14 x64, envío 11321943. Tiempo 0,046 → 0,015 s, memoria 1172 → 392 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1168_geometry.cpp](1168_geometry.cpp) | G++ 13.2 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.015 s | 428 KB | 11330214 |
| [1168_geometry.go](1168_geometry.go) | Go 1.14 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.078 s | 1552 KB | 11330215 |
| [1168_geometry.java](1168_geometry.java) | Java 1.8 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.171 s | 1472 KB | 11330216 |
| [1168_geometry.py](1168_geometry.py) | Python 3.12 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.765 s | 1296 KB | 11330217 |
| [1168_geometry.rs](1168_geometry.rs) | Rust 1.75 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.015 s | 260 KB | 11330218 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1168_geometry_optimized.py](1168_geometry_optimized.py) \* | Python 3.12 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.515 s | 1616 KB | 11330221 |
| [1168_geometry_optimized.java](1168_geometry_optimized.java) | Java 1.8 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.109 s | 992 KB | 11330220 |
| [1168_geometry_optimized.go](1168_geometry_optimized.go) \* | Go 1.14 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.031 s | 1376 KB | 11330219 |

\* Python optimizado supera memoria en comparación pequeña
guardada, con par Accepted intacto. Go optimizado tiene meta
numérica desconocida y revisión cualitativa separada, no fallo
probado; con 1376 KB necesitaría ambas métricas si hubiera referencia.
