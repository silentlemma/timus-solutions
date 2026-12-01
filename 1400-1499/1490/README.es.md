# 1490. Círculo de fuego

[Timus 1490](https://acm.timus.ru/problem.aspx?space=1&num=1490) · dificultad 196 · math

Problema original de Alexander Ipatov, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

El suelo está cubierto de baldosas de 1 × 1. Un círculo de fuego de
radio entero R (1 ≤ R ≤ 10⁵) tiene el centro en un punto donde se juntan
cuatro baldosas. Una baldosa se estropea si tiene al menos dos puntos en
común con el círculo. Hay que contar las baldosas estropeadas.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

R.

## Salida

El número de baldosas estropeadas.

## Evaluación

El repositorio compara toda la salida tras quitar solo el espacio en blanco final. Los espacios iniciales, cambios del espaciado interno y tokens extra son significativos: es comparación exacta de texto, no de tokens.

- `1490_two_pointers.java` (Java 1.8): 14 pruebas del repositorio.

- `1490_two_pointers.py` (PyPy 3.10 x64): 14 pruebas del repositorio.

- `1490_two_pointers.rs` (Rust 1.75 x64): 14 pruebas del repositorio.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
```

Salida:

```
16
```

### Ejemplo 2

Entrada:

```
4
```

Salida:

```
60
```

## Solución

Los ejemplos muestran que cuenta todo el disco, no solo su borde. Una
baldosa comparte más de un punto con el disco justo cuando su esquina
más cercana al centro está estrictamente dentro; una baldosa cuya
esquina más cercana está en la circunferencia solo la toca en ese punto.

Por simetría se cuenta un cuarto y se multiplica por 4. Ahí la baldosa
con esquina inferior izquierda (i, j) cuenta cuando i² + j² < R², así
que la columna i tiene ⌊√(R² − i² − 1)⌋ + 1 baldosas, con i de 0 a
R − 1. Una raíz cuadrada entera lo mantiene exacto. La respuesta llega
a unos π·10¹⁰ y necesita 64 bits. `O(R)`.

Detalles a tener en cuenta:

- una baldosa que solo toca el disco en una esquina, como la que hay
  tras (3, 4) para R = 5, no cuenta (pruebas 04, 05, 06);
- la respuesta para R = 10⁵ es 31 416 325 412, más de 32 bits
  (prueba 07);
- una raíz en coma flotante debe corregirse hasta la raíz entera exacta
  (pruebas 06, 07).

## Soluciones optimizadas

`1490_two_pointers_optimized.java`. Mantiene el barrido monótono del círculo, con lector entero de 1024 bytes y salida decimal de 20 en vez de StreamTokenizer/println. Cuenta esquinas cercanas estrictamente dentro en cada columna del primer cuadrante; excluye igualdad con radiusSquared. y solo baja: O(R) tiempo, O(1) estado. Cuadrados y respuesta long, R<=100000, respuesta<=4*R^2. _optimized conserva two_pointers; mantiene la implementación anterior y la base math.

Fuente exacto: Java 1.8 Accepted #11327524: 0.078 s / 352 KB. Puestos guardados del grupo de compilador del 2026-11-20, tiempo y luego memoria: 1/52; 1/52. Admisión estricta usa solo tiempo bajo 1024 KB: diez primeros o 15% superior, empates comparten puesto y corte se redondea arriba. Ambas son primeras, sin asterisco. La variante anterior conservada tiene su par propio #11307985 (Java 1.8): 0.125 s / 456 KB; no mezclar métricas ni runtimes. Bases didácticas intactas.

- `1490_two_pointers_optimized.java`: 0.078 s / 352 KB; base didáctica conservada `1490_math.java` (Java 1.8): 0.109 s / 1612 KB.

Se conservan las bases con raíz cuadrada. two_pointers recorre x=0..R-1 manteniendo y esquinas cercanas del primer cuadrante estrictamente dentro del disco. Mientras x*x+(y-1)*(y-1)>=R*R se reduce y; se suma y y al final se multiplica por cuatro. La frontera es monótona: y baja como máximo R veces, O(R) operaciones enteras y estado constante. La igualdad queda fuera y excluye tangencias, sin redondeos ni doble conteo de ejes. R<=100000 cabe en64bits con signo. Python desactiva explícitamente el JIT PyPy para acotar caché y elimina un marco adicional; se declara el intercambio de mayor tiempo por menor memoria.

- `1490_two_pointers.java`: 0.125 s / 456 KB; base `1490_math.java`: 0.109 s / 1612 KB; cambio respecto a la base: tiempo +14.7%, memoria -71.7%.
- `1490_two_pointers.py`: 0.234 s / 308 KB; base `1490_math.py`: 0.078 s / 472 KB; cambio respecto a la base: tiempo +200.0%, memoria -34.7%.
- `1490_two_pointers.rs`: 0.031 s / 36 KB; base `1490_math.rs`: 0.031 s / 232 KB; cambio respecto a la base: tiempo -0.0%, memoria -84.5%.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1490_math_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328559 (Go 1.14 x64): **0.015 s / 944 KB**. Comparación archivada: `1490_math.go` (Go 1.14 x64) — 0.031 s / 1088 KB (#11287183).

Pendiente de revalidación del código exacto: `1490_math_optimized.go` da nombre al ancho de conversión existente de 64 bits y a los 64 bytes de capacidad inicial de salida. Valores y ramas del algoritmo no cambian. Accepted #11328559 y sus mediciones emparejadas corresponden a los bytes anteriores; esta revisión necesita su propio Accepted para considerarlas evidencia actual.

`1490_two_pointers_optimized.rs`. Se mantiene la frontera monótona del círculo y se actualizan los cuadrados mediante diferencias impares consecutivas. La E/S compacta de C sustituye los auxiliares anteriores; el tiempo sigue siendo O(r).

Accepted #11328689 (Rust 1.75 x64): **0.015 s / 76 KB**. Comparación archivada: `1490_two_pointers.rs` (Rust 1.75 x64) — 0.031 s / 36 KB (#11309706).

## Notas por lenguaje

La admisión y las marcas actuales siguen los [criterios comunes](../../RATING_CRITERIA.md) para todas las familias: diez primeros o 15% superior del grupo aplicable, comparando solo tiempo cuando nuestra memoria es inferior a 1024 KB. Con uno a diez rivales del mismo compilador, las reglas especificadas de referencia robusta, tolerancia relativa y tick sustituyen al puesto; un grupo elegible vacío no demuestra un rango numérico. La elección de compiladores actuales, el respaldo en el mismo lenguaje y la revisión cualitativa separada siguen esa política, no los filtros antiguos de abajo. Cada medición actual exige Accepted del código exacto. Los números antiguos siguientes son observaciones históricas, no afirmaciones de admisión actual.

Perfil histórico ya sustituido: la instantánea de noviembre de 2026 exigía para C++ el 15% superior o los diez primeros en tiempo y memoria, y para las demás familias el primer puesto en ambas métricas. Los empates compartían puesto. Las etiquetas de muestras vacías eran solo contabilidad y no demostraban rendimiento competitivo. Los puestos guardados de abajo pertenecen a ese perfil histórico.

Los filtros históricos del 1–2 de noviembre de 2026 excluían nuestro autor y registros antiguos inferiores a 0.015 s, exigían ID >=10770000 fuera de C++ y usaban las primeras 1000 filas de memoria C++ elegibles. Los tiempos inferiores a 0.015 s se trataban como 0.015 s. El corte por ID era fijo, no una fecha exacta. Estos filtros se conservan solo para interpretar las cifras históricas siguientes.

- C++: base didáctica preferida `1490_math.cpp`; fuente que cubre `1490_math.cpp`; puestos tiempo/memoria 1/15, registros de otros autores 93/93.

- Go: base didáctica preferida `1490_math.go`; fuente que cubre `1490_math.go`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

- Java: base didáctica preferida `1490_math.java`; fuente que cubre `1490_two_pointers.java`; puestos tiempo/memoria 4/2, registros de otros autores 4/4.

- Python/PyPy: base didáctica preferida `1490_math.py`; fuente que cubre `1490_two_pointers.py`; puestos tiempo/memoria 14/1, registros de otros autores 15/15.

- Rust: base didáctica preferida `1490_math.rs`; fuente que cubre `1490_two_pointers.rs`; puestos tiempo/memoria 2/1, registros de otros autores 1/1.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1490_math.cpp](1490_math.cpp) | G++ 13.2 x64 | math | O(R) | AC | 0.015 s | 128 KB | 11287181 |
| [1490_math.go](1490_math.go) | Go 1.14 x64 | math | O(R) | AC | 0.031 s | 1088 KB | 11287183 |
| [1490_math.java](1490_math.java) | Java 1.8 | math | O(R) | AC | 0.109 s | 1612 KB | 11287185 |
| [1490_math.py](1490_math.py) | Python 3.12 x64 | math | O(R) | AC | 0.078 s | 472 KB | 11287184 |
| [1490_math.rs](1490_math.rs) | Rust 1.75 x64 | math | O(R) | AC | 0.031 s | 232 KB | 11287186 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1490_two_pointers.java](1490_two_pointers.java) \* | Java 1.8 | two_pointers | O(R) time; O(1) working state | AC | 0.125 s | 456 KB | 11307985 |
| [1490_two_pointers_optimized.java](1490_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(R) time; O(1) working state | AC | 0.078 s | 352 KB | 11327524 |
| [1490_two_pointers.py](1490_two_pointers.py) \* | PyPy 3.10 x64 | two_pointers | O(R) time; O(1) working state | AC | 0.234 s | 308 KB | 11309772 |
| [1490_two_pointers.rs](1490_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(R) time; O(1) working state | AC | 0.031 s | 36 KB | 11309706 |
| [1490_math_optimized.go](1490_math_optimized.go) | Go 1.14 x64 | math | O(R) | AC | 0.015 s | 936 KB | 11333036 |
| [1490_two_pointers_optimized.rs](1490_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(r) time; O(1) space | AC | 0.015 s | 76 KB | 11328689 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
