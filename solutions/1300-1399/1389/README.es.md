# 1389. Obras en las carreteras

[Timus 1389](https://acm.timus.ru/problem.aspx?space=1&num=1389) · dificultad 552 · dp

Problema original de Dmitry Ivankov y Alexander Ipatov, del campus de entrenamiento de verano de Petrozavodsk, agosto de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

N ≤ 100 000 ciudades están unidas por N − 1 carreteras de doble sentido
de modo que se puede ir de cualquier ciudad a cualquier otra: las
carreteras forman un árbol. Hay que cerrar por obras tantas carreteras
como sea posible, con a lo sumo una carretera cerrada en cada ciudad.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

2 ≤ N ≤ 100000, M=N−1. Siguen M líneas con extremos a,b en 1..N. Las carreteras son no dirigidas y forman un árbol conexo.

## Salida

El número K de carreteras cerradas y luego las K carreteras escritas
como en la entrada.

## Comprobación

El verificador semántico lee K y exactamente 2K tokens de extremos. K debe igualar el tamaño máximo esperado; cada carretera conserva orientación de entrada, sigue orden creciente de entrada y no comparte ciudad con otra seleccionada. Acepta otros emparejamientos máximos con esas convenciones; las diferencias de espacio no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 5
3 1
1 4
4 2
4 5
5 6
```

Salida:

```
3
3 1
4 2
5 6
```

## Solución

Las carreteras cerradas forman un emparejamiento, y el emparejamiento
máximo de un árbol se halla de forma voraz desde las hojas. Tomemos una
hoja y su único vecino: algún emparejamiento máximo usa la carretera
entre ellos, porque un emparejamiento que use otra carretera en ese
vecino puede cambiarla por esta. Así que se recorren las ciudades en
orden inverso de una búsqueda en anchura desde la ciudad 1 y se cierra
la carretera al padre siempre que sus dos extremos sigan libres. El
orden de la búsqueda en anchura sustituye a la recursión, que
puede desbordar la pila en un camino de 100 000 ciudades. `O(N)`.

Detalles a tener en cuenta:

- las carreteras se imprimen como están escritas en la entrada y en el
  orden de la entrada; el juez parece rechazar otros órdenes de una
  respuesta correcta, así que las soluciones marcan las carreteras
  elegidas y las imprimen en una sola pasada;
- un camino de 100 000 ciudades puede ser demasiado profundo para la
  recursión (prueba generada 1);
- una estrella solo permite una carretera (prueba 03 y prueba generada
  3).

Las respuestas se compararon en 300 árboles aleatorios de hasta 11
ciudades con una búsqueda sobre todos los conjuntos de carreteras. Las
pruebas se juzgan con un verificador que exige el número esperado de
carreteras, cada una escrita como en la entrada, en el orden de la
entrada y sin ninguna ciudad en dos de ellas.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1389_dp.rs` se ha revalidado individualmente frente a `1389_dp_optimized.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

C++/Go/Rust conservan matching de hojas en BFS inverso: un vértice libre más profundo puede emparejarse con su padre libre por intercambio. Arreglos uint32 head/to/next sustituyen listas por vértice y extremos duplicados. Carretera i usa2i (a→b original) y2i+1 (b→a), xor1 invierte; los mismos registros recuperan orientación original. Arista padre+1 con centinela0 permite omitir su inversa sin arreglo adicional de padre/visitado. Orden BFS preasignado, ocupación un byte. Tras BFS no se vuelven a recorrer enlaces: sus bits altos libres marcan carreteras elegidas. Pasada final conserva orden/orientación de entrada. Enlaces<200000, lejos de bit31; camino100000 iterativo. Tiempo/espacio O(N), E/S acotada sin texto completo ni respuesta retenida. Bases conservadas; Java/Python reutilizan admitidas.

El envío aceptado en Rust 1.75 x64 tarda 0.078 s frente a 0.031 s de la base y usa 2 768 KB frente a 16272 KB.

Java reutiliza su base con ambas métricas 1/12. Python también reutiliza la base, por otra regla: seis rivales CPython exactos eligen la tercera referencia, límites 0.62790 s / 53580.80 KB. Accepted #11285897, 0.343 s / 49940 KB, requiere y cumple ambas; se elimina su asterisco obsoleto. Los [criterios comunes](../../RATING_CRITERIA.md) excluyen memoria sólo estrictamente bajo 1024 KB; exactamente 1024 KB requiere ambas. Se excluyen rivales bajo 0.015 s y sólo nuestro tiempo usa suelo. C++ rápido cumple ambas 1/50; Go base/rápido cumple frente a un rival antiguo del mismo lenguaje. Se conservan bases útiles sin copias idénticas.

## Notas por lenguaje

Java usa StreamTokenizer y un arreglo plano de índices de carreteras estilo CSR; Python y Rust sencillo retienen entrada completa y salida formateada. Rust rápido usa entrada C, E/S de caracteres y arreglos uint32 planos, conservando orientación por pares de índices de aristas dirigidas.

Rust no tiene registros rivales elegibles: el ranking numérico es desconocido, no un fallo medido; se conserva el asterisco rápido por ese estado. La revisión previa de lote asistida por modelo estaba ligada al sencillo `1389_dp.rs`, no a `1389_dp_optimized.rs`.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1389_dp.cpp](1389_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.156 s | 6968 KB | 11285891 |
| [1389_dp.go](1389_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.078 s | 16820 KB | 11285893 |
| [1389_dp.java](1389_dp.java) | Java 1.8 | dp | O(N) | AC | 0.125 s | 7304 KB | 11285902 |
| [1389_dp.py](1389_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.343 s | 49940 KB | 11285897 |
| [1389_dp.rs](1389_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.031 s | 16272 KB | 11285909 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1389_dp_optimized.cpp](1389_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.031 s | 2536 KB | 11315786 |
| [1389_dp_optimized.go](1389_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.046 s | 3948 KB | 11315793 |
| [1389_dp_optimized.rs](1389_dp_optimized.rs) \* | Rust 1.75 x64 | dp | O(N) | AC | 0.078 s | 2768 KB | 11315796 |

\* Accepted; clasificación numérica Rust rápida desconocida por falta de rivales elegibles, no un fallo medido. La revisión antigua del Rust sencillo necesita nueva vinculación del enunciado.
