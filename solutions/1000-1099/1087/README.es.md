# 1087. Un juego de quitar piedras en el que tomar la última pierde

[Timus 1087](https://acm.timus.ru/problem.aspx?space=1&num=1087) · dificultad 278 · games

Problema original de Anton Botov, de la Tercera Competición por Equipos de Programación para Escolares de la Región de Sverdlovsk, 4 de marzo de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un montón tiene `n` piedras (`1 ≤ n ≤ 10000`). Dos jugadores quitan por
turnos `k₁`, `k₂`, … o `kₘ` piedras (`1 ≤ m ≤ 50`, `1 ≤ kᵢ ≤ n`); siempre
es posible mover. Quien toma la última piedra pierde. Imprime 1 si el
primer jugador gana con juego perfecto, y 2 si no.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`n` y `m`, y luego `k₁ … kₘ`.

## Salida

1 o 2.

## Evaluación

La salida se compara por tokens. El candidato Python real coincide
con minimax recursivo independiente en 3711 partidas: tamaños 1 a 35,
movimiento 1 y subconjuntos de 2 a 8, con entradas duplicadas y reordenadas.
El oráculo sigue al jugador real y concede al contrario la victoria si
se toma la última piedra, sin la convención artificial del montón vacío.
Los tres candidatos reales pasaron además 12 entradas del repositorio
cada uno en Docker y tienen sus propios Accepted exactos. Las 3711
comprobaciones fueron ejecuciones Python, no 3711 de C++ y Java.

## Ejemplos

### Ejemplo 1

Entrada:

```
17 3
1 3 4
```

Salida:

```
2
```

## Solución

Sea `win[x]` que quien mueve con `x` piedras puede forzar la victoria.
Una jugada ganadora retira `k < x` y deja una posición perdedora:
existe tal `k` con `win[x − k] = false`. Retirar exactamente `x` pierde
inmediatamente y no puede ser ganador. Llenamos por `x` creciente;
toda dependencia es menor, así que la inducción prueba recurrencia y respuesta.

Las bases usan la convención equivalente `win[0] = true`: el jugador
anterior acaba de retirar la última piedra y perder. Pueden probar
`k ≤ x`, pues esa última jugada aporta `not win[0] = false`.
La garantía de jugada legal rige antes del final; no exige que aparezca
literalmente el movimiento 1. Repetir tamaños no cambia el resultado.
Tiempo `O(n m)`, almacenamiento lógico `O(n + m)`. Se conservan
sin cambios las cinco bases Accepted originales.

Para normalizar Python sea d el menor movimiento. Si d no divide n,
retirar d repetidamente llega a un resto positivo menor que d, contrario
a la promesa de movimiento en todo estado alcanzable no terminal. Tras
cualquier movimiento inicial k, repetir d prueba asimismo que d divide
k. Así n y todos los k son múltiplos de d. Dividir por d da una biyección
de estados y movimientos alcanzables, conservando la derrota por última
piedra y el ganador. No exige el movimiento literal 1 en la entrada.

## Soluciones optimizadas

`1087_games_optimized.java`. Conserva el DP escalar misère y las jugadas ordenadas. Tomar la última piedra pierde: se detiene en take>=left, sin usar el estado vacío como continuación ganadora. Basta la primera jugada hacia una posición no vacía perdedora. Un búfer numérico de 4096 bytes sustituye decodificación y tokenizer. Tiempo O(SK+K log K), espacio O(S+K) y búfer fijo; conserva la base.

Accepted de fuente exacto Java 1.8 #11326947: 0.093 s / 400 KB. Comparación guardada de Java actual, 2026-11-20: tiempo 6/60, memoria 2/60. Al usar menos de 1024 KB, la admisión estricta usa solo tiempo.

- `1087_games_optimized.java`: 0.093 s / 400 KB; base didáctica conservada `1087_games.java`: 0.109 s / 1652 KB; cambio de tiempo -14.7%; cambio de memoria -75.8%.

`1087_games_optimized.go`. Mantiene DP misère, incluido estado cero ganador y corte en primer movimiento ganador. Un bit por posición en palabras uint64 sustituye bool; conserva K movimientos. O(NK) tiempo y O(N/64+K) palabras para N piedras. Buffers acotados de entrada de 256 bytes y salida de 64 usan syscall.Read/Write de Go 1.14, reintentan EINTR/escrituras parciales y tratan EOF de cero bytes. Elimina inicialización fmt/bufio/os.File. Pruebas Linux y compilación cruzada Windows validan funcionamiento y construcción; las métricas pareadas siguientes vienen de nuestro Accepted exacto en juez Windows. Se conserva fuente didáctica legible.

Frente a `1087_games.go`: tiempo 0.031 s → 0.015 s; memoria 1092 KB → 324 KB.

C++/Java optimizados siguen recorriendo movimientos en DP escalar, sin
el algoritmo de desplazamientos de enteros largos Python. Ordenar cuesta
O(m log m), luego hasta O(nm) transiciones y O(n+m) estado. C++ elimina
duplicados, Java puede repetirlos. Entrada primitiva y capacidad máxima
fija C++ cambian constantes, no esa cota. N', M, L normalizados y la
cota por limbs de abajo solo se aplican a Python.

El método Python con bits procesa las posiciones perdedoras en orden creciente en vez de recorrer cada jugada en cada estado. Un desplazamiento de entero grande marca como ganadoras todas las posiciones que permiten llegar a una perdedora. Las posiciones menores ya están clasificadas, conservando la inducción de la DP escalar. El estado vacío no genera transiciones ganadoras: retirar la última piedra pierde. La normalización por la jugada mínima usa la prueba de la solución simple.

N' es la cantidad normalizada de piedras, M el número de jugadas, L las posiciones perdedoras y w la anchura de palabra del entero grande.

- `1087_games_optimized.cpp`: 0.015 s / 132 KB; base `1087_games.cpp`: 0.015 s / 204 KB; cambio respecto a la base: tiempo -0.0%, memoria -35.3%.

- `1087_games_bitmask.py`: 0.062 s / 456 KB; base `1087_games.py`: 0.093 s / 568 KB; cambio respecto a la base: tiempo -33.3%, memoria -19.7%.

`1087_games_optimized.rs`. Conserva el DP escalar del juego y win[0]=true: quien toma la última piedra pierde. Guarda solo los m movimientos y n+1 estados booleanos, sin otro vector con toda la entrada analizada. Tiempo O(n·m), espacio de trabajo O(n+m); reduce la misma recurrencia, no utiliza el algoritmo de bits de algunas otras lenguas. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1087_games.rs`: tiempo 0.015 s → 0.031 s; memoria 228 KB → 88 KB.

## Notas por lenguaje

Las notas del 18 de noviembre de 2026 son una instantánea histórica.
Hoy se excluyen tiempos rivales bajo 0.015 s antes de elegir cohorte;
nuestros tiempos menores solo se elevan para comparar. Se conservan
pares Accepted originales y se usa la política común actual.

`1087_games_optimized.rs`: la caché actual sí tiene rivales elegibles
y confirma admisión por puesto temporal ordinario bajo 1 MiB. La mejora
de memoria medida no es otro criterio de admisión.

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md):
puestos top diez/top 15% o referencia pequeña del compilador exacto
cuando corresponde; bajo 1 MiB solo tiempo. Mejorar 30% o una meta
aparte de primer puesto no da admisión. Se conservan bases significativas
sin asteriscos de objetivos de optimización.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1087_games.cpp](1087_games.cpp) | G++ 13.2 x64 | games | O(n·m) | AC | 0.015 s | 204 KB | 11279057 |
| [1087_games.go](1087_games.go) | Go 1.14 x64 | games | O(n·m) | AC | 0.031 s | 1092 KB | 11279058 |
| [1087_games.java](1087_games.java) | Java 1.8 | games | O(n·m) | AC | 0.109 s | 1652 KB | 11279060 |
| [1087_games.py](1087_games.py) | Python 3.12 x64 | games | O(n·m) | AC | 0.093 s | 568 KB | 11279059 |
| [1087_games.rs](1087_games.rs) | Rust 1.75 x64 | games | O(n·m) | AC | 0.015 s | 228 KB | 11279063 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1087_games_optimized.cpp](1087_games_optimized.cpp) | G++ 13.2 x64 | games | O(nm + m log m) time; O(n+m) state | AC | 0.015 s | 132 KB | 11308397 |
| [1087_games_optimized.java](1087_games_optimized.java) | Java 1.8 | games | O(nm + m log m) time; O(n+m) state | AC | 0.093 s | 400 KB | 11326947 |
| [1087_games_bitmask.py](1087_games_bitmask.py) | Python 3.12 x64 | games, bitmask | O((M+L) ceil(N'/w)) | AC | 0.062 s | 456 KB | 11309361 |
| [1087_games_optimized.rs](1087_games_optimized.rs) | Rust 1.75 x64 | games | O(n·m) | AC | 0.031 s | 88 KB | 11325083 |
| [1087_games_optimized.go](1087_games_optimized.go) | Go 1.14 x64 | games | O(NK) time; O(N/64+K) space | AC | 0.015 s | 324 KB | 11328263 |
