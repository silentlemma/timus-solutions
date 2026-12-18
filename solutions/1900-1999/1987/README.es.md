# 1987. El intervalo contenedor más corto en una familia laminar

[Timus 1987](https://acm.timus.ru/problem.aspx?space=1&num=1987) · dificultad 168 · greedy

Problema original de Mikhail Rubinchik, idea de Nikita Pervukhin, del Campeonato Abierto de la UrFU 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados `n` intervalos cerrados distintos, cada pareja es disjunta o uno
contiene al otro. Para cada uno de `m` puntos, encontrar el intervalo
más corto que lo contiene. Mostrar su índice original desde 1, o −1 si
no existe.

`1≤n,m≤10⁵`, `1≤aᵢ<bᵢ≤10⁹`, `1≤cⱼ≤10⁹`. Los intervalos están ordenados
por extremo izquierdo no decreciente; en empates, por longitud
decreciente. Las consultas también son no decrecientes. Límites: 1
segundo y 64 MB.

## Entrada

Todos los conteos, extremos y consultas son enteros. La primera línea contiene n, siguen n líneas aᵢ bᵢ, luego una línea m y m líneas cⱼ. Rigen las cotas y el orden garantizado anteriores; los índices de salida son los originales de entrada.

## Salida

Una línea por consulta con el índice del intervalo contenedor más corto, o −1.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

Entrada:

```
6
3 22
3 8
5 8
11 19
13 16
25 29
18
1
3
4
5
8
8
9
11
13
16
17
19
20
22
23
25
29
30
```

Salida:

```
-1
2
2
3
3
3
1
4
5
5
4
4
1
1
-1
6
6
-1
```

## Solución

Recorrer las consultas de izquierda a derecha avanzando un puntero por
los intervalos ya ordenados. Mantener una pila de índices que forma una
cadena desde intervalos exteriores hasta interiores.

Para una consulta `c`, procesar todos los intervalos pendientes cuyo
inicio `a≤c`. Antes de apilar uno, retirar los que terminan
estrictamente antes de `a`: ya terminaron y son disjuntos del nuevo. Si
queda una cima, contiene el nuevo intervalo. Ambos se encuentran en `a`;
la condición laminar excluye un cruce parcial y el orden de entrada
impide que un exterior llegue después del interior. Con inicios iguales,
el exterior aparece primero. Apilar conserva la cadena.

Tras procesar todos los inicios como máximo `c`, retirar intervalos cuyo
extremo derecho sea estrictamente menor que `c`. Todos los restantes
contienen el punto: su inicio ya llegó y su final no pasó. La cima es el
más interior y, por tanto, el más corto. Con pila vacía, responder −1.

Un intervalo descartado nunca sirve después: terminó antes de una
coordenada ya alcanzada y las consultas no retroceden. Uno no procesado
empieza a la derecha de `c`. Todos los intervalos procesados que aún
cubren el punto permanecen en la cadena, así que la cima es óptima entre
todos. Intervalos anidados distintos tienen longitudes estrictamente
diferentes y la respuesta más corta es única.

En el ejemplo propio, los puntos 3 y 4 seleccionan el intervalo 2. El punto 5 y las dos consultas en 8 seleccionan el 3, incluido su extremo derecho compartido. El punto 9 y los puntos 20, 22 vuelven al 1. Los puntos 11, 17, 19 seleccionan el 4, mientras que 13 y 16 seleccionan el 5. Los puntos 25 y 29 seleccionan el intervalo separado 6. Los puntos 1, 23 y 30 quedan descubiertos. Esto produce las dieciocho líneas de salida.

Cada intervalo entra una vez como máximo y sale una vez como máximo
entre ambos bucles de limpieza. El puntero solo avanza: tiempo total
`O(n+m)`. La pila necesita `O(n)` memoria auxiliar. Los programas
completos almacenan entrada o respuestas, por lo que su almacenamiento
total es `O(n+m)`. No hace falta ordenar, usar recursión, montículos ni
búsqueda binaria.

Trampas:

- Ambos controles de caducidad usan `<` estricto: el extremo derecho
  está incluido.
- Procesar todos los intervalos que empiezan en el punto antes de responder.
- Con inicios iguales, conservar el orden exterior antes que interior.
- Mostrar el índice original desde 1, no la profundidad de la pila.
- Retirar hijos terminados antes de volver a un antecesor.
- El algoritmo lineal depende de las garantías de estructura laminar y orden.

## Soluciones optimizadas

La alternativa Python de poca memoria aparece deliberadamente en la tabla básica: su tiempo registrado supera al de Python legible. Cambia la representación del barrido reutilizando cada extremo izquierdo activado como enlace al padre, con extremos en arreglos con signo de cuatro bytes. Solo el sufijo no activado necesita los extremos originales. Los enlaces apuntan a índices anteriores o −1, sin ciclos; las consultas monótonas nunca regresan a nodos vencidos. Entrada recargable de 4 KB y lotes de hasta 1024 respuestas evitan retener toda la entrada o consultas. Es una representación algorítmica alternativa útil, sin afirmar mayor velocidad.

Rust optimizado usa esos enlaces en dos vectores i32, un lector recargable estándar Rust y BufWriter. Su tiempo y memoria registrados mejoran Rust legible. Una diferencia de un tic no demuestra una aceleración general garantizada. El adaptador Go de entrada completa incumple memoria y no añade algoritmo al barrido Go legible apto; permanece privado con fuente completa, comentarios y recibo exacto. Se conservan todas las bases originales.

## Notas por lenguaje

Las cinco familias tienen cobertura apta con fuentes coincidentes según los [criterios compartidos](../../RATING_CRITERIA.md). Solo se ignora memoria estrictamente bajo 1024 KB. Coordenadas de 10⁹, índices de 10⁵ y −1 caben en celdas con signo de 32 bits. No hay pregeneración.

El barrido realiza O(n+m) operaciones y tiempo completo O(I+n+m), siendo I los bytes físicos de entrada. C++/Go/Java legibles guardan segmentos, consultas, pila explícita y respuestas en O(n+m). Python legible consume consultas por iterador pero conserva tokens completos y respuestas, O(I+n+m); Rust legible retiene también textos de entrada/salida. Python/Rust con padres usan O(n) extremos más búferes acotados, sin pila separada ni lista de consultas.

`tests/test_scan.py` explora independientemente todos los segmentos de cada consulta pequeña y elige longitud mínima. Valida las respuestas pequeñas guardadas contra el barrido independiente y compara familias laminares válidas generadas con Python legible, incluyendo consultas repetidas y extremos compartidos. Las pruebas completas también ejecutan todos los modos máximos bajo versiones reales de compilador.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1987_greedy.cpp](1987_greedy.cpp) | G++ 13.2 x64 | greedy | O(n+m) | AC | 0.031 s | 1288 KB | 11292362 |
| [1987_greedy.go](1987_greedy.go) | Go 1.14 x64 | greedy | O(n+m) | AC | 0.171 s | 6776 KB | 11307320 |
| [1987_greedy.java](1987_greedy.java) | Java 1.8 | greedy | O(n+m) | AC | 0.140 s | 5492 KB | 11307231 |
| [1987_greedy.py](1987_greedy.py) | Python 3.12 x64 | greedy | O(n+m) | AC | 0.187 s | 24900 KB | 11292364 |
| [1987_greedy.rs](1987_greedy.rs) | Rust 1.75 x64 | greedy | O(n+m) | AC | 0.031 s | 5328 KB | 11292367 |
| [1987_greedy_implementation.py](1987_greedy_implementation.py) | Python 3.12 x64 | greedy, implementation | O(n+m) | AC | 0.250 s | 1996 KB | 11307366 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1987_greedy_optimized.rs](1987_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n+m) | AC | 0.015 s | 976 KB | 11307324 |

