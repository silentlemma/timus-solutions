# 1155. Vaciar de partículas las esquinas de un cubo por pares

[Timus 1155](https://acm.timus.ru/problem.aspx?space=1&num=1155) · dificultad 171 · constructive

Problema original del campeonato de programación por equipos de los Urales, Perm, abril de 2001, ronda en inglés.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Ocho cámaras, de `A` a `H`, están en las esquinas de un cubo (`A B C D`
alrededor de una cara, `E F G H` encima en el mismo orden), cada una con
0 a 100 partículas. Una operación crea o destruye dos partículas en dos
cámaras vecinas, una en cada una. Imprime como mucho 1000 operaciones
que vacíen todas las cámaras, o `IMPOSSIBLE`.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Una línea con ocho enteros de 0 a 100, de `A` a `H` en orden.

## Salida

Una operación por línea: las dos cámaras y `+` o `-`; o `IMPOSSIBLE`.

## Evaluación

Se acepta cualquier secuencia válida. El comprobador repite las
operaciones: cada una debe unir cámaras vecinas, ninguna cámara puede
bajar de cero, puede haber como mucho 1000, y al final todas las cámaras
deben quedar vacías. `IMPOSSIBLE` debe imprimirse justo cuando los dos
lados de abajo difieren.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 1 0 0 0 0 1 0
```

Salida:

```
AB-
BC+
AB-
CG-
```

### Ejemplo 2

Entrada:

```
0 0 1 0 0 0 0 0
```

Salida:

```
IMPOSSIBLE
```

## Solución

Se colorean las esquinas como un tablero de ajedrez: `A C F H` en un lado
y `B D E G` en el otro. Cada arista une los dos lados, así que cada
operación cambia los totales de ambos lados en la misma cantidad y su
diferencia nunca cambia. Si la diferencia no es cero, la respuesta es
`IMPOSSIBLE`.

Si no, primero se recorren una vez las doce aristas y en cada una se
destruyen tantos pares como permiten sus dos extremos. Las cantidades
solo bajan, así que después cada arista tiene un extremo vacío. Una
esquina que aún tiene partículas tiene vacías sus tres vecinas, y su
esquina opuesta, la única del otro lado que no es vecina suya, guarda
todas las partículas de ese lado. Como los totales son iguales, lo que
queda son `k` partículas en cada una de dos esquinas opuestas `u` y `w`.
Están a tres aristas, `u x y w`, y el trío «crear en `x y`, destruir en
`u x`, destruir en `y w`» quita una de cada una. La primera pasada usa
como mucho 400 operaciones y el resto como mucho `3·100`, así que nunca se
llega al límite de 1000.

Sean T las partículas iniciales, R las operaciones e I los bytes de entrada. El trabajo es O(I + R), o bien O(T + 1) con ocho números acotados, pues R ≤ 3T/2. El estado del cubo es constante. C++, Java, Python y Rust básico acumulan O(R + 1) de salida. Go y Rust optimizado escriben con búfer. Rust, Python y Go optimizado también almacenan O(I) de entrada.

## Soluciones optimizadas

Go convierte los tokens de un búfer de bytes en lugar de la lectura con formato. Ambas versiones de Go emiten operaciones con el mismo escritor con búfer. Java usa arreglos fijos y lectura de bytes con búfer. En ambos lenguajes mejoraron tiempo y memoria. Rust usa arreglos fijos y escribe progresivamente. Python repite bloques de bytes para las aristas y los cuatro pares opuestos y los une antes de escribir. Estos dos lenguajes empatan en tiempo con menor memoria.

## Notas por lenguaje

- Todos usan invariante bipartito y eliminación por aristas, pero las
  operaciones pueden diferir. Con B=H=1 y lo demás cero, Python
  simple usa H-G-F-B y optimizado H-D-C-B. Ambas rutas de tres pasos
  son válidas; el checker reproduce legalidad y conteos finales,
  sin exigir bytes idénticos.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive.cpp](1155_constructive.cpp) | G++ 13.2 x64 | constructive | O(T+1) | AC | 0.015 s | 404 KB | 11281010 |
| [1155_constructive.go](1155_constructive.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.031 s | 1116 KB | 11281106 |
| [1155_constructive.java](1155_constructive.java) | Java 1.8 | constructive | O(T+1) | AC | 0.156 s | 3884 KB | 11281181 |
| [1155_constructive.py](1155_constructive.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 612 KB | 11281128 |
| [1155_constructive.rs](1155_constructive.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 436 KB | 11281207 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive_optimized.java](1155_constructive_optimized.java) | Java 1.8 | constructive | O(T+1) | AC | 0.093 s | 456 KB | 11307261 |
| [1155_constructive_optimized.rs](1155_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 216 KB | 11307262 |
| [1155_constructive_optimized.py](1155_constructive_optimized.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 580 KB | 11323578 |
| [1155_constructive_optimized.go](1155_constructive_optimized.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.015 s | 948 KB | 11331195 |
