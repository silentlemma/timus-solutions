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

La primera línea contiene n m. Cada una de las siguientes n líneas contiene exactamente un comando:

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

## Soluciones optimizadas

La alternativa C++ guarda los nodos inmutables de las pilas y las parejas de cabezas de las entidades en una arena. Los nodos crecen desde el principio y las cabezas desde el final. Cada comando reserva como máximo un nodo o una entidad, por lo que bastan n + 2 parejas. La entrada interpreta palabras y números directamente mediante un búfer fijo de 64 KiB. Otro búfer de salida de 64 KiB formatea enteros directamente y escribe bloques completos. La arena conserva la cota O(n) y reduce el almacenamiento reservado frente a los arrays básicos. La implementación con arena indicada mejora tiempo y memoria frente al C++ básico.

## Notas por lenguaje

Python usa arrays de enteros compactos y lee un comando por línea. Go básico usa arrays de 32 bits y conserva los bytes de entrada. Java combina arrays de enteros, entrada de bytes con búfer y salida incremental. Rust básico guarda índices de 32 bits y conserva la entrada. Estas cuatro fuentes básicas ya cumplen los criterios comunes, por lo que no necesitan copias optimizadas adicionales. Las alternativas Go y Rust más lentas quedan en el archivo privado. El C++ básico legible se conserva junto al candidato con arena que ahorra memoria. Las tablas conservan juntos tiempo y memoria de cada Accepted. Cada lenguaje requerido necesita una implementación admisible y cada fila optimizada distinta debe cumplir los [criterios aplicables](../../../docs/RATING_CRITERIA.md). Las bases legibles con Accepted pueden quedar por debajo de la meta de rendimiento.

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
| [1992_trees_optimized.cpp](1992_trees_optimized.cpp) | G++ 13.2 x64 | trees | O(n) | AC | 0.046 s | 3712 KB | 11345740 |
