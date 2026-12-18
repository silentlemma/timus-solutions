# 2019. Emparejar Tipos sin Cruces

[Timus 2019](https://acm.timus.ru/problem.aspx?space=1&num=2019) · dificultad 297 · greedy

Problema original de Denis Dublennykh, preparado por Oleg Merkurev, de la subregión oriental del NEERC 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `2n` extremos distintos ordenados en una semicircunferencia, representados
por letras latinas: exactamente `n` mayúsculas y `n` minúsculas. Empareje cada
mayúscula con una minúscula de la misma letra, usando cada extremo una vez.
Los segmentos rectos no deben cruzarse. Encuentre cualquier emparejamiento
válido o indique que es imposible.

Se cumple `1 ≤ n ≤ 5 000`; los 26 tipos pueden repetirse. Las mayúsculas y
las minúsculas se numeran **por separado** de 1 a `n`, en orden de aparición.
Límites: 1 segundo y 64 MB.

## Entrada

La primera línea contiene `n`. La segunda contiene la palabra de exactamente
`2n` letras latinas mayúsculas y minúsculas.

## Salida

Si existe solución, imprima los `n` índices distintos de las minúsculas
emparejadas, en orden de las mayúsculas. Se permite cualquier solución.
En caso contrario, imprima exactamente `Impossible`.

## Evaluación

Un comprobador verifica que las parejas unen letras del mismo tipo, usan
cada extremo una vez y no se cruzan; `Impossible` solo se acepta si no
existe emparejamiento. Se acepta cualquier emparejamiento válido.

## Ejemplos

```
3
cCBaAb
```

```
1 3 2
```

```
2
abAB
```

```
Impossible
```

```
1
Cd
```

```
Impossible
```

## Solución

Dos cuerdas de una semicircunferencia se cruzan exactamente cuando sus
extremos se alternan. Las parejas anidadas o separadas son seguras. Todo
emparejamiento completo sin cruces contiene una pareja interior cuyos
extremos son adyacentes entre los restantes. Eliminando esas parejas se
vacía la palabra. Recíprocamente, cancelar letras iguales de caso opuesto
adyacentes construye una solución sin cruces: su interior ya quedó emparejado.

Recorra de izquierda a derecha con una pila de extremos pendientes. Asigne
a cada extremo el siguiente índice de su propio caso. Si la letra actual
y la cima tienen el mismo tipo y caso opuesto, retire la cima y registre
la pareja; si no, apile el extremo actual. Ambos órdenes de casos sirven.
Guarde siempre el índice minúsculo en la posición de respuesta de la
mayúscula, independientemente del orden de llegada. Una pila final no vacía
significa `Impossible`.

La cancelación voraz no puede perder una solución. Dos eliminaciones
adyacentes posibles son disjuntas, por lo que conmutan, o se solapan en
`xXx` o `XxX`, donde ambas dejan la misma letra. Cada eliminación acorta la
palabra. Por inducción sobre su longitud, todas las secuencias completas de
cancelaciones tienen el mismo resultado irreducible: tras primeras elecciones
distintas, los resultados ya coinciden o coinciden al eliminar la otra pareja;
los términos más cortos cumplen la hipótesis inductiva.

La pila conserva una forma irreducible del prefijo procesado. Un símbolo
nuevo cancela la cima o mantiene el prefijo irreducible. Por tanto calcula
ese resultado común. Si existe un emparejamiento completo sin cruces, sus
parejas interiores dan una reducción a vacío y la pila también se vacía.
Un residuo no vacío demuestra imposibilidad. Si se vacía, las parejas
registradas son anidadas o separadas, compatibles por tipo y cubren todos
los extremos una vez, lo que demuestra corrección.

En cCBaAb se empareja cC, después aA y Bb. Las mayúsculas C,B,A tienen IDs 1,2,3 y las minúsculas c,a,b también: los destinos son 1,3,2, con una pareja separada y dos anidadas. En abAB las únicas cuerdas compatibles alternan extremos y se cruzan. En Cd los dos tipos difieren.

Cada extremo se apila como máximo una vez y se retira como máximo una vez.
Tiempo `O(n)` y espacio `O(n)`, con hasta `2n ≤ 10 000` extremos en la pila.

Trampas:

- Numerar mayúsculas y minúsculas por separado, sin usar posiciones de
  la palabra.
- Cancelar solo letras del mismo tipo y caso opuesto.
- Permitir que la minúscula aparezca antes de su pareja mayúscula.
- No confundir equilibrio por tipos con existencia de una solución sin cruces.
- Emitir las parejas en orden de mayúsculas y escribir exactamente `Impossible`.

## Soluciones optimizadas

`2019_greedy_optimized.java`. Conserva cancelación adyacente de la misma letra en casos opuestos para emparejar sin cruces. Cada pendiente se empaqueta en int: índice independiente de su rol arriba y ASCII en7 bits bajos. XOR32 detecta la pareja; al extraer registra el índice minúsculo del correspondiente mayúsculo. Lee exactamente2n letras en flujo, sin String original ni pilas separadas ni constructor de salida. n<=5000 cabe en int. Tiempo O(n), espacio O(n) para pila y respuesta. Pila no vacía significa Impossible; vacía produce biyección compatible.

Frente a `2019_greedy.java`: tiempo 0.109 s → 0.125 s; memoria 876 KB → 608 KB.

C++ y Go usan la misma regla de cancelación con pila, con vectores separados para letras e índices de 16 bits. C++ lee letra por letra. Go reutiliza la parte ya procesada del búfer de entrada como pila de letras. Una inserción no escribe más allá de la posición actual, de modo que las letras aún sin leer quedan intactas.

Parejas Accepted identificadas: C++ base #11292657, 0.015 s / 468 KB, frente a optimizado #11310619, 0.015 s / 148 KB: 320 KB menos (68.4%). Go base #11292663, 0.031 s / 1412 KB, frente a optimizado #11310515, 0.031 s / 960 KB: 452 KB menos (32.0%). Los tiempos mostrados coinciden en cada pareja; no prueban aceleración repetible ni otro algoritmo asintótico. Ambos conservan O(n) tiempo y espacio. C++ cambia estructuras dinámicas y palabra completa por arreglos fijos de letras/uint16 y E/S C. Go retiene el búfer Scanner, reutiliza el prefijo procesado y reduce los IDs; debe mantener el invariante de alias indicado arriba. Gestionar explícitamente búferes e índices es el coste de la representación menor. Se conservan las bases.

Las bases aceptadas [2019_greedy.java](2019_greedy.java), [2019_greedy.py](2019_greedy.py) y [2019_greedy.rs](2019_greedy.rs) cubren sus conjuntos rápidos sin copias mediante sus ramas reales. Java #11325565 (0.109 s / 876 KB) cumple la regla ordinaria temporal con puesto guardado 1/76; memoria bajo 1024 KB exenta y fila sencilla sin objetivo de optimización. Python 3.12 x64 #11292667 (0.109 s / 1200 KB) tiene un rival exacto #10614633 (0.125 s / 3196 KB): comparación obligatoria con límites 0.14375 s y 3675.40 KB, ambas métricas exigidas y cumplidas. Rust 1.75 x64 #11292677 (0.046 s / 396 KB) tiene un rival #11042756 (0.062 s / 736 KB), límite temporal 0.078 s, memoria exenta. Go tiene rival exacto #9095193 (0.031 s / 1960 KB), límites 0.046 s / 2254.00 KB: base1412 KB cumple ambos, optimizado960 KB solo necesita tiempo. Los puestos mostrados no sustituyen comparaciones obligatorias de muestra pequeña.

## Notas por lenguaje

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): normalmente diez primeros o 15% superior, sustituidos por referencia/tick prescritos con 1–10 rivales exactos; nuestra memoria bajo 1024 KB queda exenta. Se excluyen tiempos ajenos inferiores a 0.015 s antes de contar/seleccionar; solo se normalizan nuestros tiempos inferiores. No hay primer puesto separado ni admisión por mejora del 30%. La discusión antigua usaba la instantánea del 18 de noviembre de 2026 sin corte por ID o fecha; se conservan separadas las parejas históricas Accepted identificadas. Las bases retienen sus propios IDs y medidas vinculadas a fuentes.

Java optimizado #11325031 (0.125 s / 608 KB) tiene tiempo guardado 16/76 y memoria 1/76. La memoria queda exenta, pero el tiempo incumple diez primeros y el límite del 15% superior, 12, por lo que conserva su marcador. La base más rápida y apta ya cubre Java. Se conserva la pareja medida 0.109 s / 876 KB → 0.125 s / 608 KB: menos memoria y un tick mostrado más de tiempo, sin afirmar desaceleración causal estable. La base C++ tiempo 1/34 también cumple sin necesitar copia.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2019_greedy.cpp](2019_greedy.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 468 KB | 11292657 |
| [2019_greedy.go](2019_greedy.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.031 s | 1412 KB | 11292663 |
| [2019_greedy.java](2019_greedy.java) | Java 1.8 | greedy | O(n) | AC | 0.109 s | 876 KB | 11325565 |
| [2019_greedy.py](2019_greedy.py) | Python 3.12 x64 | greedy | O(n) | AC | 0.109 s | 1200 KB | 11292667 |
| [2019_greedy.rs](2019_greedy.rs) | Rust 1.75 x64 | greedy | O(n) | AC | 0.046 s | 396 KB | 11292677 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2019_greedy_optimized.cpp](2019_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 148 KB | 11310619 |
| [2019_greedy_optimized.go](2019_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.031 s | 960 KB | 11310515 |
| [2019_greedy_optimized.java](2019_greedy_optimized.java) \* | Java 1.8 | greedy | O(n) | AC | 0.125 s | 608 KB | 11325031 |

\* Accepted; Java optimizado tiene puesto temporal guardado 16/76, fuera de diez primeros y del límite del 15% superior, 12. Su memoria608 KB queda exenta. Esta implementación distinta puede mejorarse; Java sencillo apto cubre el conjunto rápido.
