# 1107. Separar multiconjuntos que difieren en un elemento

[Timus 1107](https://acm.timus.ru/problem.aspx?space=1&num=1107) · dificultad 424 · math

Problema original de Dmitry Filimonenkov, del Tetrahedron Team Contest, mayo de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `K ≤ 50 000` multiconjuntos distintos de artículos numerados `1..N`,
cada uno con 1 a 100 elementos; el orden de los elementos no importa, las
repeticiones sí. Dos multiconjuntos son parecidos si uno se convierte en
el otro quitando un elemento o cambiando un elemento por otro artículo.
Asigna a cada multiconjunto uno de `M` grupos (`0 < N < M ≤ 100`) de modo
que dos multiconjuntos parecidos nunca compartan grupo, o imprime `NO` si
es imposible.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N K M` y luego `K` líneas: el tamaño de un multiconjunto seguido de sus
elementos, separados por espacios simples.

## Salida

`YES` y luego el grupo de cada multiconjunto, uno por línea, en el orden
de la entrada; o `NO`.

## Evaluación

Se acepta cualquier asignación válida. El comprobador suma pesos
aleatorios de 64 bits módulo 2^64 dentro de cada grupo. Para una
eliminación compara el hash completo del multiconjunto menor con el
hash del mayor tras quitar un elemento. Para un reemplazo compara
hashes tras quitar un elemento de cada multiconjunto. Una colisión
puede rechazar una asignación válida: no es una prueba exacta de identidad.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 8 4
1 1
1 2
1 3
2 1 1
2 1 2
2 2 2
2 1 3
3 1 1 2
```

Salida:

```
YES
2
3
4
3
4
1
1
1
```

## Solución

La respuesta es siempre `YES`: un multiconjunto de suma `S` va al grupo
`S mod (N + 1) + 1`, que existe porque `M ≥ N + 1`. Quitar un elemento
cambia la suma en su valor, `1..N`; cambiar un artículo por otro la
cambia en una cantidad no nula entre `−(N − 1)` y `N − 1`. Ningún cambio
es múltiplo de `N + 1`, así que los multiconjuntos parecidos siempre
reciben grupos distintos. `O(tamaño total)`.

Sean I los bytes de entrada, P los de salida y B la línea más larga
de una colección. C++/Java simples acumulan O(P) salida con búferes de
entrada fijos; Go simple usa flujos con búferes fijos en ambos sentidos.
Rust simple retiene O(I+P) bytes. Python simple conserva todas las líneas
y grupos, más tokens de la línea actual: O(I+K+B+P) espacio. Ninguna
versión guarda todos los artículos como enteros. C++/Go/Rust optimizados
usan O(1) espacio auxiliar respecto de I y K; Python optimizado usa
O(B+P). Los grupos no superan 100, de modo que P=O(K).

Detalles a tener en cuenta:

- la entrada tiene hasta cinco millones de artículos, así que hay que leer
  rápido: un `scanf` simple o una lista de tokens por número son
  demasiado lentos o demasiado grandes;
- multiconjuntos iguales compartirían grupo, pero la entrada garantiza
  que todos son distintos.

Las respuestas se comprobaron con el comprobador de resúmenes en todas
las pruebas; el propio comprobador se contrastó con una comparación de
cada par de multiconjuntos en un centenar de entradas pequeñas, con
asignaciones correctas y aleatorias.

## Soluciones optimizadas

Las nuevas versiones C++, Go, Python y Rust mantienen la construcción por suma módulo N+1. Quitar un elemento cambia la suma en 1..N; reemplazarlo, en un valor no nulo de magnitud máxima N−1. Ninguno es múltiplo de N+1, por lo que un grupo no contiene pares prohibidos. Se procesa cada colección sin guardar todos sus elementos. C++, Go y Rust usan búferes acotados; Python lee una colección por línea y acumula solo los grupos en bytearray. Para S elementos, el tiempo es O(S). Python guarda una línea y O(K) bytes de salida; las otras versiones usan espacio auxiliar acotado. Se conservan las bases y Java, ya admitida.

El envío aceptado en G++ 13.2 x64 tarda 0.062 s frente a 0.015 s de la base y usa 92 KB frente a 404 KB.

Las implementaciones base aceptadas [1107_math.java](1107_math.java) también cubren el conjunto rápido: en la instantánea de comparación guardada ya cumplen la regla de inclusión por estar en el 15% superior o en los diez primeros puestos, tanto en tiempo como en memoria. Se reutilizan los mismos fuentes sin copias idénticas. Un asterisco señala una versión que todavía no alcanza el objetivo de clasificación de su lenguaje.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- C++, Go y Java leen los bytes con sus propios lectores de números con
  búfer.
- Python lee toda la entrada de una vez y la parte en líneas; una lista
  de tokens con los cinco millones de números no cabría en 64 MB, y leer
  línea a línea es el doble de lento.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1107_math.cpp](1107_math.cpp) | G++ 13.2 x64 | math | O(total size) | AC | 0.015 s | 404 KB | 11279187 |
| [1107_math.go](1107_math.go) | Go 1.14 x64 | math | O(total size) | AC | 0.046 s | 980 KB | 11279188 |
| [1107_math.java](1107_math.java) | Java 1.8 | math | O(total size) | AC | 0.078 s | 1608 KB | 11279190 |
| [1107_math.py](1107_math.py) | Python 3.12 x64 | math | O(total size) | AC | 0.562 s | 16972 KB | 11279189 |
| [1107_math.rs](1107_math.rs) | Rust 1.75 x64 | math | O(total size) | AC | 0.031 s | 9300 KB | 11279191 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1107_math_optimized.cpp](1107_math_optimized.cpp) | G++ 13.2 x64 | math | O(S) | AC | 0.062 s | 92 KB | 11314882 |
| [1107_math_optimized.go](1107_math_optimized.go) | Go 1.14 x64 | math | O(S) | AC | 0.046 s | 284 KB | 11314885 |
| [1107_math_optimized.py](1107_math_optimized.py) | Python 3.12 x64 | math | O(S) | AC | 0.531 s | 608 KB | 11314887 |
| [1107_math_optimized.rs](1107_math_optimized.rs) | Rust 1.75 x64 | math | O(S) | AC | 0.015 s | 44 KB | 11314890 |
