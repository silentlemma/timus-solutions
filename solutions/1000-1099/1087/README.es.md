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

La primera línea contiene n y m. La segunda contiene m cantidades de piedras que se pueden retirar, entre 1 y n, separadas por espacios.

## Salida

1 o 2.

## Evaluación

El verificador compara el número del ganador por tokens. Los casos generados usan la referencia iterativa de C++. En las pruebas 10 y 11 el movimiento mínimo supera uno para comprobar la normalización.

## Ejemplos

### Ejemplo 1

Entrada:

```
24 3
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

En Python, la menor pila positiva sin clasificar es perdedora. Si pudiera llegar a otra perdedora menor, ya estaría marcada como ganadora. Desplazar la máscara de movimientos por ese tamaño marca todas sus predecesoras ganadoras. Con tamaño normalizado S y palabras de w bits, cada una de las S iteraciones como máximo procesa O(⌈S/w⌉) palabras. La máscara cuesta O(m⌈S/w⌉) operaciones y el espacio total es O(m+⌈S/w⌉) palabras.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.

## Notas por lenguaje

Las versiones optimizadas de C++ y Java recorren en orden los movimientos menores que la pila. La versión optimizada de Go usa un bit por estado y marca la pila vacía como ganadora. Rust conserva la tabla directa. La ordenación añade O(m log m) tiempo al recorrido de O(nm).

## Soluciones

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
| [1087_games_bitmask_optimized.py](1087_games_bitmask_optimized.py) | Python 3.12 x64 | games, bitmask | O((m+S) ceil(S/w)) | AC | 0.078 s | 388 KB | 11343981 |
| [1087_games_optimized.go](1087_games_optimized.go) | Go 1.14 x64 | games | O(nm) time; O(n/64+m) space | AC | 0.015 s | 324 KB | 11328263 |
