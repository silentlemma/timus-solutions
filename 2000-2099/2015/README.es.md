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

`2015_sorting_binary_search.java`. Sustituye probar todos los amigos por apartamento por presupuestos ordenados y argmáximos de beneficio en sufijos. Para dos habitaciones busca el primer presupuesto>=ceil(rent/2) e inspecciona un amigo óptimo, comprobando aparte vivir solo y presupuesto propio. Conserva IDs y empates de menor amigo, primer apartamento y opción solo. Procesa apartamentos al leer, sin tabla. N amigos,M apartamentos y ordenación S(N) dan O(N+S(N)+M log(N+1)), usualmente O(N log N+M log(N+1)), espacio O(N), con cero amigos permitido. El algoritmo distinto se llama sorting_binary_search; conserva fuerza bruta didáctica.

Frente a `2015_bruteforce.java`: tiempo 0.109 s → 0.093 s; memoria 368 KB → 544 KB.

C++ y Rust ordenan los amigos por presupuesto y precalculan el de mayor beneficio en cada sufijo. Para un piso de dos habitaciones, la búsqueda binaria encuentra al primero que puede pagar la mitad del alquiler. El resumen del sufijo da el mejor compañero elegible. C++ guarda índices de sufijo separados. Rust mantiene el orden de presupuestos y sobrescribe beneficio e identificador con la mejor opción del sufijo. Rust guarda los amigos en un vector fijo con identificadores de 16 bits y usa búferes fijos de bytes para entrada y salida decimal mediante la biblioteca de ejecución de C.

Las bases [2015_bruteforce.go](2015_bruteforce.go) y [2015_bruteforce.py](2015_bruteforce.py) cubren sus conjuntos rápidos sin copias mediante las comparaciones obligatorias de versión exacta con muestra pequeña. Go #11292536 (0.015 s / 1136 KB) tiene un rival Go 1.14 x64 #10787649 (0.015 s / 1184 KB): límites 0.031 s y 1361.60 KB, ambas métricas exigidas y cumplidas. CPython 3.12 x64 #11292543 (0.078 s / 584 KB) tiene seis rivales exactos; el tercero #11122671 (0.078 s / 940 KB) fija límite temporal 0.093 s. Nuestra memoria bajo 1024 KB queda exenta, solo se exige tiempo. Java de fuerza bruta #11325564 (0.109 s / 368 KB) es una base correcta conservada, no representa el conjunto rápido: tiempo 18/75 incumple diez primeros y el límite del 15% superior, 12. El Java distinto con ordenación/búsqueda binaria #11325029 (0.093 s / 544 KB) cubre Java con tiempo 8/75 y memoria exenta. Ni Java ni Python sencillos se marcan como objetivos de optimización.

## Notas por lenguaje

Todas las familias usan los [criterios compartidos](../../RATING_CRITERIA.md): normalmente diez primeros o 15% superior, sustituidos por referencia/tick prescritos con 1–10 rivales exactos; memoria propia bajo 1024 KB exenta. Se excluyen tiempos ajenos inferiores a 0.015 s antes de contar/seleccionar; solo se normalizan nuestros tiempos inferiores. No hay meta separada de primer puesto ni admisión por mejora del 30%. La discusión antigua usaba la instantánea del 18 de noviembre de 2026 sin corte por ID o fecha; se mantienen separadas las parejas históricas Accepted. Las filas didácticas revalidadas tienen sus propios IDs y medidas y no se llaman optimizaciones. La base C++ ya cumple con tiempo 1/67; se conserva la medición optimizada C++ 0.001 s, normalizada a 0.015 s solo para comparar.

Rust tiene clasificación numérica desconocida porque faltan rivales elegibles en compiladores actuales y antiguos. La auditoría aplica aparte la aprobación cualitativa existente vinculada al Rust optimizado #11311237, C++ #11310956 y enunciado inglés intacto. Su procedencia es revisión asistida por modelo y adjudicación manual de excepciones, sin afirmar prueba manual individual ni puesto numérico. Se conserva el marcador Rust existente mientras faltan datos numéricos, junto con la base Rust separada para enseñanza.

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
| [2015_binary_search_sorting.cpp](2015_binary_search_sorting.cpp) | G++ 13.2 x64 | binary_search, sorting | O((n+m) log(n+2)) | AC | 0.001 s | 116 KB | 11310956 |
| [2015_sorting_binary_search.rs](2015_sorting_binary_search.rs) \* | Rust 1.75 x64 | sorting, binary_search | O((n+m) log(n+2)) | AC | 0.015 s | 68 KB | 11311237 |
| [2015_sorting_binary_search.java](2015_sorting_binary_search.java) | Java 1.8 | sorting, binary_search | O(N+S(N)+M log(N+1)) | AC | 0.093 s | 544 KB | 11325029 |

\* Accepted; la clasificación numérica de este Rust optimizado es desconocida, no un fallo medido. La auditoría registra aparte una aprobación cualitativa vinculada a los fuentes, que no establece un puesto numérico. Se conserva el marcador existente mientras faltan datos numéricos comparables.
