# 2030. Difundir valores a vecinos de un árbol

[Timus 2030](https://acm.timus.ru/problem.aspx?space=1&num=2030) · dificultad 517 · dfs

Problema original de Nikita Sivukhin, del Concurso Regional de Programación por Equipos de los Urales 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un árbol no dirigido y conexo tiene `n` vértices numerados de 1 a `n`.
El vértice `v` empieza con un entero `a[v]`. Procesa las peticiones en
orden:

- `1 v`: toma el valor actual de `v` y suma esa instantánea a cada vecino.
  El valor de `v` permanece igual.
- `2 v`: muestra el valor actual de `v` módulo `P = 1000000007`.

Los vecinos reciben incrementos, sin reemplazar sus valores. Una
difusión usa el valor anterior a esa petición; las siguientes incluyen
todos los incrementos anteriores. Límites: `1 ≤ n,m ≤ 100000`, `0 ≤ a[v]
≤ 1000000000`, 2 segundos, 64 MB.

## Entrada

Primero `n`, seguido de una línea con los `n` valores iniciales. Las siguientes
`n-1` líneas contienen extremos `x y`, con `1 ≤ x,y ≤ n`, `x ≠ y`; se garantiza
conexión. Después aparecen `m` y `m` parejas `t v`, con `t` igual a 1 o 2,
`1 ≤ v ≤ n`.

## Salida

Para cada petición de tipo 2 imprime un residuo de `[0,P-1]` en una línea.
Si no hay consultas, no imprimas nada. Una difusión en un único vértice aislado
no cambia su valor.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
3
2 5 7
1 2
2 3
9
2 1
1 2
2 1
2 2
2 3
1 1
2 2
1 3
2 2
```

```
2
7
5
12
12
24
```

```
2
3 8
1 2
11
2 1
2 2
1 2
2 1
1 1
2 2
1 1
2 2
1 2
2 1
2 2
```

```
3
8
11
19
30
41
30
```

## Solución

Enraíza el árbol en el vértice 1 con un recorrido iterativo. Cada vecino es el
único padre, si existe, o un hijo. Divide una difusión en un incremento directo
al padre y un incremento diferido compartido por todos los hijos.

Guarda `direct[v]`, inicialmente `a[v]`, y `broadcast[v]`, inicialmente cero.
El segundo suma todas las instantáneas difundidas por `v`; el primero contiene
el valor inicial y los incrementos difundidos por sus hijos. El invariante es
`value(v) = direct[v] + broadcast[parent[v]] (mod P)` para un vértice no raíz;
la raíz tiene solamente `direct[root]`.

Primero calcula `delta = value(v)` en ambas peticiones. Una consulta lo
imprime. Una difusión suma `delta` a `broadcast[v]` y, si hay padre, a
`direct[parent[v]]`. Reduce todas las sumas módulo `P`. Las peticiones
nunca recorren los vecinos.

### Corrección

Al inicio no hay difusiones y el invariante da los valores iniciales.
Supón que se cumple antes de una difusión. Cada hijo de `v` lee
`broadcast[v]`; aumentar ese campo compartido añade exactamente `delta`
a todos los hijos. El padre recibe la misma cantidad en su propio
`direct`. La fuente lee su `direct` y el `broadcast` de su padre, campos
que no cambian, por lo que su valor sigue igual. Los demás vértices no
leen ningún campo modificado y tampoco cambian. Se realiza exactamente
la operación pedida y el invariante se conserva. Las consultas solo leen
el invariante; por inducción todas las respuestas son correctas. Reducir
durante el proceso es válido porque solo se hacen sumas enteras.

En el primer ejemplo el vértice 1 empieza en 2. Difundir el valor 5 del vértice central produce (7,5,12); las posteriores difusiones de los vértices 1 y 3 elevan el valor central a 12 y luego a 24. En el segundo se empieza en (3,8). El vértice 2 eleva primero el vértice 1 a 11; dos difusiones del vértice 1 conservan su propio 11 y elevan el vértice 2 a 19 y luego a 30. Una difusión del vértice 2 eleva el vértice 1 a 41 sin cambiar el vértice 2.

El recorrido cuesta `O(n)` y cada petición `O(1)`: tiempo total
`O(n+m)`. El árbol, los padres y los valores usan `O(n)` de espacio de
trabajo. Python almacena hasta `O(m)` cadenas de salida y Rust también
conserva la entrada, por lo que el total con búferes es `O(n+m)`. C++,
Go y Java procesan las peticiones y la salida como flujos.

Trampas:

- La fuente no recibe su propio incremento: no hay bucles.
- Captura el valor actual antes de modificar campos.
- Usa la suma difundida por el padre, no el valor actual del padre.
- Trata la raíz aparte para evitar una contribución ficticia de sí misma.
- Usa recorrido iterativo ante una cadena de 100000 vértices.
- Sin consultas no se debe imprimir un cero extra.

La versión didáctica de Python enraíza el árbol con un recorrido en anchura. En un árbol, todo vecino salvo el padre es un hijo. El valor de v es direct[v] + broadcast[parent[v]] módulo P. Al copiar, se suma ese valor a broadcast[v] para los hijos y a direct[parent[v]] para el padre. El padre de la raíz es cero. broadcast[0] permanece en cero y direct[0] nunca se lee, así que las mismas actualizaciones sirven para la raíz. Antes de procesar las consultas se liberan las listas de adyacencia y el orden del recorrido. Tiempo O(n+m), espacio O(n).

## Soluciones optimizadas

C++ y Rust conservan value(v)=direct[v]+broadcast[parent[v]] módulo10⁹+7. Copiar añade a broadcast[v] para hijos y direct[parent[v]] para padre. Cero es centinela: direct[0] no se lee y broadcast[0] queda cero, sin rama especial para raíz o árbol de un solo nodo. Los valores iniciales son como máximo 10⁹, por debajo del módulo. La suma de dos residuos alcanza como máximo 2(10⁹+6), cabe en uint32 y requiere restar el módulo a lo sumo una vez. Los índices de padres y aristas también caben en uint32. Construir padres iterativamente con estrella plana, liberar head/edges/order antes de consultas y asignar broadcast. Solo sobreviven tres arreglos, sin copiar iniciales, pares de arista ni entrada completa. E/S acotada; tiempo O(n+m), espacio O(n). Se conservan bases; Go/Java/Python reutilizan las admitidas.

La base Go #11293076 (0.062 s / 14016 KB) cubre el conjunto rápido por la comparación obligatoria de muestra pequeña del compilador exacto. Dos rivales elegibles Go 1.14 x64 seleccionan el segundo, #11101895 (0.343 s / 15188 KB), con límites de 0.39445 s y 17466.20 KB; se exigen ambas métricas. Sus puestos de familia 1/3 no son una alternativa. Java #11328336 (0.140 s / 8500 KB) cumple por clasificación ordinaria con 1/28 en ambas métricas. Ambos CPython cumplen con 1/2 de familia en tiempo y memoria: #11293078 (0.546 s / 26824 KB) y #11315850 (0.640 s / 25132 KB). No hay rivales exactos CPython 3.12; el único rival actual elegible de la familia usa PyPy 3.10, por lo que se aplica la clasificación ordinaria sin convertir PyPy en referencia exacta CPython. Se reutilizan los archivos sin duplicados idénticos. Las versiones solo didácticas no son objetivos de optimización.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

Normaliza después de cada suma: dos residuos suman como máximo `2000000012`,
seguro incluso en los arreglos `int` de Java. C++, Go y Rust usan campos más
anchos. Basta una resta condicional. Java usa arreglos primitivos de adyacencia
y análisis por bytes. Python lee por líneas y libera la adyacencia temporal
después de construir padres iterativamente. No se necesita recursión, umbral
de grado ni estructura logarítmica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2030_dfs.cpp](2030_dfs.cpp) | G++ 13.2 x64 | dfs | O(n+m) | AC | 0.109 s | 9368 KB | 11293074 |
| [2030_dfs.go](2030_dfs.go) | Go 1.14 x64 | dfs | O(n+m) | AC | 0.062 s | 14016 KB | 11293076 |
| [2030_dfs.java](2030_dfs.java) | Java 1.8 | dfs | O(n+m) | AC | 0.14 s | 8500 KB | 11328336 |
| [2030_dfs.py](2030_dfs.py) | Python 3.12 x64 | dfs | O(n+m) | AC | 0.546 s | 26824 KB | 11293078 |
| [2030_dfs.rs](2030_dfs.rs) | Rust 1.75 x64 | dfs | O(n+m) | AC | 0.062 s | 18652 KB | 11293082 |
| [2030_bfs.py](2030_bfs.py) | Python 3.12 x64 | bfs | O(n+m) | AC | 0.64 s | 25132 KB | 11315850 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2030_dfs_optimized.cpp](2030_dfs_optimized.cpp) | G++ 13.2 x64 | dfs | O(n+m) | AC | 0.031 s | 2800 KB | 11315500 |
| [2030_dfs_optimized.rs](2030_dfs_optimized.rs) | Rust 1.75 x64 | dfs | O(n+m) | AC | 0.046 s | 3172 KB | 11315501 |
