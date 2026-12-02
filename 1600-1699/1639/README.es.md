# 1639. Chocolate 2

[Timus 1639](https://acm.timus.ru/problem.aspx?space=1&num=1639) · dificultad 32 · games

Problema original de Alexander Pronchenkov (preparado por Ivan Burmistrov), del USU Junior Contest, octubre de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos jugadores dividen por turnos una cuadrícula rectangular m×n de celdas unidad. Cada movimiento elige un rectángulo actual y lo parte en dos por una ranura completa. No se puede pasar; pierde quien no tiene movimiento, cuando solo quedan piezas 1×1. Decide si mover primero o segundo garantiza la victoria.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea contiene dos enteros m y n (1 ≤ m, n ≤ 50).

## Salida

`[:=[first]` si gana quien mueve primero, y `[second]=:]` en otro caso.

## Comprobación

El repositorio usa `judging: tokens`: exige exactamente el token correspondiente `[:=[first]` o `[second]=:]`. Ignora blancos al principio/final. Mayúsculas, corchetes y puntuación importan; rechaza tokens extra/ausentes u otra escritura. No admite una estrategia ni testigo alternativo.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 6
```

Salida:

```
[:=[first]
```

### Ejemplo 2

Entrada:

```
5 7
```

Salida:

```
[second]=:]
```

## Actualización de envíos aceptados

Archivos actualizados: [1639_parsing_implementation_optimized.rs](1639_parsing_implementation_optimized.rs). Las tablas de soluciones muestran los nuevos Accepted correspondientes exactamente al código fuente de estos archivos. Las mediciones y posiciones comparativas anteriores pertenecen a versiones previas y se conservan como datos históricos. La auditoría en caché confirma implementaciones que cumplen los criterios en todos los lenguajes disponibles. Se conservan las versiones didácticas por su claridad; si un mismo archivo cubre también la versión rápida, debe cumplir el criterio de rendimiento.

## Solución

Cada movimiento convierte un trozo en dos, así que aumenta el número de
trozos exactamente en uno. El juego empieza con un trozo y termina con
m · n, de modo que siempre dura m · n − 1 movimientos, hagan lo que
hagan los jugadores. El primer jugador hace el último movimiento, y
gana, exactamente cuando m · n − 1 es impar, es decir, cuando m · n es
par. `O(1)`.

Detalles a tener en cuenta:

- la estrategia no importa, así que no hay nada que buscar;
- una tableta de 1 × 1 no admite ningún movimiento, y el primer jugador
  pierde enseguida (prueba 03).

## Soluciones optimizadas

Java lee los dos números a mano con `System.in.read` en lugar de Scanner y comprueba si m·n es par. #11303628 registra 0,109 s / 372 KB frente al didáctico #11288464 con 0,125 s / 1608 KB. Difieren aproximadamente un tick mostrado; ese par no prueba aceleración estable.

Python lee tokens de bytes y comprueba m·n: #11301875 registra 0,078 s / 404 KB frente a 0,078 s / 412 KB del didáctico. Se conservan ambos.

Go [1639_games_optimized.go](1639_games_optimized.go) lee todo con ioutil.ReadAll, recorre bytes decimales por índice y llama a os.Stdout.WriteString con la respuesta fija elegida. No tiene un búfer de salida reutilizable ni conversión decimal de salida. #11328578 registra 0,031 s / 908 KB frente a #11288462 con 0,031 s / 1132 KB. Guardar toda la entrada sigue costando O(I).

Rust [1639_parsing_implementation_optimized.rs](1639_parsing_implementation_optimized.rs) usa un búfer nativo fijo de 4096 bytes y escribe la respuesta fija con un bucle que maneja escrituras parciales. Su fuente exacta actual #11330235 registra 0,031 s / 48 KB. El anterior #11329177 fue 0,031 s / 52 KB para la fuente precedente; el didáctico #11303478 es 0,046 s / 236 KB. Son pares distintos, sin mezclar métricas. Conserva las comprobaciones de seguridad/errores de llamadas nativas por plataforma.

## Notas de lenguaje

El invariante da O(1) de aritmética/estado acotado; m·n≤2500 cabe incluso en 16 bits sin signo. Leer I bytes cuesta O(I). C++/Go/Java didácticos procesan en flujo con estado numérico fijo; Python didáctico guarda una línea, Rust un String completo, y Python/Go optimizados leen todo, ocupando O(I). Rust nativo mantiene en cambio un búfer fijo y bytes de respuesta.

La caché actual admite C++, Python y Rust didácticos, y Go/Java optimizados; cumplen las cuatro alternativas optimizadas. Se conservan Go/Java sencillos por claridad sin exigirles la meta optimizada. Los mismos [criterios](../../RATING_CRITERIA.md) rigen todas las familias, con solo tiempo bajo 1024 KB estrictamente y reglas de muestras pequeñas/ticks. No hace falta primer puesto por separado ni duplicar una base. Las nueve fuentes, comentarios útiles y mediciones emparejadas de tablas siguen intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1639_games.cpp](1639_games.cpp) | G++ 13.2 x64 | games | O(1) | AC | 0.015 s | 120 KB | 11288461 |
| [1639_games.go](1639_games.go) | Go 1.14 x64 | games | O(1) | AC | 0.031 s | 1132 KB | 11288462 |
| [1639_games.java](1639_games.java) | Java 1.8 | games | O(1) | AC | 0.125 s | 1608 KB | 11288464 |
| [1639_games.py](1639_games.py) | Python 3.12 x64 | games | O(1) | AC | 0.078 s | 412 KB | 11288463 |
| [1639_games.rs](1639_games.rs) | Rust 1.75 x64 | games | O(1) | AC | 0.046 s | 236 KB | 11303478 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1639_games_optimized.java](1639_games_optimized.java) | Java 1.8 | games | O(1) | AC | 0.109 s | 372 KB | 11303628 |
| [1639_games_optimized.py](1639_games_optimized.py) | Python 3.12 x64 | games | O(1) | AC | 0.078 s | 404 KB | 11301875 |
| [1639_games_optimized.go](1639_games_optimized.go) | Go 1.14 x64 | games | O(1) | AC | 0.031 s | 908 KB | 11328578 |
| [1639_parsing_implementation_optimized.rs](1639_parsing_implementation_optimized.rs) | Rust 1.75 x64 | parsing, implementation | O(1) | AC | 0.031 s | 48 KB | 11330235 |
