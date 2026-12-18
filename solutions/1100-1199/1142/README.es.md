# 1142. Contar las ordenaciones con empates de N objetos

[Timus 1142](https://acm.timus.ru/problem.aspx?space=1&num=1142) · dificultad 155 · combinatorics

Problema original de Timus; no se indican autor ni fuente.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Entre dos cualesquiera de `N` objetos comparables se cumple una de
`a = b`, `a < b`, `b < a`. Cuenta las formas distintas de ordenar `N`
objetos en este sentido, con empates permitidos: para tres objetos hay
13, de `a = b = c` a `c < b < a`. Responde para varios `N` de 2 a 10; la
entrada termina con `-1`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Valores de `N`, uno por línea, y luego `-1`.

## Salida

La cantidad para cada `N`, una por línea.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
6
-1
```

Salida:

```
75
4683
```

## Solución

Una ordenación con empates es una sucesión de grupos de objetos iguales,
con los grupos estrictamente crecientes. Mirando el primer grupo: es
cualquier conjunto no vacío de `k` objetos, elegido de `C(n, k)` formas,
y los `n − k` objetos restantes forman su propia ordenación con empates.
Así que, con `a(0) = 1`,

`a(n) = Σ_{k=1..n} C(n, k)·a(n − k)`.

Son los números de Bell ordenados (números de Fubini) 1, 1, 3, 13, 75,
541, …; el mayor que hace falta, `a(10) = 102247563`, cabe en 32 bits. La
tabla se construye una vez con el triángulo de Pascal, y cada consulta es
una búsqueda. `O(10²)` para construirla.

Detalles a tener en cuenta:

- la entrada no trae la cantidad; se lee hasta `-1`;
- el mismo `N` puede preguntarse varias veces.

Los valores se compararon con la fórmula independiente
`a(n) = Σ k!·S(n, k)` con números de Stirling de segunda especie, y para
`n ≤ 6` con un listado de todas las ordenaciones.

## Soluciones optimizadas

Todas las versiones calculan los órdenes débiles en ejecución y responden hasta −1. El enunciado no limita la cantidad de consultas, así que se procesan entrada y salida incrementalmente, con un búfer de respuestas acotado independientemente del lote. Python legible recorre líneas y escribe cada respuesta mediante stdout estándar con búfer. Rust legible usa líneas BufRead y BufWriter. Java legible usa PrintWriter con búfer estándar acotado. Java optimizado vacía un StringBuilder reutilizado al alcanzar 4096 caracteres; cada respuesta tiene como máximo diez, por lo que retiene hasta 4105 caracteres vivos. Se conservan la recurrencia legible con matriz de Pascal y sus comentarios.

Go compacto conserva esa recurrencia y la matriz 11×11, pero usa búferes fijos de 256 bytes de entrada y 64 de salida con syscall.Read/Write Go 1.14, manejando interrupciones y escrituras parciales. Java/Rust generan cada fila binomial incrementalmente, choose=choose·(n−k+1)/k, guardando solo L+1 resultados con L=10. Java sustituye Scanner por lector recargable de 1 KB; Rust usa getchar/putchar del entorno C, sin argumentos de puntero y con enlace Windows msvcrt. Tras aplicar el suelo temporal común, ambos registros Go empatan en tiempo y la versión compacta usa menos memoria. Los registros Java y Rust optimizados tienen menor tiempo de comparación y menor memoria que sus versiones básicas respectivas. Son observaciones emparejadas de una ejecución, no aceleraciones garantizadas; las mediciones exactas actuales quedan en las tablas.

## Notas por lenguaje

Q es la cantidad de consultas, I los bytes físicos de entrada, B los de salida y H la máxima longitud del registro actual. La recurrencia cuesta O(L²), cada consulta permitida O(1), y el procesamiento completo O(L²+I+B). Las bases guardan O(L²) datos; Python/Rust por líneas añaden O(H), y una reserva conservadora O(H) del lector también cubre Scanner Java. El almacenamiento de respuestas está acotado independientemente de Q. C++ y Go común usan búferes acotados; Go compacto añade solo búferes fijos a su matriz O(L²), y Java/Rust compactos guardan O(L) conteos y búferes acotados. Con registros ordinarios de anchura acotada, la memoria no depende de Q.

Los [criterios compartidos](../../RATING_CRITERIA.md) usan Accepted emparejados de fuentes coincidentes. Los tiempos brutos inferiores a un tic siguen en las tablas; el suelo solo se aplica al comparar. Se conservan bases legibles sin copias redundantes. Cambiar entorno o biblioteca no demuestra una aceleración causal universal. No hay tabla de respuestas precalculada: todos los conteos proceden de la recurrencia.

`tests/test_counts.py` verifica identidades independientes de Stirling/sobreyeciones y valores guardados. Las pruebas completas de compilador incluyen todo tamaño permitido, solo centinela, consultas repetidas y un flujo de 100000 consultas máximas. Esa cantidad es un parámetro de regresión, no un nuevo límite.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1142_combinatorics.cpp](1142_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(L²+I+B) time; O(L²) space | AC | 0.001 s | 128 KB | 11279451 |
| [1142_combinatorics.go](1142_combinatorics.go) | Go 1.14 x64 | combinatorics | O(L²+I+B) time; O(L²) space | AC | 0.001 s | 1084 KB | 11279453 |
| [1142_combinatorics.java](1142_combinatorics.java) | Java 1.8 | combinatorics | O(L²+I+B) time; O(L²+H) space | AC | 0.078 s | 1596 KB | 11341179 |
| [1142_combinatorics.py](1142_combinatorics.py) | Python 3.12 x64 | combinatorics | O(L²+I+B) time; O(L²+H) space | AC | 0.046 s | 304 KB | 11341184 |
| [1142_combinatorics.rs](1142_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(L²+I+B) time; O(L²+H) space | AC | 0.031 s | 212 KB | 11341186 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1142_combinatorics_optimized.java](1142_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(L²+I+B) time; O(L) space | AC | 0.062 s | 408 KB | 11341210 |
| [1142_combinatorics_optimized.rs](1142_combinatorics_optimized.rs) | Rust 1.75 x64 | combinatorics | O(L²+I+B) time; O(L) space | AC | 0.001 s | 44 KB | 11341228 |
| [1142_combinatorics_optimized.go](1142_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(L²+I+B) time; O(L²) space | AC | 0.015 s | 272 KB | 11325652 |

