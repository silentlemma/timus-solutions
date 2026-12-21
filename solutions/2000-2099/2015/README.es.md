# 2015. Elegir Vivienda y Convivencia Dentro del Presupuesto

[Timus 2015](https://acm.timus.ru/problem.aspx?space=1&num=2015) · dificultad 300 · bruteforce

Problema original de Eugene Kurpilyansky, de la subregión oriental del NEERC 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Elige un apartamento para vivir sin compañía o compartir con una persona
de la lista. Sin compañía se admite una o dos habitaciones; compartir
exige dos. En solitario se paga toda la renta; al compartir, cada
persona paga exactamente la mitad y debe respetar su propio presupuesto.
La puntuación suma el beneficio del apartamento y el beneficio de vivir
sin compañía para ese número de habitaciones, o el de la amistad
elegida. Busca cualquier opción asequible de puntuación máxima. Si no
existe ninguna, informa de que no se puede alquilar.

## Entrada

Primero el presupuesto propio y los beneficios de vivir sin compañía con
una y dos habitaciones. Después `n`, `0 ≤ n ≤ 256`, y `n` pares de
presupuesto y beneficio de cada amistad. Luego `m`, `1 ≤ m ≤ 256`, y `m`
ternas: habitaciones (1 o 2), renta completa y beneficio. Presupuestos y
rentas son enteros de 1 a 100 000; beneficios de 0 a 100 000. Los
identificadores empiezan en 1 y siguen el orden de entrada. Tiempo
límite 1 segundo, memoria 64 MB.

## Salida

Para alquilar `i` sin compañía escribe `You should rent the apartment #i
alone.`. Con la amistad `j`, `You should rent the apartment #i with the
friend #j.`. Sin opciones asequibles, `Forget about apartments. Live in
the dormitory.`. Sustituye `i,j` por los identificadores y conserva
palabras, espacios, signos `#` y punto final.

## Evaluación

Un comprobador verifica la frase, los números, las habitaciones y ambos
presupuestos y compara la puntuación con el óptimo; se acepta cualquier
elección óptima, y la negativa solo si nada es asequible.

## Ejemplos

```
7 3 5
1
4 6
2
1 7 9
2 15 40
```

```
You should rent the apartment #1 alone.
```

```
8 0 1
2
4 9
6 5
2
2 9 8
1 8 12
```

```
You should rent the apartment #1 with the friend #2.
```

```
3 0 4
0
1
2 7 99
```

```
Forget about apartments. Live in the dormitory.
```

Primero, el apartamento 1 solo puntúa 9+3=12; el otro cuesta 15 y su mitad 7.5 supera el presupuesto propio 7. Segundo, compartir el apartamento 1 exige 4.5 por persona: el amigo 1 no puede pagarlo pese a su mayor beneficio; el amigo 2 da 8+5=13 frente a 12 del apartamento 2 solo. Finalmente no hay amigos y renta 7 supera presupuesto 3.

## Solución

Recorre los apartamentos en orden. Si la renta completa cabe en el
presupuesto propio, considera
`beneficio_apartamento+beneficio_individual[habitaciones−1]`. Para dos
habitaciones prueba además cada amistad. Compartir es factible
exactamente si `renta≤2·presupuesto_propio` y
`renta≤2·presupuesto_amigo`, con puntuación
`beneficio_apartamento+beneficio_amigo`. Las comparaciones duplicadas
son exactas incluso con renta impar, sin división ni coma flotante.

Guarda la mejor puntuación y los dos identificadores. Inicializa a −1,
menor que cualquier puntuación factible. Actualiza solo ante mejora
estricta: así los empates son deterministas, aunque el juez no lo exige.
Internamente, identificador de amistad cero indica vivir sin compañía.
Si nunca se actualiza, escribe que no se puede alquilar.

Toda opción legal es un apartamento en solitario o uno de dos
habitaciones con exactamente una amistad. Los bucles las consideran
todas y descartan exactamente los pagos que exceden un presupuesto. La
puntuación suma precisamente los dos beneficios relevantes. Por
inducción, la opción guardada es máxima entre las factibles ya vistas;
al terminar es óptima global o no existe ninguna. La inicialización
negativa distingue un óptimo factible de cero puntos de la
imposibilidad.

Hay como máximo `m(n+1) ≤ 65 792` candidatos: tiempo `O(m(n+1))`,
también para `n=0`. La entrada ocupa espacio `O(n+m)` y seleccionar
requiere `O(1)` adicional. Puntuaciones y presupuestos duplicados no
superan 200 000; bastan enteros ordinarios con signo. Otra opción es
ordenar amistades por presupuesto y consultar el mejor beneficio
asequible, pero aquí ya basta enumerar.

## Soluciones optimizadas

Se ordenan los amigos por presupuesto. Para cada sufijo se guardan el máximo beneficio y el índice original que lo alcanza. Si se puede pagar la mitad de un piso de dos habitaciones, se busca por bisección el primer amigo cuyo presupuesto duplicado cubra el alquiler. Los candidatos válidos forman exactamente ese sufijo. Se compara su mejor opción con las de vivir solo. Para n amigos y m pisos se usan O(n + S(n) + m log(n+2)) tiempo y O(n+1) palabras de trabajo. S(n) es el coste de ordenar n amigos. C++ y Rust tardan O(n log(n+2)) en este paso. Java 8 ordena claves long normalmente en O(n log(n+2)), con cota conservadora O(n²) en el peor caso. Los bits altos guardan el presupuesto y los bajos el índice original. Sin amigos todavía se tarda tiempo lineal en leer y comprobar los m pisos.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — los tiempos empatan al aplicar el mínimo de comparación de 0,015 s al registro histórico de 0,001 s. La versión optimizada usa menos memoria.
- **Rust** — menos tiempo, menos memoria.
- **Java** — menos tiempo, más memoria.

## Notas por lenguaje

C++ y Java usan índices de sufijo. Rust escribe el beneficio y el identificador elegidos en cada entrada sin alterar su presupuesto, preservando la búsqueda binaria. Go y Python recorren directamente los amigos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2015_bruteforce.cpp](2015_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(m (n + 1)) | AC | 0.015 s | 404 KB | 11292526 |
| [2015_bruteforce.go](2015_bruteforce.go) | Go 1.14 x64 | bruteforce | O(m (n + 1)) | AC | 0.015 s | 1136 KB | 11292536 |
| [2015_bruteforce.java](2015_bruteforce.java) | Java 1.8 | bruteforce | O(m (n + 1)) | AC | 0.109 s | 368 KB | 11325564 |
| [2015_bruteforce.py](2015_bruteforce.py) | Python 3.12 x64 | bruteforce | O(m (n + 1)) | AC | 0.078 s | 584 KB | 11292543 |
| [2015_bruteforce.rs](2015_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(m (n + 1)) | AC | 0.031 s | 240 KB | 11292565 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2015_binary_search_sorting_optimized.cpp](2015_binary_search_sorting_optimized.cpp) | G++ 13.2 x64 | binary_search, sorting | O((n+m) log(n+2)) | AC | 0.001 s | 116 KB | 11310956 |
| [2015_sorting_binary_search_optimized.rs](2015_sorting_binary_search_optimized.rs) | Rust 1.75 x64 | sorting, binary_search | O((n+m) log(n+2)) | AC | 0.015 s | 68 KB | 11311237 |
| [2015_sorting_binary_search_optimized.java](2015_sorting_binary_search_optimized.java) | Java 1.8 | sorting, binary_search | O(n+S(n)+m log(n+2)) | AC | 0.093 s | 552 KB | 11344022 |
