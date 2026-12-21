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

La pila sigue cancelando la misma letra en mayúscula y minúscula. Se separan letras e índices de 16 bits, suficientes para 5000 pares. C++ lee letra a letra. Go reutiliza el prefijo leído como pila de letras. Una inserción llega como máximo a la posición actual y deja intactos los bytes pendientes.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — mismo tiempo, menos memoria.
- **Go** — mismo tiempo, menos memoria.

## Notas por lenguaje

Ambas disposiciones reducen el espacio por entrada y mantienen tiempo y espacio O(n). Java, Python y Rust usan las versiones básicas.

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
