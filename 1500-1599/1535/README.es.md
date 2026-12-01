# 1535. El hobbit, o Historia de una ida y de una vuelta

[Timus 1535](https://acm.timus.ru/problem.aspx?space=1&num=1535) · dificultad 497 · constructive

Problema original de Alexander Ipatov, del Octavo Campeonato Personal Abierto de la Universidad Estatal de los Urales, 3 de marzo de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Bilbo sale de la ciudad 1, visita una vez cada una de las ciudades
2 … N y vuelve a la ciudad 1 (2 ≤ N ≤ 50000). Entrar en la ciudad P
desde la ciudad Q cuesta P·Q monedas de oro. Hay que escribir un orden
de visita de coste total mínimo y otro de coste total máximo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N.

## Salida

Dos líneas con N números cada una, empezando por 1: el orden más barato
y el más caro. Se acepta cualquier orden óptimo.

## Evaluación

El repositorio usa un comprobador semántico y acepta cualquier salida que satisfaga estas condiciones. El comprobador del repositorio exige dos líneas no vacías, cada una una permutación de 1..N que empieza en1. Cierra el recorrido al primer destino, suma productos de ciudades vecinas y compara con el coste mínimo o máximo de referencia; cualquier óptimo empatado es válido.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
1 6 2 4 3 5
1 3 5 6 4 2
```

## Solución

El coste del ciclo suma productos de vecinos, incluida la arista final
de vuelta a 1. Sea D(i,j)=N²−ij, matriz no negativa y simétrica.
Para i<j<k<l,

(Dᵢⱼ+Dₖₗ)−(Dᵢₖ+Dⱼₗ)=(k−j)(i−l)<0,

(Dᵢₖ+Dⱼₗ)−(Dᵢₗ+Dⱼₖ)=(j−i)(k−l)<0.

Son las desigualdades de Supnick. El ciclo D mínimo recorre primero los
impares en orden ascendente y luego los pares en orden descendente. El
ciclo D máximo alterna dos ramas. Cada coste D es N³ menos la suma
original de productos, por lo que estos ciclos maximizan y minimizan
dicha suma, respectivamente. [Teoremas de ciclos extremos](https://doi.org/10.1016/S0166-218X(99)00148-1)

Para el máximo, emitir 1, 3, 5, … y luego los pares en orden descendente
hasta 2. Para el mínimo, comenzar en N, con q=⌊(N−1)/2⌋. Para k=1…q,
una rama toma aₖ=k+1 si k es impar y N−k si es par. La otra toma bₖ=k
si k es impar y N−k+1 si es par. Unir N, a₁, …, a_q, el único valor
central sin usar si N es par, y b_q, …, b₁. El centro para N par vale
2⌊N/4⌋+1. Rotar el ciclo para comenzar en 1. Al leerlo al revés se obtiene
el ciclo D máximo 1, N−1, 3, N−3, …, N−2, 2, N, lo que prueba el mínimo
original. Para N=2 y N=3 el conjunto de aristas no dirigidas es único.

Los programas sencillos guardan brazos y rotan el ciclo, con O(N)
tiempo y espacio auxiliar. Los rápidos distintos generan los mismos
índices directamente con búferes de salida acotados.

Ambas líneas empiezan en 1. El coste incluye la arista de cierre y cada
ciudad se imprime una sola vez.

## Soluciones optimizadas

`1535_constructive_optimized.py`. Conserva los recorridos mínimo/máximo exactos, generando ciudades por índice/paridad sin almacenar rutas completas. Convierte y une lotes B=512 de etiquetas en vez de codificar/actualizar bytearray por número. No cambian espacios, primera ciudad ni centro para N par. O(N) operaciones aritméticas, O(N log N) trabajo decimal y O(B log N) cadenas temporales con B fijo. El checker admite cualquier recorrido óptimo; conserva la construcción base.

Accepted exacto CPython 3.12 #11326668: 0.078 s / 840 KB. Comparación guardada 2026-11-20 con compiladores actuales de la familia: tiempo 1/33, memoria 1/33. Por debajo de 1024 KB, admisión estricta solo por tiempo.

- `1535_constructive_optimized.py`: 0.078 s / 840 KB; base didáctica conservada `1535_constructive.py` (Python 3.12 x64): 0.109 s / 8752 KB; cambio de tiempo -28.4%; cambio de memoria -90.4%.

Comparación histórica conservada de una descripción anterior: se registraba el optimizado Python previo como0.187s/3184KBfrente a la base de entonces0.109s/8752KB. Esas cifras no son el par actual exacto#11326668de0.078s/840KB.

`1535_constructive_optimized.java`. Conserva ambas construcciones extremales demostradas, generando ciudades directamente sin used[], listas con objetos, ciclo, sublistas copiadas ni cadenas completas. El recorrido mínimo emite pares de extremos alternos y la ciudad central restante si procede; el máximo, impares ascendentes y pares descendentes. Los mismos bucles cubren N=2. Cada línea empieza en uno e incluye todas las ciudades una vez. Tiempo O(N) para números acotados y espacio auxiliar O(1) aparte de búferes fijos; conserva la construcción didáctica con listas.

Frente a `1535_constructive.java`: tiempo 0.140 s → 0.109 s; memoria 11176 KB → 504 KB.

C++,Go y Rust generan por índice el mismo mínimo de dos brazos:1,N,a₁,…,a_q,el valor central para N par si hace falta,y b_q,…,b₂;pues b₁=1ya va primero. q=⌊(N−1)/2⌋y las fórmulas están en la explicación básica. N=2emite1,2. El máximo usa impares ascendentes y pares descendentes. Búferes fijos de8192bytes evitan retener rutas:O(N)trabajo numérico acotado yO(1)estado, uO(N log N)trabajo de caracteres al explicitar dígitos. Los Java/Python optimizados separados cubren sus posiciones rápidas; se conservan todos los docentes.

La cota nativaO(1)se refiere a aritmética y salida acotada; Go optimizado también retiene losIbytes de entrada medianteioutil.ReadAll,yPython optimizado lee toda su entrada. Ese almacenamientoO(I)se cuenta aparte aunque el token numérico tenga como máximo cinco dígitos.

El envío aceptado en Rust 1.75 x64 tarda 0.046 s frente a 0.031 s de la base y usa 232 KB frente a 4376 KB.

El Accepted anterior del Rust sencillo también cumplía numéricamente; la revisión de su comentario necesita Accepted propio. La cobertura rápida Rust sigue con `1535_constructive_optimized.rs`sin cambios. Java/Python usan sus optimizados distintos. Los docentes separados no son metas rápidas y se quitan sus antiguas estrellas Java/Python. Go optimizado tiene aprobación cualitativa ligada a fuente sin rivales numéricos elegibles y conserva la marca pendiente existente.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Pendiente de revalidar fuente exacta: se corrigen dos líneas de comentario en los cinco docentes `1535_constructive`. Para N=4,el máximo1,3,4,2pone a2junto a1y4,aunque3está más cerca que4: era falsa la afirmación de vecinos más próximos. La construcción impares arriba/pares abajo no cambia y la justifica la reducción Supnick anterior. Cada par de tabla sigue ligado a bytesAcceptedanteriores; estas cinco revisiones requieren recibos nuevos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1535_constructive.cpp](1535_constructive.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.031 s | 1684 KB | 11333930 |
| [1535_constructive.go](1535_constructive.go) | Go 1.14 x64 | constructive | O(N) | AC | 0.046 s | 7368 KB | 11333385 |
| [1535_constructive.java](1535_constructive.java) | Java 1.8 | constructive | O(N) | AC | 0.125 s | 11140 KB | 11333933 |
| [1535_constructive.py](1535_constructive.py) | Python 3.12 x64 | constructive | O(N) | AC | 0.14 s | 9332 KB | 11333505 |
| [1535_constructive.rs](1535_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.015 s | 4372 KB | 11333958 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1535_constructive_optimized.cpp](1535_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 100 KB | 11315377 |
| [1535_constructive_optimized.go](1535_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(N) | AC | 0.015 s | 936 KB | 11315379 |
| [1535_constructive_optimized.rs](1535_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.046 s | 232 KB | 11315380 |
| [1535_constructive_optimized.java](1535_constructive_optimized.java) | Java 1.8 | constructive | O(N) | AC | 0.109 s | 504 KB | 11325038 |
| [1535_constructive_optimized.py](1535_constructive_optimized.py) | Python 3.12 x64 | constructive | O(N log N) output time; O(B log N) temporary space | AC | 0.078 s | 840 KB | 11326668 |

\* Accepted; Go optimizado carece de comparación numérica elegible. Su fuente sin cambios tiene aprobación cualitativa sin establecer puesto; se conserva la marca pendiente existente.
