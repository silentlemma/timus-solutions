# 1136. Pasar el orden izquierda-derecha-raíz de un árbol de búsqueda al orden derecha-izquierda-raíz

[Timus 1136](https://acm.timus.ru/problem.aspx?space=1&num=1136) · dificultad 100 · trees

Problema original del cuarto de final de la región central de Rusia, Rybinsk, 17–18 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un árbol binario de búsqueda tiene N claves enteras positivas distintas,
con 1<=N<=3000 y claves de valor máximo 65535. Se da su postorden
izquierda-derecha-raíz. Recupera el recorrido que visita recursivamente
el subárbol derecho, el izquierdo y por último la raíz.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N. Las siguientes contienen las N claves
distintas en postorden izquierda-derecha-raíz; pueden compartir línea.

## Salida

Imprime las claves en orden derecha-izquierda-raíz. El ejemplo y estos
programas usan una clave por línea; el enunciado exige el orden.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
9
31
17
55
80
63
42
```

Salida:

```
80
55
63
31
9
17
42
```

## Solución

Invertir el postorden izquierda-derecha-raíz da raíz-derecha-izquierda.
Cada antepasado aparece antes que sus descendientes. Se insertan las
claves en ese orden en un árbol de búsqueda vacío: las comparaciones
con antepasados ya presentes llevan cada clave a su posición original.
La respuesta visita recursivamente hijo derecho, izquierdo y nodo.

Insertar desde la raíz cuesta O(H). Una cadena tiene H=N: O(N^2) para
todas las inserciones y O(N) para el recorrido. Los valores de entrada,
tres arreglos del árbol y la salida retenida usan O(N) palabras con claves
de hasta cinco cifras; la recursión ocupa O(H) marcos. Python/Rust de
entrada completa retienen además O(I) bytes, y Python tokens de split.
Su espacio total es O(N+I); las demás bases necesitan O(N).

Los datos generados son válidos por construcción: tests/gen.py inserta
claves en un BST y emite izquierda-derecha-raíz. Comparar ambos métodos
comprueba sus salidas, no valida una secuencia arbitraria.

## Soluciones optimizadas

Los programas distintos del método lineal en C++, Go, Python y Rust reconstruyen el
mismo árbol con pila monótona en O(N) tiempo y espacio. Se lee el postorden
invertido. Si la clave siguiente supera la cima, es su hijo derecho.
En otro caso se extraen claves mayores; la última extraída es el padre,
y la nueva clave inicia su subárbol izquierdo. Cada índice entra y sale
de la pila como mucho una vez.

C++, Go y Python vacían y reutilizan esa pila para un DFS raíz-izquierda-
derecha, guardan las claves en un búfer order separado y lo imprimen al
revés para obtener derecha-izquierda-raíz. Los arreglos de hijos, la pila
reutilizada y order ocupan O(N) cada uno. El Rust versión alternativa en Rust
usa un bit de visita en la pila y emite directamente el orden final, sin
ese búfer. Las claves caben en u16 y N<=3000 deja un bit de índice para
la marca. Entrada, árbol y recorrido siguen usando O(N) en total.

Java reutiliza su archivo legible de inserción ya apto, sin copia idéntica.
Las tablas muestran las medidas Accepted emparejadas de cada archivo,
no una prueba de velocidad aislada de la reconstrucción o la E/S.

## Notas por lenguaje

La recursión de las bases tiene profundidad O(H), hasta N=3000. Python
fija su límite en 10000. Las pruebas Java usan explícitamente `-Xss64m`;
el Accepted del fuente exacto verifica también la ejecución en el juez.
Estos resultados corresponden a esas configuraciones y no garantizan
una pila suficiente con ajustes arbitrarios de JVM o sistema operativo.

Los nueve fuentes exactos cumplen los
[criterios compartidos](../../RATING_CRITERIA.md) en la auditoría guardada.
Go y Python comparan tiempo y memoria con su referencia de muestra pequeña;
las demás entradas aptas solo tiempo porque usan menos de 1024 KB.
Las bases legibles se conservan junto a los programas lineales distintos.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

La implementación lineal Rust sigue como alternativa básica: registra menos memoria pero más tiempo que la versión Rust por inserción. Su mejor complejidad asintótica no anula la comparación de papeles con prioridad al tiempo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1136_trees.cpp](1136_trees.cpp) | G++ 13.2 x64 | trees | O(N^2) | AC | 0.015 s | 348 KB | 11303079 |
| [1136_trees.go](1136_trees.go) | Go 1.14 x64 | trees | O(N^2) | AC | 0.031 s | 2200 KB | 11303083 |
| [1136_trees.java](1136_trees.java) | Java 1.8 | trees | O(N^2) | AC | 0.109 s | 640 KB | 11303090 |
| [1136_trees.py](1136_trees.py) | Python 3.12 x64 | trees | O(N^2) | AC | 0.500 s | 1508 KB | 11303091 |
| [1136_trees.rs](1136_trees.rs) | Rust 1.75 x64 | trees | O(N^2) | AC | 0.031 s | 804 KB | 11303094 |
| [1136_dfs_trees.rs](1136_dfs_trees.rs) | Rust 1.75 x64 | dfs, trees | O(N) time; O(N) space | AC | 0.046 s | 92 KB | 11325515 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1136_trees_optimized.cpp](1136_trees_optimized.cpp) | G++ 13.2 x64 | trees | O(N) | AC | 0.015 s | 188 KB | 11303566 |
| [1136_trees_optimized.go](1136_trees_optimized.go) | Go 1.14 x64 | trees | O(N) | AC | 0.031 s | 1052 KB | 11303567 |
| [1136_trees_optimized.py](1136_trees_optimized.py) | Python 3.12 x64 | trees | O(N) | AC | 0.078 s | 1028 KB | 11303568 |
