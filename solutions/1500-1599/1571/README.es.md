# 1571. Intérpretes

[Timus 1571](https://acm.timus.ru/problem.aspx?space=1&num=1571) · dificultad 451 · constructive

Problema original de Sergey Pupyrev, del XII Campeonato de Programación de la Universidad Estatal de los Urales, 6 de octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Cada uno de N ≤ 100 equipos de obra habla un idioma. Un intérprete sabe
dos idiomas cualesquiera. Cada dos equipos deben poder hablar, y ningún
otro equipo debe entender su conversación. Hay que imprimir el menor
número de intérpretes con sus idiomas como `idioma1-idioma2`, o
`Impossible`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primero 1 ≤ N ≤ 100. Cada una de las siguientes N líneas da un idioma: una palabra no vacía de hasta diez letras latinas minúsculas. Puede repetirse. El comprobador del repositorio exige esas mismas cotas para los nombres de idiomas de intérpretes.

## Salida

El número de intérpretes y sus pares de idiomas, o `Impossible`. Se
acepta cualquier conjunto óptimo.

## Evaluación

El repositorio usa un comprobador semántico y acepta cualquier salida que satisfaga estas condiciones. El comprobador exige el mínimo número de intérpretes y pares de lenguas distintas con nombres de hasta diez letras minúsculas. Toda pareja de lenguas de equipos debe conectarse mediante lenguas que no hable otro equipo. Impossible debe coincidir con la inviabilidad esperada.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
english
a
b
c
```

Salida:

```
4
english-z
a-z
b-z
c-z
```

## Solución

Una brigada requiere cero intérpretes; dos requieren cero si comparten idioma y uno si difieren. Para N≥3, un idioma repetido hace imposible la privacidad: otro hablante puede entender alguna conversación de ese idioma con una tercera brigada. En otro caso los k=N idiomas son distintos.

Modele idiomas como vértices e intérpretes como aristas no dirigidas. Cada pareja necesita un camino sin otros idiomas de brigadas en su interior, así que los k vértices están en una componente. Si contiene h≥1 idiomas auxiliares, la conectividad exige k+h−1≥k aristas. Si bastaran como máximo k−1 intérpretes, h=0 y habría exactamente k−1 aristas: un árbol solo con idiomas de brigadas. Para k≥3 hay un vértice no hoja, y el camino único entre dos ramas pasa por esa tercera brigada, violando privacidad. Esto prueba la cota k para grafos arbitrarios con idiomas auxiliares o ciclos.

Una estrella con centro no hablado alcanza k: cada brigada tiene un intérprete y cada pareja usa dos aristas. Sirve english si está libre; si no, un nombre libre de una o dos letras. Hay 26+26²=702 candidatos y como máximo 100 ocupados. También pueden ser óptimas aristas directas: tres idiomas distintos admiten un triángulo.

Con longitud L≤10 y universo fijo H=702, conjuntos ordenados y variantes de ordenación cuestan O(NL log(N+1)); contar con hash cuesta O(NL) esperado y O(N²L) como cota conservadora con colisiones. Se prueban como máximo N+1 candidatos; algunos docentes materializan antes los H nombres. Idiomas, conjuntos y salida ocupan O(NL), más O(H) para lista o tabla de ocupación. Leer todo retiene además O(I) bytes. Python perezoso evita la lista completa H. Los arrays nativos fijos reservan el máximo de 100 brigadas, sin convertir la construcción en un algoritmo en flujo de espacio constante respecto a N.

- dos equipos de un mismo idioma no necesitan a nadie, pero tres equipos
  con un idioma repetido son imposibles (pruebas 03, 05);
- un equipo puede hablar english, así que el idioma central debe ser uno
  que ningún equipo hable (pruebas 06, 08);
- se aceptan otras respuestas, como un triángulo de pares directos para
  tres equipos, así que un verificador comprueba la privacidad.

## Soluciones optimizadas

`1571_constructive_optimized.java` cambia Scanner por FastInput con búfer para el contador positivo y palabras minúsculas. Mantiene HashSet, búsqueda de centro y salida StringBuilder. La comparación siguiente pertenece a Accepted anteriores; esta revisión de comentarios necesita su propio Accepted.

Frente a `1571_constructive.java`: tiempo 0.156 s → 0.078 s; memoria 1712 KB → 668 KB.

`1571_constructive_optimized.py`. Mantiene casos de lenguas repetidas y estrella mínima mediante lengua ajena a equipos. Genera nombres de una/dos letras de forma perezosa, sin asignar 702 ni importar string; n<=100 garantiza nombre libre. Mantiene tokens bytes y emite aristas por separado, vaciando conteo textual antes. Conserva entrada dividida y conjunto: O(I) espacio, no constante. O(n) tiempo con nombres acotados y alfabeto fijo; conserva sencilla de cadenas.

Frente a `1571_constructive.py`: tiempo 0.078 s → 0.125 s; memoria 548 KB → 212 KB.

Los distintos C++, Go y Rust ordenan hasta 100 registros de 11 bytes terminados en cero, detectan duplicados adyacentes y eligen centro con 702 entradas de ocupación. Ordenar en O(NL log(N+1)) cambia hash y listas por registros acotados, conservando la construcción mínima. C++/Rust usan I/O del runtime C y Go los descriptores estándar. Se conservan docentes y variantes Java/Python distintas.

Las métricas actuales cumplen para Java optimizado distinto, pero no para Java sencillo. Python sencillo cumple, el PyPy de bytes distinto no cumple tiempo; por debajo de 1024 KB no se compara memoria. C++/Rust de ordenación sin cambios mantienen cobertura exacta que cumple. Go de ordenación tiene aprobación cualitativa ligada a fuente, sin puesto numérico elegible. Se conservan los sencillos, se quitan estrellas docentes Java/Python y se mantienen las marcas de tiempo PyPy y clasificación pendiente Go.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Comparación histórica del corte guardado el 18 de noviembre de 2026: Java optimizado anterior tenía puestos 1/18 en tiempo y 4/18 en memoria; PyPy optimizado, 18/18 y 1/18. La admisión actual usa la política común anterior y evidencia por fuente, incluidas revisiones de comentarios pendientes.

Pendiente Accepted exacto: los cinco `1571_constructive` sencillos y `1571_constructive_optimized.java` corrigen solo comentarios. Una conversación privada puede usar intérprete directo; un centro no hablado es una construcción óptima suficiente, no necesaria. No cambian sentencias. Los seis pares e IDs siguen ligados a bytes Accepted anteriores; las revisiones necesitan recibos nuevos, incluidos Python sencillo y Java optimizado que cumplen. No se trasladan métricas entre archivos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1571_constructive.cpp](1571_constructive.cpp) | G++ 13.2 x64 | constructive | O(N log N) | AC | 0.015 s | 420 KB | 11333886 |
| [1571_constructive.go](1571_constructive.go) | Go 1.14 x64 | constructive | O(N) | AC | 0.046 s | 1132 KB | 11333346 |
| [1571_constructive.java](1571_constructive.java) | Java 1.8 | constructive | O(N) | AC | 0.125 s | 1704 KB | 11333888 |
| [1571_constructive.py](1571_constructive.py) | Python 3.12 x64 | constructive | O(N) | AC | 0.078 s | 544 KB | 11333499 |
| [1571_constructive.rs](1571_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.015 s | 444 KB | 11334006 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1571_constructive_sorting.cpp](1571_constructive_sorting.cpp) | G++ 13.2 x64 | constructive, sorting | O(N log N) | AC | 0.015 s | 128 KB | 11315139 |
| [1571_constructive_sorting.go](1571_constructive_sorting.go) \* | Go 1.14 x64 | constructive, sorting | O(N log N) | AC | 0.015 s | 304 KB | 11315142 |
| [1571_constructive_sorting.rs](1571_constructive_sorting.rs) | Rust 1.75 x64 | constructive, sorting | O(N log N) | AC | 0.031 s | 48 KB | 11315152 |
| [1571_constructive_optimized.java](1571_constructive_optimized.java) | Java 1.8 | constructive | O(N) | AC | 0.109 s | 660 KB | 11333890 |
| [1571_constructive_optimized.py](1571_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(n) under bounded names; O(I) space | AC | 0.125 s | 212 KB | 11325488 |

\* Accepted. PyPy optimizado no cumple tiempo; se excluye memoria inferior a 1024 KB. Go optimizado carece de comparación numérica elegible y tiene aprobación cualitativa ligada a fuente sin establecer puesto; conserva su marca pendiente.
