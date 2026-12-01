# 1185. La muralla más corta a una distancia dada de un castillo poligonal

[Timus 1185](https://acm.timus.ru/problem.aspx?space=1&num=1185) · dificultad 301 · geometry

Problema original de Sergey Volchenkov y Roman Elizarov, del concurso regional ACM ICPC del noreste de Europa 2001–2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un castillo es un polígono simple con `3 ≤ N ≤ 1000` vértices enteros
dados en sentido horario. Hay que hallar la longitud de la muralla cerrada
más corta a su alrededor que nunca se acerque al castillo a menos de `L`
pies, redondeada a pies enteros.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primera línea: cantidad entera N de vértices y distancia entera L,
3<=N<=1000 y 1<=L<=1000; solo L se mide en pies.
Siguen N pares enteros (x,y), -10000<=x,y<=10000, también en pies.
Vértices distintos en sentido horario; los lados solo se tocan
en extremos comunes de lados adyacentes.

## Salida

La longitud en pies, con un error de a lo sumo 8 pulgadas.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 2
0 0
0 6
8 6
4 3
8 0
```

Salida:

```
41
```

## Solución

La muralla más corta es convexa y rodea la envolvente convexa del
castillo; es el conjunto de puntos a distancia exactamente `L` de la
envolvente. A lo largo de cada lado de la envolvente
corre en paralelo a distancia `L`, sumando la longitud del lado. En cada
vértice de la envolvente gira por un arco de radio `L` el ángulo exterior
de ese vértice, y los ángulos exteriores de un polígono convexo suman una
vuelta completa. Así que la longitud es el perímetro de la envolvente más
`2πL`.

La envolvente sale de la cadena monótona de Andrew: se ordenan los
puntos, se construyen la cadena inferior y la superior y se descartan los
puntos que no giran a la izquierda, incluidos los colineales. Redondear
al pie más cercano deja un error de a lo sumo 6 pulgadas. `O(N log N)`.

Puntos, envolvente y espacio de ordenación usan O(N) memoria
viva. Retener I bytes de entrada suma O(I); Go analizador usa
ReadAll y Rust nativo un búfer acotado de 4096 bytes. Tiempo
O(I+N log N) para ordenación por comparación; Java primitivo
usa S(N) de arriba más recorrido lineal de envolvente.

Detalles a tener en cuenta:

- el castillo no tiene por qué ser convexo, así que su propio perímetro es
  demasiado largo; las entrantes quedan cubiertas por lados de la
  envolvente, como en el ejemplo;
- los vértices en medio de un lado recto no deben romper la envolvente,
  por eso se descartan los puntos colineales;
- la respuesta se redondea, no se trunca.

Las respuestas se compararon con una solución escrita aparte en 200
castillos aleatorios y en todas las pruebas.

## Soluciones optimizadas

`1185_geometry_optimized.java`. Conserva la envolvente por cadena monótona y su perímetro más 2πL, redondeando solo al final. Empaqueta cada punto en long: x con signo en los32 bits altos, y con el bit de signo invertido para mantener su orden en la mitad baja. La ordenación primitiva da el mismo orden lexicográfico. La envolvente usa índices int, sin objetos ni listas temporales. Productos cruzados exactos en long; solo longitudes usan hypot. Espacio O(N). Si S(N) es ordenar, el recorrido añade O(N); Java8 suele costar O(N log N), permitiendo conservadoramente un peor caso cuadrático.

Frente a `1185_geometry.java`: tiempo 0.140 s → 0.109 s; memoria 3144 KB → 556 KB.

La versión Go suma 10 000 a ambas coordenadas y empaqueta cada punto en un entero de 32 bits, con x en los bits altos. Al ordenar esos enteros se obtiene el orden lexicográfico. Se recorre en ambos sentidos y se reutiliza una pila para las dos cadenas monótonas. Al perímetro se le sigue sumando 2πL.

La caché ligada a fuentes confirma bases C++, Python, Rust, que
cubren sus familias sin copias. Java básico 0.140 s / 3144 KB no
cumple, Java optimizado 0.109 s / 556 KB cubre por tiempo (5/27).
Se conserva base significativa sin estrella. Go básico, empaquetado
y Accepted previo del analizador cumplen comparación exacta
aplicable. Fuentes optimizadas distintas permanecen junto a bases.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1185_geometry_parsing_optimized.go`. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

Accepted #11328893 (Go 1.14 x64): **0.015 s / 1072 KB**. Comparación archivada: `1185_geometry.go` (Go 1.14 x64) — 0.031 s / 1204 KB (#11283369).

El analizador Go actual solo nombra el modo ParseFloat intacto
de 64 bits requerido por el linter. Accepted #11328893
(0.015 s / 1072 KB), tabla y comparación son de bytes previos;
espera Accepted exacto nuevo. Entrada, envolvente y salida intactas.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1185_geometry_implementation_parsing_optimized.rs`: lectura nativa
acotada, escritura completa, descriptores binarios Windows y
entrada C. NativeNumbers convierte enteros con signo desde bytes,
salta blancos ASCII y recarga un búfer de 4096 bytes en lecturas
parciales. No conserva líneas completas ni sus fronteras. Puntos/
envolvente O(N), sin entrada completa ni reservas por token.
sort_unstable ordena in situ; geometría de cadena monótona intacta.

Accepted #11329170 (Rust 1.75 x64): **0.015 s / 124 KB**. Comparación archivada: `1185_geometry.rs` (Rust 1.75 x64) — 0.031 s / 264 KB (#11283379).

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md):
top-10/top-15% ordinario; con 1–10 rivales exactos, referencia y
mayor margen temporal entre 15% y un tic. Bajo 1024 KB solo tiempo;
Go básico 1204 KB y analizador 1072 KB necesitan ambas métricas,
con límite de un rival 0.031 s / 1292.60 KB. Go empaquetado 824 KB
solo tiempo. Python usa dos rivales exactos CPython 3.12, Rust
uno Rust 1.75. Comparación numérica conocida, no primer puesto
por muestra vacía. Sin requisito separado de primer lugar o 30%
de ganancia. Pares Accepted crudos conservados; observaciones
de caché, no puestos recién descargados.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1185_geometry.cpp](1185_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 236 KB | 11283368 |
| [1185_geometry.go](1185_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1204 KB | 11283369 |
| [1185_geometry.java](1185_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.140 s | 3144 KB | 11283377 |
| [1185_geometry.py](1185_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 752 KB | 11283372 |
| [1185_geometry.rs](1185_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.031 s | 264 KB | 11283379 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1185_geometry_optimized.go](1185_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 824 KB | 11310857 |
| [1185_geometry_optimized.java](1185_geometry_optimized.java) | Java 1.8 | geometry | O(N+S(N)) | AC | 0.109 s | 556 KB | 11325011 |
| [1185_geometry_parsing_optimized.go](1185_geometry_parsing_optimized.go) | Go 1.14 x64 | geometry, parsing | O(N log N) | AC | 0.031 s | 1072 KB | 11331020 |
| [1185_geometry_implementation_parsing_optimized.rs](1185_geometry_implementation_parsing_optimized.rs) | Rust 1.75 x64 | geometry, implementation, parsing | O(N log N) | AC | 0.015 s | 124 KB | 11329170 |
