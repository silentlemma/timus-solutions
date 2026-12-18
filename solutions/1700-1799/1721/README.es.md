# 1721. Las dos caras de la misma moneda

[Timus 1721](https://acm.timus.ru/problem.aspx?space=1&num=1721) · dificultad 581 · matching

Problema original de Pavel Atnashev, de la subregión oriental del NEERC 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

Cada problema lo preparan dos personas: una escribe el enunciado, la
otra prepara las pruebas, y sus rangos difieren exactamente en 2. Cada
persona escribe enunciados, prepara pruebas o sabe hacer ambas cosas, y
participa en a lo sumo un problema. Hallar el mayor número de problemas
y quién prepara cada uno.

## Entrada

n (2 ≤ n ≤ 1000) y luego n líneas: un nombre de hasta 20 letras
latinas, la especialidad `statements`, `testdata` o `anything` y el
rango, un entero de 3 a 1000. Todos los nombres son distintos.

## Salida

El mayor número de problemas y luego, para cada problema, el nombre de
quien escribe el enunciado y el de quien prepara las pruebas. Se acepta
cualquier plan óptimo.

## Comprobación

El manifiesto usa comprobador propio: compara el primer entero con el óptimo esperado y exige exactamente ese número de pares ordenados autor de enunciado/autor de pruebas. Nombres existentes, cada persona una vez, roles compatibles y diferencia de rangos exactamente 2. Pueden variar el orden de pares y el plan óptimo; separa tokens por blancos y rechaza extras. Confía en el conteo esperado: no resuelve el emparejamiento ni valida el plan de referencia. Oráculos independientes de enumeración y flujo residual comprueban el óptimo aparte.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
Alba anything 4
Brin statements 6
Cato testdata 6
Dara statements 8
Elio testdata 10
Fara anything 3
Galo anything 5
```

Salida:

```
3
Alba Cato
Dara Elio
Fara Galo
```

## Solución

Unir personas compatibles con rangos exactamente 2 aparte. Un plan factible es un emparejamiento. La paridad de floor(rank/2) cambia en cada arista, dando dos lados. Un camino alternante aumenta una pareja; sin vértice derecho libre alcanzable desde los izquierdos libres, el emparejamiento es máximo. Orientar cada pareja con roles válidos.

Los archivos usan niveles BFS y caminos aumentantes, pero BFS supera la primera capa derecha libre y DFS termina en cualquier derecho libre. Por ello damos O(n²+nE) conservador, sin atribuir la cota de Hopcroft–Karp O(E√n). Hay como máximo n/2 aumentos y fases BFS exitosas. Un vértice DFS fallido queda desactivado en esa fase; llamadas exitosas pertenecen a un aumento exitoso. Cada vértice se recorre O(n) veces en toda la ejecución: O(nE+n²). Python conserva cursor por fase y pila explícita; O(nE) exploraciones y O(n²) reescrituras de caminos. Construcción a lo sumo O(n²), E≤250000. Son cotas superiores, no ajustadas ni medidas de velocidad.

Listas de adyacencia O(n+E) auxiliares, más nombres, entrada y salida. Recursión C++/Go/Java/Rust hasta O(n) de pila; Python matching usa pilas explícitas. Nombres hasta 20n letras; Python y Rust retienen entrada completa. El índice de rangos Python evita rangos ajenos, pero grupos compatibles aún pueden producir 250000 aristas.

Ejemplo propio alcanza floor(7/2)=3 parejas: Alba/Cato, Dara/Elio, Fara/Galo; Brin queda libre. Rechazar rangos iguales, diferencias distintas de 2 y especialidades simples idénticas. Un universal sirve en cualquier rol, pero una sola vez.

## Soluciones optimizadas

Las personas con el mismo rango y especialidad tienen los mismos compañeros compatibles. La red de flujo representa cada grupo con un vértice y limita su flujo total al tamaño del grupo. V y E son los números de vértices y aristas de la red agrupada. El algoritmo de Dinic calcula el flujo máximo. Cada unidad de flujo entre dos grupos da un problema: se toma una persona libre de cada grupo y se asignan los roles. Una sola arista sustituye todas las aristas entre personas de dos grupos compatibles.

El envío de Go 11317338 usó 1512 KB frente a 4440 KB de la versión sencilla.

El envío de Python 11317340 usó 1668 KB frente a 2840 KB de la versión sencilla.

El envío de Rust 11317341 usó 584 KB frente a 1780 KB de la versión sencilla.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321920 · Go 1.14 x64 №11322071 · Java 1.8 №11321740 · Python 3.12 x64 №11321913 · Rust 1.75 x64 №11322072.

g≤n grupos ocupados (rango, especialidad), V=g+2 y E_g aristas agrupadas con terminales; las inversas residuales solo duplican almacenamiento. Cada grupo izquierdo tiene como máximo seis vecinos, E_g=O(g). Dinic genérico cuesta O(V²E_g), con agrupación indicada en tabla; con E=E_g, no aristas individuales. Capacidades enteras y flujo total F≤floor(n/2) acotan flujo y reconstrucción en O(F(V+E_g)+n), antes de agrupar: cada envío exitoso suma al menos uno, cursores saltan aristas fallidas una vez por fase y hay como máximo F fases exitosas. Así se limita el trabajo incluso con g grande. Reconstrucción produce F parejas; capacidades terminales garantizan suficientes nombres sin repetir y cada arista representa un bloque bipartito completo compatible.

Go agrupa en O(n+R), índice fijo (R+1)×3, R=1000; diccionarios Python O(n) esperado y Rust BTreeMap O(n log(g+1)), con mapas ordenados explícitos en tabla Rust y costo esperado de hash Python. Espacio O(n+g+E_g) más entrada/salida física; Go además índice fijo, Python/Rust retienen entrada, Python eleva recursión a tamaño de red más margen. Agrupar reduce aristas individuales densas, pero g puede acercarse a n; la red no es siempre constante.

Tiempos Accepted pareados Go 0.046→0.031 s, Python 0.171→0.109 s, Rust 0.015→0.015 s; ahorro de memoria de esos pares: 2928, 1172, 1196 KB. Un tick no demuestra por sí solo aceleración, Rust empata. Se conservan todos los archivos didácticos.

## Notas de los lenguajes

C++/Go/Java/Rust matching recorren pares entre lados y aumentan recursivamente. Python matching indexa derechos por rango y usa caminos iterativos con cursores por fase. Python flow usa Dinic recursivo y límite ajustado, parser CPython 3.12. Go índice fijo rango/rol, Rust mapas ordenados y nombres prestados, Java solo funciones Java 8. Bases C++/Java ya cumplen, sin copias idénticas optimizadas.

Según [criterios comunes](../../RATING_CRITERIA.md), C++ 916 KB solo tiempo, 1/33; Java ambas métricas 3/12. CPython cinco rivales exactos, tercero #11174637 (0.265 s /34440 KB): límites 0.30475 s y 39606 KB; ambos Python cumplen ambas. Rust sin rival actual recurre a uno Rust 1.45; tras fallback puestos ordinarios: matching 1/2 tiempo, 2/2 memoria; flow 584 KB solo tiempo 1/2; ambos cumplen. Go sin rivales aptos incluso tras fallback: clasificación numérica desconocida. Su flow Accepted exacto tiene aprobación cualitativa individual revalidada contra C++ Accepted exacto en registro privado. Se conserva estrella Go por dato desconocido, no fallo medido. Rust no tiene estrella ni objetivo pendiente en este corte.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1721_matching.cpp](1721_matching.cpp) | G++ 13.2 x64 | matching | O(n² + nE) | AC | 0.015 s | 916 KB | 11321920 |
| [1721_matching.go](1721_matching.go) | Go 1.14 x64 | matching | O(n² + nE) | AC | 0.046 s | 4440 KB | 11322071 |
| [1721_matching.java](1721_matching.java) | Java 1.8 | matching | O(n² + nE) | AC | 0.156 s | 6104 KB | 11321740 |
| [1721_matching.py](1721_matching.py) | Python 3.12 x64 | matching | O(n² + nE) | AC | 0.171 s | 2840 KB | 11321913 |
| [1721_matching.rs](1721_matching.rs) | Rust 1.75 x64 | matching | O(n² + nE) | AC | 0.015 s | 1780 KB | 11322072 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1721_flow.go](1721_flow.go) \* | Go 1.14 x64 | flow | O(V^2 E + n) | AC | 0.031 s | 1512 KB | 11317338 |
| [1721_flow.py](1721_flow.py) | Python 3.12 x64 | flow | O(V^2 E + n) | AC | 0.109 s | 1668 KB | 11317340 |
| [1721_flow.rs](1721_flow.rs) | Rust 1.75 x64 | flow | O(V^2 E + n log(g+1)) | AC | 0.015 s | 584 KB | 11317341 |

\* Accepted; Go no tiene rival apto para clasificación numérica: objetivo desconocido. Aprobación cualitativa individual aparte; se conserva marca Go previa.
