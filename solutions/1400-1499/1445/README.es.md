# 1445. Regalos de Navidad

[Timus 1445](https://acm.timus.ru/problem.aspx?space=1&num=1445) · dificultad 593 · math

Problema original de Stanislav Vasiliev, del Décimo Campeonato Universitario de Programación por Equipos de los Urales, 24–25 de marzo de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Las amistades de Harry forman N grupos (1 ≤ N ≤ 500) de 1 a 500
personas. Harry se reúne con cada persona por separado, le entrega un
regalo y recibe otro a cambio. A una persona se le puede dar un regalo
preparado de antemano o uno recibido de alguien de otro grupo, nunca uno
de su propio grupo. Hay que hallar el menor número de regalos que Harry
debe preparar cuando elige el orden de las reuniones y cuando el orden
es el peor posible.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

N y luego los tamaños de los grupos.

## Salida

El mejor y el peor número de regalos preparados.

## Evaluación

Se compara exactamente toda la salida tras quitar sólo espacio en blanco final. Imprimir los conteos mejor y peor como dos enteros decimales separados por un espacio; espacios iniciales o tokens extra fallan.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
3 7 3 2
```

Salida:

```
1 7
```

## Solución

Sea m el tamaño del grupo mayor y S el número total de personas. Cada
intercambio devuelve un regalo, así que Harry tiene siempre tantos
regalos como preparó. Las m personas del grupo mayor necesitan regalos
de fuera de él, y de fuera solo llegan S − m regalos en total, así que
hay que preparar al menos 2m − S, y al menos uno en cualquier caso. Con
eso basta: si 2m > S, las primeras 2m − S personas del grupo mayor
reciben los regalos preparados; después se alterna ese grupo con los
demás. En otro caso, se ordenan las personas sin vecinos del mismo grupo;
un regalo basta.

En el peor orden el grupo mayor llega primero; sus regalos no sirven
dentro de él, así que hacen falta m regalos. También bastan: Harry tiene
m regalos, y de cada grupo como mucho tantos como personas suyas ya
vistas, así que para cada persona que aún espera queda un regalo de
fuera. `O(N)`.

Detalles a tener en cuenta:

- con un solo grupo, en ambos casos todos los regalos se preparan
  (pruebas 02, 03);
- un regalo basta cuando el grupo mayor no supera al resto más uno
  (pruebas 05, 06, 08).

## Soluciones optimizadas

La aprobación cualitativa anterior de `1445_math_optimized.go` se ha revalidado individualmente frente a `1445_math.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Las bases Go y Java ya calculan suma/máximo y la misma fórmula. Go cambia fmt.Scan por ScanWords sobre lector syscall y acumulación de dígitos; salida mediante strconv.AppendInt en arreglo fijo y escritura syscall. Java cambia Scanner por análisis de dígitos BufferedInputStream e imprime los dos enteros por separado, evitando concatenar la cadena de respuesta. Cambia E/S, no el algoritmo matemático.

Todas usan tiempo aritmético O(N). C++/Go/Java por flujo usan espacio algorítmico auxiliar O(1) y búferes acotados. Python/Rust sencillos retienen O(N) tamaños y I bytes de entrada. Python optimizado elimina la lista de enteros pero conserva tokens separados: espacio O(N+I), no constante. Salida de tamaño constante.

Go lee una vez los tamaños de los grupos y calcula ambos límites con su suma y su máximo. Go 1.14 x64, envío 11322860. Tiempo 0,031 → 0,015 s, memoria 1080 → 424 KB.

El envío de Java 11317352 tardó 0,125 s y usó 376 KB, frente a 0,14 s y 1960 KB de la versión sencilla.

El envío de Python 11317966 tardó 0,093 s y usó 344 KB, frente a 0,078 s y 480 KB de la versión sencilla.

Python convierte cada tamaño y actualiza la suma y el máximo en el momento, sin construir una lista de enteros aparte.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321765 · Go 1.14 x64 №11322086 · Rust 1.75 x64 №11321769 · Java 1.8 №11322087 · Python 3.12 x64 №11322088.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md), ignorando memoria sólo estrictamente bajo 1024 KB. Go optimizado no tiene rivales elegibles: estrella significa ranking numérico desconocido, no fallo medido. Bytes de candidato/referencia intactos, sin renovar aprobación ni editar el registro privado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1445_math.cpp](1445_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.015 s | 112 KB | 11321765 |
| [1445_math.go](1445_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.031 s | 1080 KB | 11322086 |
| [1445_math.java](1445_math.java) | Java 1.8 | math | O(N) | AC | 0.14 s | 1960 KB | 11322087 |
| [1445_math.py](1445_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.078 s | 480 KB | 11322088 |
| [1445_math.rs](1445_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.031 s | 224 KB | 11321769 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1445_math_optimized.go](1445_math_optimized.go) \* | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 424 KB | 11322860 |
| [1445_math_optimized.java](1445_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.125 s | 376 KB | 11317352 |
| [1445_math_optimized.py](1445_math_optimized.py) | Python 3.12 x64 | math | O(N) | AC | 0.093 s | 344 KB | 11317966 |

\* Accepted; el ranking numérico sigue siendo desconocido por falta de rivales elegibles. La evaluación cualitativa separada del fuente concreto se describe arriba.
