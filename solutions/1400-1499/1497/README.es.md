# 1497. Cortar un cuadrado

[Timus 1497](https://acm.timus.ru/problem.aspx?space=1&num=1497) · dificultad 304 · implementation

Problema original de Alexander Toropov, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Una hoja cuadriculada de N × N (3 ≤ N ≤ 1000) se corta en una pieza
negra (casillas 1) y una blanca (casillas 0), ambas conexas por los
lados. Las piezas están juntas sobre una mesa. ¿Se puede alejar una de
la otra sin levantar ninguna de la mesa? Hay que escribir «Yes» o
«No».

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y luego N filas de N caracteres 0 y 1.

## Salida

«Yes» o «No».

## Comprobación

El repositorio compara toda la salida tras quitar solo el espacio en blanco final. Los espacios iniciales, cambios del espaciado interno y tokens extra son significativos: es comparación exacta de texto, no de tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
10001
10001
10001
11111
11111
```

Salida:

```
Yes
```

### Ejemplo 2

Entrada:

```
5
11011
11011
10001
11111
11111
```

Salida:

```
No
```

## Solución

Alejar una pieza es lo mismo que mover la otra en sentido contrario,
así que solo hay que mover la pieza negra. Puede salir hacia arriba
cuando ninguna columna tiene una casilla blanca encima de una negra, y
lo mismo hacia abajo, la izquierda y la derecha. Un deslizamiento en
diagonal no añade nada: cada arista entre las piezas debe mirar en
contra del movimiento, y entonces los dos deslizamientos por los ejes
que forman la diagonal también están libres. Así que basta comprobar
las cuatro direcciones, con una pasada por la hoja para cada una.
`O(N²)`.

Las versiones sencillas con matriz guardada usan O(N²) tiempo en hasta cuatro recorridos direccionales y O(N²) memoria matricial. C++ guarda celdas; Go y Java todas las filas; Rust conserva el texto completo y O(N) vistas prestadas, sin copiar otra matriz. Python sencillo guarda las filas, crea una lista inversa de referencias y una transpuesta de N cadenas y recorre esas vistas; la transposición también cuesta O(N²) tiempo y memoria. Las tuplas temporales de columnas de `zip` tienen O(N) referencias. Los lectores completos retienen además I bytes; el estado de cada recorrido es O(1). Esto difiere de O(N) estado por filas de los archivos optimizados en flujo.

Detalles a tener en cuenta:

- una pieza rodeada por la otra nunca puede salir (prueba 03, gen2);
- un solo gancho, aunque mida una casilla, traba las piezas (pruebas
  05, 07, gen4);
- un corte en escalera se separa a lo largo de un eje, aunque sus
  aristas miren en dos sentidos (prueba 04, gen1).

## Soluciones optimizadas

`1497_implementation_optimized.cpp`. Conserva los cuatro indicadores de dirección monótona. SSE2 compara dieciséis celdas y convierte cada bloque en una máscara; los desplazamientos detectan cambios horizontales, un acarreo une bloques y las máscaras de la fila anterior detectan cambios verticales. Se enmascara el último bloque parcial y se rellena el arreglo para que las cargas vectoriales queden dentro de él. El objetivo x64 incluye SSE2 y no requiere AVX. Un búfer de entrada de 16 KiB sustituye la lectura carácter a carácter. Tiempo O(N²), espacio auxiliar O(N), con rechazo anticipado.

Accepted del fuente exacto #11326995: 0.015 s / 92 KB. Muestra G++ 13.2 guardada el 2026-11-20: tiempo 1/46, memoria 1/46. Se conservan los fuentes didácticos.

Son específicamente `1497_implementation_optimized.cpp` y `1497_implementation_optimized.go` los que prueban cuatro sentidos en una pasada por filas y O(N) estado de filas. Las transiciones horizontales descartan un sentido horizontal y las verticales uno vertical; cuatro indicadores conservan los posibles. C++ usa las máscaras SIMD descritas arriba y Go sus búferes por filas. C++/Go sencillos guardan la matriz y recorren direcciones; Java y Rust sencillos también la guardan y Python sencillo materializa vistas transpuestas/inversas. El nombre del lenguaje no identifica por sí solo una pasada ni su memoria.

## Notas por lenguaje

La auditoría actual exacta admite Go, Java y Rust sencillos, reutilizados sin duplicados. Python sencillo no cumple el umbral rápido actual; `1497_bitmask_optimized.py` cubre Python conservando el archivo legible de matriz guardada. C++ se cubre con su optimizado. Admisión y marcas siguen los [criterios comunes](../../RATING_CRITERIA.md), con solo tiempo por debajo de 1024 KB y referencia para grupos pequeños; no hay otra meta lingüística de primer puesto.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1497_bitmask_optimized.py`. Se recorre cada fila binaria una vez. Las búsquedas en bytes comprueban inversiones horizontales y las máscaras de columnas las verticales respecto a filas anteriores. Se verifican las mismas cuatro direcciones en O(n²) tiempo y O(n) espacio sin guardar la matriz. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328775 (Python 3.12 x64): **0.093 s / 832 KB**. Comparación archivada: `1497_implementation.py` (Python 3.12 x64) — 0.109 s / 4276 KB (#11287235).

Pendiente de validar código exacto: `1497_bitmask_optimized.py` da nombre a constantes numéricas existentes exigidas por el linter estructural. Valores, condiciones y algoritmo no cambian. Accepted #11328775 y la tabla pertenecen a los bytes anteriores. Las afirmaciones de cobertura de ese archivo describen la revisión Accepted anterior; esta necesita un Accepted nuevo para confirmar métricas y cobertura.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1497_implementation.cpp](1497_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.031 s | 868 KB | 11287233 |
| [1497_implementation.go](1497_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.046 s | 2192 KB | 11287234 |
| [1497_implementation.java](1497_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.109 s | 2952 KB | 11287236 |
| [1497_implementation.py](1497_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.109 s | 4276 KB | 11287235 |
| [1497_implementation.rs](1497_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.031 s | 2116 KB | 11287237 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1497_implementation_optimized.cpp](1497_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N²) | AC | 0.015 s | 92 KB | 11326995 |
| [1497_implementation_optimized.go](1497_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N²) | AC | 0.031 s | 904 KB | 11310460 |
| [1497_bitmask_optimized.py](1497_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(n²) time; O(n) row/bit state | AC | 0.078 s | 792 KB | 11333496 |
