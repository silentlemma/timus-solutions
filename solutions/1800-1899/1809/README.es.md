# 1809. Chapáev y las patatas

[Timus 1809](https://acm.timus.ru/problem.aspx?space=1&num=1809) · dificultad 598 · implementation

Problema original de Dmitry Ivankov, de la subregión oriental del NEERC 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cuatro patatas están en celdas distintas de un tablero de 20 × 20. Una
patata puede disparar a otra si comparten fila o columna sin ninguna
patata entre ellas. Mover el menor número de patatas a celdas libres
para que cada patata pueda disparar exactamente a otra.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

Cuatro líneas con las coordenadas x e y de las patatas, de 1 a 20.

## Salida

Las nuevas coordenadas en el mismo orden. Se acepta cualquier
respuesta óptima.

## Evaluación

El checker local acepta cualquier disposición final óptima en el orden original. Exige exactamente ocho tokens de coordenadas enteras, cuatro celdas distintas dentro del tablero20×20 y exactamente un vecino visible por figura, con bloqueos. Compara el número de pares de coordenadas cambiados con la disposición de referencia guardada o generada; no demuestra por sí mismo el óptimo. El espacio en blanco puede variar y se acepta otra solución óptima válida.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 3
6 6
10 12
10 15
```

Salida:

```
3 6
6 6
10 12
10 15
```

## Solución

El grafo de visibilidad debe formar dos parejas separadas. Comprobar cero movimientos y después probar cada figura en cada celda del tablero. Las versiones básicas comprueban explícitamente visibilidad y bloqueos. Si un movimiento no basta, enumerar las seis elecciones de dos figuras que mover. Para cada una probar ambas celdas entre las ocho vecinas ortogonales de las figuras fijas, más una pareja vertical aparte en una columna no usada y dos filas consecutivas no usadas por las fijas. Rechazar solapamientos y celdas fuera del tablero.

Esta búsqueda restringida es completa considerando las seis elecciones. Si alguna pareja original comparte fila o columna, conservarla y construir la otra en líneas libres. En otro caso los cuatro x y los cuatro y son distintos. Conservar los x mínimo y máximo: su diferencia es al menos tres. Elegir una vecina horizontal interior al tablero para cada una; las dos filas difieren y las cuatro columnas son distintas, por lo que solo se ven las parejas deseadas. Los candidatos están en la enumeración. No se requiere que cualquier elección arbitraria de figuras fijas admita vecinas. Probar cero, uno y dos movimientos minimiza el número; una prueba aleatoria no sustituye esta demostración.

En el ejemplo propio las dos últimas figuras ya forman una pareja vertical. Mover(3,3)a(3,6)la empareja horizontalmente con(6,6)sin aristas extra. Basta un movimiento; cero falla porque las primeras dos están aisladas.

Tres figuras en una fila o columna son imposibles en una solución válida: una interior ve a las vecinas más próximas en ambas direcciones. Por tanto, tras excluir celdas repetidas, que cada figura tenga exactamente otra en su fila o columna equivale a la condición de visibilidad. Esto justifica los validadores compactos Java/Rust aunque no busquen bloqueos.

Precauciones: cuatro figuras colineales son inválidas y ninguna puede ver a un miembro de la otra pareja. Los segmentos horizontal y vertical pueden cruzarse en una celda vacía, como en el test07; eso no alinea dos figuras de parejas distintas. Los movimientos se cuentan por identidad en el orden original, no por el conjunto de celdas ocupadas.

O(1) en las tablas usa cuatro figuras y lado20 fijos. Con lado variableS, las versiones básicas y Java compacto prueban O(S²) candidatos de un movimiento; cada validación es constante. Python básico materializa las S² celdas y ocupa O(S²); los demás arreglos de búsqueda son constantes. Python y ambos Rust retienen toda la entrada, O(I) bytes adicionales. Rust compacto prueba como máximo siete representantes por eje y figura movida, por lo que su búsqueda y arreglos son constantes; el String de entrada sigue ocupando O(I). En las restricciones reales todo tiene tamaño constante.

## Soluciones optimizadas

Java compacto usa BufferedInputStream y lectura de bytes en lugar de Scanner, reutiliza arreglos de coordenadas y grados, rechaza solapamientos y cuenta compañeros de fila/columna. No traza explícitamente vecinos visibles. Si fallan cero y un movimiento, conserva las figuras0y1 y elige dos filas distintas ocupadas por ninguna. Si las fijas están alineadas, pone ambas movidas en una columna libre; en otro caso pone una en la columna de cada fija. No introduce igualdades indeseadas; la primera fila libre≤3,la segunda≤4yuna columna libre≤3, dentro del tablero. Construye directamente el caso de dos movimientos. Accepted11317164:0.109s/384KB frente al básico11321915:0.156s/1780KB; son pares observados, no efectos aislados de cada cambio.

Rust compacto usa la misma equivalencia de grados. Incluye cada coordenada fija distinta y un representante de cada intervalo no vacío, también fuera de los extremos. Tres valores fijos dan como máximo siete representantes por eje. Igualdad y orden respecto a las fijas no cambian dentro del intervalo, así que una solución de un movimiento tiene representante; la figura movida también debe alinearse con alguna fija. Para dos movimientos mantiene la búsqueda básica de seis parejas y celdas vecinas/pareja aparte. Accepted11322514:0.046s/228KB frente al básico11321919:0.062s/236KB. Un solo tic de diferencia no demuestra una aceleración reproducible.

## Notas por lenguaje

Se conservan los siete fuentes Accepted, las versiones sencillas y los comentarios sustanciales. C++ usa scanf y vectores temporales; Go usa fmt.Scan y copias de pequeños slices; Java básico usa Scanner y arreglos clonados; Python guarda400celdas y tokens; ambos Rust leen el String completo. Java compacto reduce asignaciones y construye directamente dos movimientos; Rust compacto reduce candidatos de un movimiento. Los básicos C++/Go/Python ya cumplen los [criterios de clasificación](../../RATING_CRITERIA.md) cacheados y no necesitan archivos optimizados duplicados. Las métricas siguen ligadas a sus fuentes Accepted exactos; las pruebas locales acreditan corrección, no tiempo del juez.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1809_implementation.cpp](1809_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 188 KB | 11321917 |
| [1809_implementation.go](1809_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1124 KB | 11321831 |
| [1809_implementation.java](1809_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.156 s | 1780 KB | 11321915 |
| [1809_implementation.py](1809_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.109 s | 848 KB | 11328309 |
| [1809_implementation.rs](1809_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.062 s | 236 KB | 11321919 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1809_implementation_optimized.java](1809_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 384 KB | 11317164 |
| [1809_implementation_optimized.rs](1809_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.046 s | 228 KB | 11322514 |
