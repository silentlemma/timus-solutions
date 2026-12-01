# 1191. ¿Puede un policía atrapar a un ladrón que cambia de tranvía?

[Timus 1191](https://acm.timus.ru/problem.aspx?space=1&num=1191) · dificultad 249 · dp, math

Problema original de Leonid Volkov, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un ladrón lleva `L` minutos de ventaja a un policía y corren a la misma
velocidad. En cada una de `N` paradas el ladrón espera un tranvía de una
línea que pasa cada `Ki` minutos, con una fase desconocida, y lo toma
hasta la parada siguiente; el policía llega a la misma parada y toma el
siguiente tranvía de la misma línea, y detiene al ladrón si lo encuentra
todavía esperando. Todos los tranvías van a la misma velocidad. Hay que
decidir si el policía puede llegar a atrapar al ladrón antes de que
terminen los `N` viajes.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`L` y `N`, y luego `K1 … KN`, todos enteros positivos menores que 100.

## Salida

`YES` si es posible atraparlo, si no `NO`.

## Evaluación

Tokens exactos. Cada fuente nueva tiene pruebas completas del entorno destino, comparaciones matemáticas independientes y Accepted propio ligado al hash; las bases conservan sus propias medidas.

## Ejemplos

### Ejemplo 1

Entrada:

```
12 3
5 2 2
```

Salida:

```
NO
```

### Ejemplo 2

Entrada:

```
9 3
4 3 7
```

Salida:

```
YES
```

## Solución

Sea `g` el retraso de llegada del policía y `K` el intervalo.
El ladrón espera `w`, `0≤w<K`. Si `g<K`, elige `g<w<K`: el policía llega
mientras aún espera. Si `g≥K`, no puede atraparlo en esa parada.

Sin captura, el policía sale un número entero de tranvías después:
`K·ceil((g−w)/K)`. Escribe `g=qK+r`, `0≤r<K`. Como `w<K`, la diferencia
es al menos `qK`. Elegir `w=r+(K−r)/2`, estrictamente entre `r` y `K`,
alcanza esa cota sin empates entre llegada y salida. Los iguales tiempos
de viaje conservan la diferencia al llegar a la siguiente parada.

El mejor siguiente estado es `g−g%K`, con cero como captura posible.
La función no decrece con `g`: un retraso alcanzable menor nunca perjudica
en paradas futuras. Inducción por rutas prueba que seguir estos mínimos
detecta captura exactamente cuando algún horario admisible la permite.
Devuelve YES al llegar a cero; tras `N` tranvías sin cero, NO. `g=K`
permanece `K`, sin captura; intervalo uno no reduce un retraso entero positivo.

Tiempo `O(N)`. C++/Go/Java mantienen estado aritmético constante; Python/Rust
anteriores guardan `O(N)` tokens. Los números están en 1..99, los divisores
son positivos y el mínimo no crece: el resto entero es seguro y exacto.

## Soluciones optimizadas

`1191_math_optimized.java`. Mantiene gap-=gap%interval hacia delante y YES inmediato al llegar a cero. El Java actual sustituye Scanner y decodificación por un analizador entero acotado de 1024 bytes. Aritmética, orden y retorno temprano no cambian. Tiempo O(N), espacio auxiliar O(1) y búfer fijo; no es el algoritmo inverso de Python.

Accepted de fuente exacto Java 1.8 #11326955: 0.078 s / 340 KB. Comparación guardada de Java actual, 2026-11-20: tiempo 2/25, memoria 1/25. Al usar menos de 1024 KB, la admisión estricta usa solo tiempo.

- `1191_math_optimized.java`: 0.078 s / 340 KB; base didáctica conservada `1191_math.java`: 0.125 s / 1636 KB; cambio de tiempo -37.6%; cambio de memoria -79.2%.

**Python/PyPy.** Se conserva la simulación directa como base educativa. El algoritmo nuevo recorre al revés: el menor desfase final positivo es 1. Como la transformación directa es k*floor(gap/k), para conservar needed se necesita antes al menos ceil(needed/k)*k. Actualizar ese umbral en orden inverso. Nunca disminuye: needed>L demuestra que no sobrevive ningún desfase positivo y la captura es posible. De lo contrario L sobrevive y no hay captura. Se consume la lista de enteros desde el final, sin una copia invertida. O(N)tiempo y almacenamiento de entrada; la ventaja medida es de memoria, no de tiempo.

`1191_math_optimized.rs`. Conserva solo la separación actual y la redondea hacia abajo a un múltiplo de cada intervalo siguiente. Cuando llega a cero, las operaciones posteriores no pueden alterarla y se imprime de inmediato. Tiempo máximo O(N), espacio auxiliar O(1). Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `1191_math.rs`: tiempo 0.015 s → 0.015 s; memoria 212 KB → 52 KB.

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md) con
caché ligada a fuentes. Bases C++/Go, Java optimizado y ambos
algoritmos Python cumplen. Bajo 1024 KB solo tiempo; Go 1060 KB
necesita ambas y cumple frente al único rival exacto. Base Java
0.125 s / 1636 KB falla, conservada didáctica sin estrella. Con 1–10
rivales exactos se compara referencia en vez de puestos: mayor
margen entre 15% y un tic temporal. Si no, top-10/top-15%, no
primer puesto o 30% de ganancia separado. Se excluyen rivales
bajo 0.015 s; nuestros menores se acotan solo para comparar,
conservando valores crudos en tabla.

Rust carece de rivales en todas las versiones; ninguna fuente
tiene puesto numérico establecido. Su revisión optimizada guardada
asistida por modelo y adjudicación manual de excepciones del lote
es aparte del puesto, no excepción por mejora ni prueba individual
independiente. Vínculos candidato/referencia y Task/Input/Output/
Checking no cambian con estas notas/ejemplos. Se conserva marca
histórica sin afirmar fracaso conocido. Bases y pares Accepted
se conservan.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1191_math.cpp](1191_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.015 s | 124 KB | 11283443 |
| [1191_math.go](1191_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 1060 KB | 11283445 |
| [1191_math.java](1191_math.java) | Java 1.8 | math | O(N) | AC | 0.125 s | 1636 KB | 11283449 |
| [1191_math.py](1191_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 352 KB | 11283447 |
| [1191_math.rs](1191_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 212 KB | 11283451 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1191_math_optimized.java](1191_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.078 s | 340 KB | 11326955 |
| [1191_dp.py](1191_dp.py) | PyPy 3.10 x64 | dp | O(N) time, O(N) input integers | AC | 0.109 s | 236 KB | 11309781 |
| [1191_math_optimized.rs](1191_math_optimized.rs) \* | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 52 KB | 11325089 |

\* Marca Rust histórica conservada con puesto desconocido; no demuestra fracaso. La revisión cualitativa ligada a fuentes sigue intacta.
