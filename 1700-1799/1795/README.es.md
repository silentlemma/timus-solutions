# 1795. Maridos en una tienda

[Timus 1795](https://acm.timus.ru/problem.aspx?space=1&num=1795) · dificultad 253 · simulation

Problema original de Andrew Gein, del Concurso Regional de Programación por Equipos de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Una tienda tiene m productos en cantidades dadas, y n maridos hacen
cola delante de Mark, cada uno queriendo cierta cantidad de un
producto. En el mostrador, lo que lleva un minuto, un marido compra su
cantidad si hay suficiente, o se va si el producto no existe o se
agotó. Si hay algo pero no basta, deja pasar a la siguiente persona y
llama a casa, quedándose segundo; le dicen que se lleve el resto,
vuelve y lo compra todo si la cantidad no cambió, se va si no queda
nada, y si no, deja pasar a una persona más y vuelve a llamar. ¿Cuántos
minutos pasan antes de que Mark llegue al mostrador?

Tiempo límite: 1.0 segundo. Memoria límite:64MB. Cada llamada dura medio minuto y termina durante la visita de un minuto del siguiente cliente; no se suma otro medio minuto a la respuesta.

## Entrada

La primera línea contiene m (1≤m≤1000), seguida por m líneas `amount of name` con existencias iniciales. La siguiente línea contiene n (1≤n≤1000), seguida por n descripciones del mismo formato, en orden de cola antes de Mark. Cada cantidad es un entero entre1 y1000. Los nombres son cadenas no vacías de letras latinas minúsculas, de longitud máxima20; los nombres iniciales de la tienda son distintos. Un cliente puede pedir un producto ausente.

## Salida

El número de minutos.

## Evaluación

Se comparan los tokens; los espacios adicionales no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
4 of pears
2 of plums
4
6 of pears
1 of pears
5 of plums
1 of dates
```

Salida:

```
7
```

## Solución

Guardar la petición original y el stock positivo comunicado en la última llamada, inicialmente−1. Cada visita suma un minuto. Si alcanza para la petición original, vender esa cantidad; si coincide con lo recordado, vender todo; con cero, el cliente se va. En otro caso recordar el stock y dejar pasar exactamente una persona. Sin otro cliente, esa persona es Mark y termina la cuenta. El stock nunca aumenta, por lo que tras llamar no puede alcanzar de nuevo la petición original mayor. Cada transición conserva existencias y orden correctos, demostrando la simulación.

Hay como máximo2n visitas. Si A llama y B se va, asociar una llamada a una salida. Si B también llama, ninguna llamada cambió stock: A compra todo lo recordado y sale, y luego B sale (su producto quedó igual o A lo agotó). Dos llamadas se asocian a dos salidas. Las visitas sin llamada son salidas; la última llamada sin pareja puede adelantar a Mark. No puede haber un número cuadrático de llamadas. Go sencillo copia la cola restante en cada llamada, O(n²) de copias en total, no O(n³). Las demás colas sencillas insertan en posición1 en tiempo constante: simulación O(n), aparte del mapa.

Sean P=m, C=n, K=P+C e I bytes de entrada física; nombres≤20. C++ sencillo usa mapa ordenado, incluyendo entradas cero para desconocidos: O(K log(K+2)+I). Go sencillo tiene tiempo esperado O(C²+P+I); las otras bases hash, O(K+I) esperado. O(K²+I) es cota conservadora con colisiones para esas bases hash. Cola/mapas vivos ocupan O(K); tokens Python y ambos lectores Rust añaden O(I) para entrada completa. Go puede asignar O(C²) elementos de copias acumulados, sin afirmar que todos permanecen vivos simultáneamente.

En el ejemplo propio, clientes A,B,C,D en orden: A(llama por4 peras), B(compra1), A(llama por3), C(llama por2 ciruelas), A(compra3), C(compra2), D(no hay dátiles): siete minutos. Con un cliente todavía detrás del que llama, ese cliente pasa antes de Mark.

Las pruebas independientes incluyen explícitamente a Mark como centinela y modifican la cantidad pedida tras cada llamada, en lugar de copiar el estado de última existencia del fuente. Inventarios y colas pequeños exhaustivos, llamadas repetidas, dos llamadas sucesivas, desconocidos y máximos verifican semántica y cota de visitas.

## Soluciones optimizadas

Los seis fuentes compactos mantienen visitas lineales y resuelven nombres a IDs solo al leer. ID0 representa stock ausente; índice frontal e intercambio adyacente evitan copias de cola. Java separa orden de sus arreglos producto/petición/último stock. C++ ordenado cuesta O(K log(P+2)+I). C++ unordered_map reservado y mapas ID hash Go/Java/Python/Rust cuestan O(K+I) esperado, con cota conservadora O(KP+I) por colisiones; no todos son mapas ordenados. La simulación tras resolver nombres cuesta O(C).

C++ compacto usa scanf, C++ hash búfer fread4096 bytes y Go/Java/Python descripciones por línea. Rust compacto conserva la entrada String COMPLETA y toma claves prestadas: espacio O(P+C+I), no elimina la retención completa. Los otros compactos usan O(P+C) estructuras y búfer fijo/de línea. Nombres≤20, lectores por línea siguen el formato de una descripción por línea.

C++ hash sin cambios #11326987:0.015s/264KB. C++ ordenado antiguo #11308816:0.031s/272KB frente a base histórica0.031s/552KB; ahorrar memoria no basta para su tiempo. Compactos sin cambios Go #11308817:0.031s/1132KB frente a0.046s/6376KB; Java #11308818:0.093s/1076KB frente a0.125s/4688KB; Python #11308814:0.078s/612KB frente a0.078s/1100KB; Rust #11308820:0.031s/508KB frente a0.062s/632KB. Son observaciones del juez, no prueba aislada de aceleración; un tick fluctúa.

Los cinco fuentes sencillos conservan lógica ejecutable y comentarios sustantivos; solo se aclaró el comentario incorrecto sobre Mark. IDs y medidas en sus tablas describen bytes históricos Accepted, pendientes de nuevo Accepted para comentarios actuales. No se trasladan métricas antiguas a bytes cambiados. Los seis compactos permanecen idénticos a su propia evidencia Accepted.

## Notas por lenguaje

Aplicar [criterios comunes](../../RATING_CRITERIA.md): primeros10 O15% en todas las familias, solo tiempo bajo1024KB; con1–10 rivales del compilador exacto usar referencia prescrita y mayor tolerancia relativa/de un tick. Excluir tiempos ajenos bajo0.015s; sin requisito separado de primer puesto o mejora30%. Son comparaciones de caché, no nuevos puestos consultados.

C++ tiene53 rivales actuales: hash tiempo1/54 pasa, compacto ordenado47/54 falla y conserva estrella, base histórica47/54 falla. Memorias bajo1024KB comparan solo tiempo. Go tiene UN rival exacto #9237662,0.062s/1432KB, límites0.078s/1646.80KB. Base histórica0.046s/6376KB falla memoria; compacto sin cambios0.031s/1132KB pasa AMBAS y cubre Go. No es muestra vacía1/1.

Java tiene51 rivales: base histórica tiempo13/52 y memoria23/52 fallan; compacto sin cambios2/52 y6/52 pasan AMBAS. CPython tiene DOS exactos, no los nueve de familia (otros siete PyPy); segundo #10597733,0.203s/808KB da límites0.23345s/929.20KB. Base histórica0.078s/1100KB falla memoria; compacto0.078s/612KB compara solo tiempo y pasa. Compactos cubren Java/Python rápidos; bases legibles conservadas.

Rust no tiene actual, pero ampliación al mismo lenguaje da uno Rust1.45. Base histórica tiempo2/2 y compacto sin cambios1/2 pasan primeros10 ordinarios por tiempo bajo1024KB; regla escasa EXACTA no aplica a compilador histórico. Rust compacto conserva evidencia exacta, comentario base pendiente de reenvío. Cinco revisiones sencillas se siguen para nuevo Accepted; no se inventa puesto desconocido ni aprobación cualitativa.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1795_simulation.cpp](1795_simulation.cpp) | G++ 13.2 x64 | simulation | O(K log(K+2)+I) | AC | 0.015 s | 556 KB | 11333869 |
| [1795_simulation.go](1795_simulation.go) | Go 1.14 x64 | simulation | Expected O(C²+P+I); worst O(K²+I) | AC | 0.031 s | 6256 KB | 11333234 |
| [1795_simulation.java](1795_simulation.java) | Java 1.8 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.125 s | 4616 KB | 11333871 |
| [1795_simulation.py](1795_simulation.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.093 s | 1016 KB | 11333866 |
| [1795_simulation.rs](1795_simulation.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.031 s | 632 KB | 11333951 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1795_hashing_simulation.cpp](1795_hashing_simulation.cpp) | G++ 13.2 x64 | hashing, simulation | Expected O(K+I); worst O(KP+I) | AC | 0.015 s | 264 KB | 11326987 |
| [1795_simulation_optimized.cpp](1795_simulation_optimized.cpp) \* | G++ 13.2 x64 | simulation | O(K log(P+2)+I) | AC | 0.031 s | 272 KB | 11308816 |
| [1795_simulation_optimized.go](1795_simulation_optimized.go) | Go 1.14 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 1132 KB | 11308817 |
| [1795_simulation_optimized.java](1795_simulation_optimized.java) | Java 1.8 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.093 s | 1076 KB | 11308818 |
| [1795_simulation_optimized.py](1795_simulation_optimized.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.078 s | 612 KB | 11308814 |
| [1795_simulation_optimized.rs](1795_simulation_optimized.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 508 KB | 11308820 |

\* Accepted; todavía no se alcanza el objetivo de clasificación. Esta versión admite mejoras.
