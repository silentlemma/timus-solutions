# 1992. Compartir historiales inmutables de aprendizaje y deshacer

[Timus 1992](https://acm.timus.ru/problem.aspx?space=1&num=1992) · dificultad 372 · trees, simulation

Problema original de Egor Shchelkonogov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

La entidad 1 empieza sin programas aprendidos ni historial de deshacer.
Procese `n` órdenes con identificadores de programa `1..m`. Aprender
añade un programa y borra los deshacer de esa entidad. Deshacer quita el
último aprendido y lo registra; rehacer restaura el último deshecho.
Copiar crea una entidad con ambos historiales actuales. Una consulta
pide el último programa aprendido, o `basic` si no hay ninguno.

Límites: `1≤n,m≤500000`. Todas las órdenes son válidas: la entidad
existe, el programa nuevo no está aprendido, deshacer tiene un programa
que quitar y rehacer tiene un registro que restaurar. Un programa
deshecho puede aprenderse otra vez. Tiempo: 2 segundos; memoria: 64 MB.

## Entrada

La primera línea contiene `n m`, seguida de `n` órdenes:

- `learn c p`: aprender `p`, `1≤p≤m`, y borrar los deshacer de `c`.
- `rollback c`: deshacer el último programa aprendido.
- `relearn c`: restaurar el deshacer más reciente.
- `clone c`: copiar ambos historiales a la siguiente entidad nueva.
- `check c`: consultar el último aprendido.

Los identificadores nuevos siguen el orden de creación, después del
inicial 1. Copiar no modifica el original.

## Salida

Para cada `check`, en orden, escriba un identificador o `basic` en
minúsculas, uno por línea. Sin consultas, la salida es vacía.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

Entrada:

```
16 20
check 1
learn 1 4
learn 1 9
rollback 1
clone 1
relearn 2
learn 1 7
check 1
check 2
rollback 2
clone 2
relearn 3
rollback 1
check 1
check 3
check 2
```

Salida:

```
basic
7
9
4
9
4
```

El ejemplo propio primero imprime basic. La entidad 1 aprende 4 y 9, revierte 9 y copia ambas historias a la entidad 2. La 2 restaura 9, mientras aprender 7 en la 1 solo borra su propio historial de deshacer: las consultas dan 7 y 9. Revertir la 2 y copiarla crea la entidad 3 con el programa 9 pendiente, que la 3 restaura. La 1 revierte 7 independientemente; las tres consultas finales dan 4, 9 y 4 para las entidades 1, 3 y 2.

## Solución

Cada entidad tiene dos cabezas: `A`, pila de aprendidos con el más
reciente arriba, y `R`, pila de deshechos con el último rollback arriba.
Todas comparten un depósito de nodos. Un nodo `(programa,anterior)` es
inmutable después de crearse; el índice 0 representa vacío. Insertar `p`
sobre `h` crea `(p,h)`; sacar la cima lee su anterior.

- Aprender: `A=push(p,A)`, `R=0`.
- Deshacer: guardar `t=A`, luego `A=previous[t]`, `R=push(value[t],R)`.
- Rehacer: guardar `t=R`, luego `R=previous[t]`, `A=push(value[t],A)`.
- Copiar: copiar los dos índices enteros.
- Consultar: `value[A]` si `A` es no nulo, o `basic`.

Borrar historial solo pone su cabeza a cero; no elimine nodos
compartidos, pues otra entidad puede necesitarlos. Las copias comparten
colas inmutables y cada modificación sustituye solo sus propias cabezas.
No se recorre ni copia ninguna lista, ni hace falta un conjunto de
programas aprendidos: la entrada ya es válida.

Una cabeza no nula `h` representa `value[h]` seguido de la secuencia de
`previous[h]`; cero representa vacío. Crear un nodo añade exactamente un
elemento a la cima. Como los nodos antiguos nunca cambian, copiar una
cabeza conserva toda su secuencia aunque otras cabezas cambien después.

Por inducción, al inicio ambas historias son vacías. Aprender inserta el
programa y borra la secuencia de rehacer. Deshacer mueve exactamente el
último aprendido a deshechos; rehacer realiza el movimiento inverso.
Copiar mantiene ambas secuencias y consultar lee la cima correcta. Por
tanto, la representación cumple siempre la especificación y todas las
respuestas son correctas.

Aprender, deshacer y rehacer crean un nodo cada uno; copiar y consultar
ninguno. Hay como máximo `n` nodos y `n+1` entidades. Cuatro arreglos de
longitud `n+2` guardan valores, anteriores y las dos tablas de cabezas.
Todo cabe en 32 bits: `4·4·(500000+2)=8000032` bytes máximos, unos 7.63
MiB.

Cada orden requiere `O(1)` trabajo de pilas; tiempo total `O(n)` para
tokens acotados y memoria `O(n)`. Con `I` bytes de entrada y `B` de
salida, Go y Rust retienen además `I`; C++, Go, Python y Rust acumulan
`B`. Java escribe mediante un flujo con búfer y reutiliza un arreglo de
dígitos para no crear una cadena por respuesta numérica. Aquí `B≤7n`,
por lo que la memoria total sigue siendo lineal.

## Notas por lenguaje

Estas notas describen las cinco implementaciones sencillas; los cambios propios de almacenamiento y E/S de las optimizadas se explican abajo.

Python usa `array('i')` compacto y lee una orden por línea; tuplas por
nodo o listas copiadas cuestan demasiada memoria. Go usa arreglos de 32
bits y lector de bytes compatible con 1.14. Java usa `int` y entrada por
búfer. Rust usa índices `u32`, convertidos al acceder a vectores. Copiar
listas completas puede dar tiempo y memoria cuadráticos cuando muchas
entidades copian una historia profunda.

## Soluciones optimizadas

Las versiones en C++ y Rust guardan los nodos inmutables de las pilas y los pares de índices de sus cimas en un solo arreglo. Los nodos crecen desde el inicio y los pares desde el final. Cada comando crea como máximo un nodo o una entidad, así que bastan n + 2 pares. Go usa arreglos separados y un búfer de entrada de tamaño fijo. Las tres versiones procesan los comandos al leerlos y usan un búfer de salida. C++ usó 3860 KB en lugar de 13608 KB, Go 5688 KB en lugar de 32780 KB y Rust 3968 KB en lugar de 13340 KB. Los tiempos figuran en la tabla.

El tiempo medido en G++ 13.2 x64 aumenta de 0.156 a 0.187 s.

El tiempo medido en Go 1.14 x64 aumenta de 0.062 a 0.078 s.

El tiempo medido en Rust 1.75 x64 aumenta de 0.078 a 0.125 s.

Los Java y Python conservados también cubren el conjunto rápido, sin duplicar archivos. En la auditoría guardada, el envío Python 3.12 11292390 (0.609 s, 14972 KB) tiene puesto compartido 4/5 en tiempo y 1/5 en memoria: ambos cumplen la regla habitual de los diez primeros. Se exigen ambas métricas porque nuestra memoria alcanza al menos 1024 KB. La comparación contiene cuatro rivales en el PyPy 3.10 actual y ninguno en nuestro CPython 3.12 exacto, por lo que no se aplica la excepción de muestra pequeña del compilador exacto. Se elimina el asterisco obsoleto de Python sencillo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1992_trees.cpp](1992_trees.cpp) | G++ 13.2 x64 | trees | O(n) | AC | 0.156 s | 13608 KB | 11292388 |
| [1992_trees.go](1992_trees.go) | Go 1.14 x64 | trees | O(n) | AC | 0.062 s | 32780 KB | 11292389 |
| [1992_trees.java](1992_trees.java) | Java 1.8 | trees | O(n) | AC | 0.187 s | 10684 KB | 11328329 |
| [1992_trees.py](1992_trees.py) | Python 3.12 x64 | trees | O(n) | AC | 0.609 s | 14972 KB | 11292390 |
| [1992_trees.rs](1992_trees.rs) | Rust 1.75 x64 | trees | O(n) | AC | 0.078 s | 13340 KB | 11292393 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1992_trees_optimized.cpp](1992_trees_optimized.cpp) | G++ 13.2 x64 | trees | O(n) | AC | 0.187 s | 3860 KB | 11310373 |
| [1992_trees_optimized.go](1992_trees_optimized.go) | Go 1.14 x64 | trees | O(n) | AC | 0.078 s | 5688 KB | 11310343 |
| [1992_trees_optimized.rs](1992_trees_optimized.rs) | Rust 1.75 x64 | trees | O(n) | AC | 0.125 s | 3968 KB | 11310372 |
