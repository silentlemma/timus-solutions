# 1641. Guardias

[Timus 1641](https://acm.timus.ru/problem.aspx?space=1&num=1641) · dificultad 511 · constructive

Problema original de Pavel Atnashev, del USU Junior Contest, octubre de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada uno de los n alumnos se encarga de una de las k aulas, y toda aula
necesita a alguien. Cada uno de los m días hacen guardia dos alumnos a
cargo de aulas distintas. Ningún par puede repetir guardia, y todo alumno
debe hacer guardia al menos una vez. Hay que dar un plan así; se sabe que
existe.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

n, k y m (2 ≤ k ≤ n ≤ 100).

## Salida

Numera alumnos 1..n y aulas 1..k. Imprime n líneas: la i contiene el aula del alumno i. Las siguientes m líneas contienen dos alumnos para cada día. Se acepta cualquier plan válido; pueden variar la asignación, el orden de parejas y su orientación si se mantienen todas las condiciones.

## Comprobación

El repositorio usa `judging: checker`. Lee n+2m tokens decimales sin signo, verifica n aulas en 1..k con todas representadas y m parejas de alumnos distintos en 1..n. Cada pareja une aulas distintas, ningún par no ordenado se repite y aparecen todos los alumnos. Admite cualquier plan válido, no una copia exacta del ejemplo. Ignora la disposición de blancos, sin imponer las n+m líneas indicadas; rechaza tokens extra/ausentes, rangos o planes inválidos.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 3 4
```

Salida:

```
1
2
3
1
2
3
1 2
3 4
5 6
1 3
```

### Ejemplo 2

Entrada:

```
7 2 4
```

Salida:

```
1
2
1
2
1
2
1
1 2
3 4
5 6
7 2
```

## Solución

En términos de grafos: repartir los alumnos en k grupos no vacíos y
elegir m aristas distintas entre grupos distintos que cubran a todos.
Para cubrir n alumnos hacen falta al menos ⌈n/2⌉ aristas, y como mucho
hay tantas como en el grafo k-partito completo. Ese número es máximo con
grupos lo más parejos posible, así que repartir las aulas por turno, al
alumno i el aula i mod k, nunca es peor que otro reparto; como el plan
existe, m cabe.

Con el reparto por turno, los alumnos i e i + 1 siempre tienen aulas
distintas, así que los pares (0, 1), (2, 3), … cubren a todos en ⌈n/2⌉
días; si n es impar, el último alumno va con el 0, o con el 1 si el 0
comparte su aula. Los días restantes toman en orden cualquier par no
usado de aulas distintas. C++ requiere O(n² log n) peor y Java O(n²); Go/Python/Rust, O(n²) esperado con el modelo habitual de tablas hash.

Detalles a tener en cuenta:

- importa cubrir primero a todos: llenar los días simplemente en orden
  podría gastarlos todos en los primeros alumnos (prueba 07);
- con k = n cada aula tiene un alumno y se permiten todos los pares
  (prueba 06).

Un verificador acepta cualquier plan válido; los planes del programa lo
pasan en las 1866 entradas factibles con n ≤ 12.

## Soluciones optimizadas

C++ y Java conservan la asignación equilibrada i mod k. Con tamaños sᵢ, hay (n²−Σsᵢ²)/2 parejas de salas distintas. Si dos salas difieren en al menos dos alumnos, trasladar uno de la mayor a la menor reduce Σsᵢ². Así se admite cualquier m factible. Primero se emiten parejas disjuntas de índices vecinos; con n impar, el último se une a cero o uno de habitación distinta. ceil(n/2) semillas cubren todos y son cota mínima de días. Después se recorren parejas cruzadas no ordenadas, saltando semillas por sus índices hasta m. Sin conjunto/matriz usada, arreglo de habitaciones ni lista completa. Un búfer de 8192 bytes sustituye el StringBuilder y Java evita Scanner. Peor O(n²), espacio extra O(1). Se conservan bases; Go/Python/Rust reutilizan las admitidas.

## Notas de lenguaje

Las cotas incluyen enumerar y guardar el plan. C++ simple requiere O(n² log n) en el peor caso: su set ordenado solo guarda O(n) semillas de cobertura; aulas y m días ocupan O(n+m). Go/Python también guardan solo semillas en map/set: tiempo numérico esperado O(n²), espacio O(n+m); las búsquedas hash no garantizan coste constante en el peor caso. Java usa boolean[n][n], m parejas y builder: O(n²+n+m) de espacio y O(n²) de tiempo peor. Rust inserta toda pareja elegida en HashSet, que crece hasta O(m), más aulas/días/salida: O(n+m) de espacio y O(n²) esperado. Cotas conservadoras con colisiones: O(n³) para Go/Python y O(n²(n+m)) para Rust. La entrada completa Python/Rust añade O(I) de espacio para I bytes, analizados por todas las versiones en O(I). La salida tiene O(n+m) caracteres por IDs de hasta tres cifras. C++/Java optimizados guardan arreglos de salida fijos, no todo el plan; espacio auxiliar independiente de n,m y enumeración peor O(n²).

Los Go, Python y Rust existentes cubren también la versión rápida sin duplicarse. La caché actual confirma que los tres cumplen la política compartida: se quitan sus estrellas antiguas. Java didáctico y optimizado cumplen; C++ usa el optimizado para rendimiento y conserva su versión clara. Rigen los [criterios comunes](../../RATING_CRITERIA.md), con solo tiempo estrictamente bajo 1024 KB y la sustitución de muestra pequeña/tick. No hay meta separada de primer puesto por lenguaje. Las siete fuentes exactas, pares Accepted/compilador/tiempo/memoria y comentarios útiles siguen intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1641_constructive.cpp](1641_constructive.cpp) | G++ 13.2 x64 | constructive | O(n² log n) | AC | 0.031 s | 300 KB | 11288471 |
| [1641_constructive.go](1641_constructive.go) | Go 1.14 x64 | constructive | Expected O(n²) | AC | 0.031 s | 1576 KB | 11288472 |
| [1641_constructive.java](1641_constructive.java) | Java 1.8 | constructive | O(n²) | AC | 0.125 s | 2048 KB | 11288474 |
| [1641_constructive.py](1641_constructive.py) | Python 3.12 x64 | constructive | Expected O(n²) | AC | 0.078 s | 1312 KB | 11288473 |
| [1641_constructive.rs](1641_constructive.rs) | Rust 1.75 x64 | constructive | Expected O(n²) | AC | 0.031 s | 660 KB | 11328280 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1641_constructive_optimized.cpp](1641_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n²) | AC | 0.015 s | 104 KB | 11315496 |
| [1641_constructive_optimized.java](1641_constructive_optimized.java) | Java 1.8 | constructive | O(n²) | AC | 0.109 s | 388 KB | 11315497 |
