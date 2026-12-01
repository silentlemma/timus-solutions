# 1572. El Gran Pozo de Yekaterinozavodsk

[Timus 1572](https://acm.timus.ru/problem.aspx?space=1&num=1572) · dificultad 146 · geometry

Problema original de Alexander Ipatov y Alex Samsonov, del USU Junior Contest (XIV Campeonato Abierto por Equipos de Programación para Escolares de la Región de Sverdlovsk), octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

La boca de un pozo y hasta 100 tapas de alcantarilla son cada una un
círculo (tipo 1, tamaño = radio), un cuadrado (tipo 2) o un triángulo
equilátero (tipo 3, tamaño = lado), con tamaños enteros 1 … 100. Una
tapa plana se puede girar y mover en el espacio de cualquier manera. Hay
que contar las tapas que se pueden echar al pozo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El tipo y el tamaño del pozo, y luego N (1 ≤ N ≤ 100) y el tipo y el
tamaño de cada tapa.

## Salida

El número de tapas que caben.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 10
3
3 20
1 5
2 11
```

Salida:

```
2
```

### Ejemplo 2

Entrada:

```
1 5
2
2 10
1 6
```

Salida:

```
1
```

## Solución

Una tapa puesta de canto y empujada hacia abajo corta el plano de la
boca a lo largo de cuerdas paralelas de sí misma, así que pasa cuando,
en alguna dirección, su cuerda más larga cabe en la boca. La mejor
dirección da para un círculo el diámetro 2 r, para un cuadrado el lado a
y para un triángulo la altura a·√3/2 (las cuerdas paralelas a una
altura). La boca admite segmentos hasta el más largo suyo: el diámetro
del círculo 2 R, la diagonal del cuadrado A·√2 y el lado del triángulo A.

Elevadas al cuadrado y multiplicadas por 4, todas estas longitudes son
enteras: 16 r², 4 a² y 3 a² para las tapas, 16 R², 8 A² y 4 A² para el pozo,
así que la comparación es exacta y una tapa que justo toca los bordes
pasa. `O(N)`. Las respuestas coinciden con un programa independiente
para cada par de pozo y tapa de cualquier forma y tamaño.

Detalles a tener en cuenta:

- el tamaño de un círculo es su radio, no su diámetro;
- un triángulo pasa por su altura, no por su lado, así que un triángulo
  de lado 16 aún entra en un pozo cuadrado de lado 10 (prueba 06);
- los tamaños iguales pasan: un cuadrado de lado 10 pasa por un círculo
  de radio 5 (el segundo ejemplo), así que las comparaciones en coma
  flotante requieren cuidado.

El trabajo geométrico es O(N) y el estado numérico O(1): valor del hueco, un par de tapa y contador. C++/Go/Java sencillos procesan al leer con búferes habituales. Python sencillo retiene tokens y lista de N pares, O(I+N); Rust sencillo retiene String y Vec numérico, también O(I+N). Rust optimizado descarta cada tapa y usa búferes acotados. Python optimizado también descarta tapas y analiza bloques de 4096 bytes; ocupa O(B+T), con bloque fijo B y token pendiente T, aparte de la geometría constante. No se necesita una tabla DP de N celdas.

## Soluciones optimizadas

`1572_geometry_optimized.py` sigue idéntico. Su Accepted exacto CPython 3.12 #11325457 es 0.078 s / 720 KB. El corte guardado 20 de noviembre de 2026 registraba tiempo 4/28 y memoria 18/28; bajo 1024 KB solo cuenta tiempo, cumple los diez primeros y no hay marca Python. El PyPy 3.10 anterior #11325701 con 0.140 s / 264 KB se conserva como comparación histórica separada. Son pares de ejecuciones distintas y no se combinan; se conservan los docentes.

`1572_geometry_optimized.py`. Conserva comparación exacta de cuerdas cuadradas por NARROWEST/WIDEST, incluida igualdad. Lee, compara cuadrado escalado y descarta cada tapa, sin lista. O(n) tiempo y estado geométrico constante más buffers. Vacía respuesta antes de salir del intérprete; conserva derivación sencilla.

Frente a `1572_geometry.py`: CPython seleccionado, tiempo 0.093 s → 0.078 s; memoria 384 KB → 720 KB. El tiempo baja 16.13%, pero la memoria sube 87.5%; se admite por puesto temporal, no por mejora del 30%. Arriba se conserva la medición anterior PyPy de 0.14 s / 264 KB como alternativa de memoria.

`1572_geometry_optimized.rs`. Conserva comparación exacta de cuerdas cuadradas mediante factores NARROWEST/WIDEST, incluida igualdad. Lee cada tapa, compara cuadrado escalado u64 y descarta, sin vector completo. Salida directa sustituye formato. O(n) tiempo y O(1) espacio auxiliar; conserva derivación geométrica y fuente básica.

Frente a `1572_geometry.rs`: tiempo 0.031 s → 0.046 s; memoria 228 KB → 60 KB.

La solución optimizada en Java analiza los números a mano desde un búfer
de 4 KB que se llena desde `System.in`, en lugar de crear un `Scanner`,
así que la JVM no carga el escáner ni sus expresiones regulares; la
comparación de las longitudes al cuadrado es la misma:
{1572_geometry_optimized.java}.

### Mejora medida

Los pares describen el compromiso observado de cada implementación. La admisión actual sigue la política común, solo tiempo bajo 1024 KB; no exige una mejora universal del 30%. El Python elegido cumple tiempo y los porcentajes Java siguientes mantienen sus propios pares. Una reducción negativa indica mayor coste.

- `1572_geometry_optimized.java`: reducción de tiempo +44.29%; reducción
  de memoria +80.86%; base: `1572_geometry.java`.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

La cobertura actual usa C++/Go/Rust sencillos sin cambios y Java/Python optimizados distintos. Los docentes Java/Python siguen aunque sus propias métricas no cumplan. Rust tiene evidencia numérica elegible de su familia; la antigua admisión sin rivales por mejora está obsoleta. No cambian hashes, ejemplos / pruebas ni pares Accepted.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry.cpp](1572_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 128 KB | 11287799 |
| [1572_geometry.go](1572_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1072 KB | 11287801 |
| [1572_geometry.java](1572_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.140 s | 1776 KB | 11287805 |
| [1572_geometry.py](1572_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.093 s | 384 KB | 11287803 |
| [1572_geometry.rs](1572_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 228 KB | 11287810 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry_optimized.java](1572_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.078 s | 340 KB | 11304529 |
| [1572_geometry_optimized.rs](1572_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n) time; O(1) space | AC | 0.046 s | 60 KB | 11325506 |
| [1572_geometry_optimized.py](1572_geometry_optimized.py) | Python 3.12 x64 | geometry | O(n) time; O(1) state plus bounded token buffers | AC | 0.078 s | 720 KB | 11325457 |
