# 1067. Un árbol de carpetas reconstruido a partir de rutas completas

[Timus 1067](https://acm.timus.ru/problem.aspx?space=1&num=1067) · dificultad 357 · trees, sorting

Problema original del concurso regional ACM ICPC del noreste de Europa 2000–2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan `N` rutas de carpetas distintas (`1 ≤ N ≤ 500`), de hasta 80
caracteres cada una, con los nombres de carpeta separados por barras
invertidas. Un nombre tiene de 1 a 8 caracteres: letras mayúsculas,
dígitos y los caracteres especiales ``!#$%&'()-@^_`{}~``. Imprime el árbol
de carpetas: cada carpeta en su propia línea, sangrada con un espacio por
nivel, con las subcarpetas de cada carpeta justo después de ella y las
hermanas de un mismo padre en orden lexicográfico. Imprime cada
hermana junto con todo su subárbol antes de la siguiente.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas con las rutas.

## Salida

El árbol, una carpeta por línea.

## Evaluación

La salida debe ser igual al texto esperado; solo se ignoran los espacios
en blanco del final. Los espacios iniciales forman parte de la respuesta.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
BIN\TMP
DATA\LOG\JAN
BIN\DOC
BINARY
DATA\CFG
```

Salida:

```
BIN
 DOC
 TMP
BINARY
DATA
 CFG
 LOG
  JAN
```

## Solución

Cada ruta se coloca en un árbol de carpetas: se baja desde la raíz por los
nombres de la ruta y se crean las carpetas que faltan. Después, un
recorrido en profundidad imprime cada carpeta con tantos espacios como su
profundidad, visitando las subcarpetas en orden. Con un mapa ordenado en
cada carpeta el orden sale solo. `O(L log N)` para la longitud total `L` de
las rutas.

Con mapas ordenados esta cota cubre el peor caso. Las versiones básicas de Go y Python usan tablas hash y ordenan los nombres hermanos, por lo que su cota es esperada. Las colisiones pueden exigir examinar N nombres por búsqueda, con un coste máximo de O(LN + P) incluidos los P bytes de salida. El límite de longitud de las rutas acota la profundidad, así que P = O(L).

Sea D la profundidad máxima y P los bytes de salida. El árbol conserva
O(L) caracteres y nodos; DFS añade O(D) marcos y ordenar claves de grupos
hijos usa como máximo O(L) referencias en total. Las bases C++/Java/
Python/Rust que acumulan salida añaden O(P); Go emite con búfer acotado.
Las alternativas por rutas guardan O(L+N) datos/espacio de ordenación
y luego emiten; Python además prepara toda la entrada. Los bytes de
entrada retenidos se cuentan aparte, igual que la sangría de salida.

Detalles a tener en cuenta:

- ordenar las rutas completas como cadenas no basta: la barra invertida
  está en medio de la tabla de códigos, después de las mayúsculas y los
  dígitos pero antes de `^`, `_`, `` ` ``, `{`, `}` y `~`, así que `A!`
  quedaría entre `A` y `A\X`; los nombres hay que compararlos nivel por
  nivel;
- una carpeta en medio de una ruta puede no aparecer nunca sola, y nombres
  iguales bajo padres distintos son carpetas distintas;
- las rutas no tienen espacios, así que se pueden leer como tokens
  separados por espacios en blanco, lo que además ignora los retornos de
  carro.

Las respuestas se comprobaron ordenando todos los prefijos de todas las
rutas como tuplas de nombres: así cada carpeta queda justo antes de todo
su subárbol.

## Soluciones optimizadas

C++ y Python ordenan las rutas por sus secuencias de nombres de directorios. C++ sustituye el separador por un byte cero, anterior a cualquier carácter válido. Python ordena tuplas de cadenas de bytes. Las rutas con un prefijo de directorios común quedan juntas, así que solo se imprimen los componentes posteriores al prefijo compartido con la ruta anterior. P es el número de bytes de salida con sangría.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — mismo tiempo, menos memoria.
- **Python** — mismo tiempo, menos memoria.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- C++, Java y Rust guardan las subcarpetas en un mapa ordenado
  (`std::map`, `TreeMap`, `BTreeMap`); Go y Python guardan una tabla hash
  y ordenan sus claves al imprimir.
- Todos los lenguajes comparan los nombres por códigos de carácter, que es
  el orden que pide el problema para estos caracteres.
- Java divide una ruta con la expresión regular `\\`, una sola barra
  invertida escapada.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1067_trees_sorting.cpp](1067_trees_sorting.cpp) | G++ 13.2 x64 | trees, sorting | O(L log N) | AC | 0.015 s | 3472 KB | 11278872 |
| [1067_trees_sorting.go](1067_trees_sorting.go) | Go 1.14 x64 | trees, sorting | O(L log N) expected; O(LN + P) worst | AC | 0.015 s | 8376 KB | 11278874 |
| [1067_trees_sorting.java](1067_trees_sorting.java) | Java 1.8 | trees, sorting | O(L log N) | AC | 0.093 s | 7380 KB | 11278879 |
| [1067_trees_sorting.py](1067_trees_sorting.py) | Python 3.12 x64 | trees, sorting | O(L log N) expected; O(LN + P) worst | AC | 0.078 s | 6692 KB | 11278877 |
| [1067_trees_sorting.rs](1067_trees_sorting.rs) | Rust 1.75 x64 | trees, sorting | O(L log N) | AC | 0.031 s | 12116 KB | 11278881 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1067_sorting_optimized.cpp](1067_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(L log N + P) | AC | 0.015 s | 484 KB | 11310423 |
| [1067_sorting_optimized.py](1067_sorting_optimized.py) | Python 3.12 x64 | sorting | O(L log N + P) | AC | 0.078 s | 740 KB | 11310426 |
