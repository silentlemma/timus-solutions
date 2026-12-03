# 1563. Contar nombres completos repetidos

[Timus 1563](https://acm.timus.ru/problem.aspx?space=1&num=1563) · dificultad 54 · hashing

Problema original de Vladimir Yakovlev, del XII Campeonato de Programación de la Universidad Estatal de los Urales, 6 de octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados N nombres completos de tiendas en orden (N ≤ 1000), cuente los que ya aparecieron en una línea anterior. Cada aparición posterior a la primera suma uno. Un nombre contiene entre 1 y 30 letras latinas y espacios; los espacios son significativos y no hay dos nombres que difieran solo en mayúsculas y minúsculas.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primero1 ≤ N ≤1000, luego N líneas completas de nombres. Cada nombre tiene1…30letras latinas o espacios; cuentan los espacios iniciales, finales y repetidos. No hay dos nombres distintos que difieran solo en mayúsculas; no normalice espacios ni letras.

## Salida

El número de tiendas repetidas.

## Evaluación

Las pruebas comparan todo el texto quitando solo blancos finales. Emita un entero de repeticiones. Blancos iniciales, texto interno y tokens extra son significativos. Los espacios de los nombres de entrada forman parte del nombre y no siguen la regla de blancos finales de salida.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
Blue Hall
Blue  Hall
Blue Hall
Oak
Oak 
Oak
Blue  Hall
Oak 
```

Salida:

```
4
```

## Solución

Cada tienda posterior a la primera con su nombre es una repetición, así
que la respuesta es N menos el número de nombres distintos, contados con
un conjunto hash. Un nombre es la línea entera, espacios incluidos, así
que las líneas se leen completas y solo se quita el fin de línea.
Tiempo esperado `O(N)`.

Detalles a tener en cuenta:

- los nombres tienen espacios, así que leerlos palabra a palabra los
  parte (pruebas 03, gen3);
- un espacio de más o de menos da otro nombre (prueba 03);
- un nombre puede ser prefijo de otro (prueba 05).

Con U nombres distintos, longitud máxima L≤30 e I bytes, el trabajo esperado del conjunto hash es O(NL+I). Una cota genérica con muchas colisiones es O(N²L+I), no tiempo lineal garantizado. Los nombres distintos ocupan O(UL)bytes más entradas; Python/Rust que leen todo retienen además O(I)texto y O(N)referencias de líneas. Python de bytes en flujo solo conserva nombres distintos. El contador usa O(1)estado numérico. El O(N)de la tabla supone L acotada y comportamiento hash esperado.

C++ optimizado reserva además un arreglo de cubetas para N nombres antes de leerlos: su espacio auxiliar es O(N + UL), incluidas O(N) cubetas aun cuando U es pequeño.

## Soluciones optimizadas

La solución optimizada en C++ guarda el mismo conjunto de nombres. Lee
cada línea carácter a carácter en un búfer de 30 caracteres en lugar de
`getline` y reserva el conjunto para `N` nombres de antemano: 300 KB en
lugar de 512 KB, con el mismo tiempo.

Leer cada nombre como bytes y añadirlo directamente a un conjunto, conservando los espacios del nombre. El envío aceptado 11324219 tardó 0.078 s y usó 456 KB. La versión sencilla tardó 0.078 s y usó 516 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1563_hashing_optimized.rs` solo cambia el análisis del primer N positivo con un ayudante decimal directo. Sigue leyendo todo en String, creando Vec de líneas prestadas e insertando nombres completos en HashSet; no sustituye hash ni almacenamiento de líneas. El caso del mínimo entero con signo no se usa para N en1…1000. Los0.031s/464KB frente a0.046s/476KB son una pequeña diferencia entre ejecuciones, no un nuevo algoritmo asintótico ni aceleración garantizada.

Accepted #11328568 (Rust 1.75 x64): **0.031 s / 464 KB**. Comparación archivada: `1563_hashing.rs` (Rust 1.75 x64) — 0.046 s / 476 KB (#11287697).

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Todos cuentan nombres exactos completos con conjuntos/mapas hash. C++ optimizado reserva capacidad y usa30caracteres de entrada; Python de bytes lee líneas en flujo sin decodificar. Rust optimizado solo cambia el análisis del contador. Cada familia ya tiene cobertura sencilla sin cambios que cumple; se conservan implementaciones Accepted distintas por sus compromisos de I/O o representación, sin duplicar archivos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1563_hashing.cpp](1563_hashing.cpp) | G++ 13.2 x64 | hashing | O(N) | AC | 0.015 s | 512 KB | 11287691 |
| [1563_hashing.go](1563_hashing.go) | Go 1.14 x64 | hashing | O(N) | AC | 0.031 s | 1144 KB | 11287693 |
| [1563_hashing.java](1563_hashing.java) | Java 1.8 | hashing | O(N) | AC | 0.078 s | 660 KB | 11287696 |
| [1563_hashing.py](1563_hashing.py) | Python 3.12 x64 | hashing | O(N) | AC | 0.078 s | 516 KB | 11287695 |
| [1563_hashing.rs](1563_hashing.rs) | Rust 1.75 x64 | hashing | O(N) | AC | 0.046 s | 476 KB | 11287697 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1563_hashing_optimized.cpp](1563_hashing_optimized.cpp) | G++ 13.2 x64 | hashing | O(N) | AC | 0.015 s | 300 KB | 11303620 |
| [1563_hashing_optimized.py](1563_hashing_optimized.py) | Python 3.12 x64 | hashing | O(N) | AC | 0.078 s | 456 KB | 11324219 |
| [1563_hashing_optimized.rs](1563_hashing_optimized.rs) | Rust 1.75 x64 | hashing | O(N) | AC | 0.031 s | 464 KB | 11328568 |
