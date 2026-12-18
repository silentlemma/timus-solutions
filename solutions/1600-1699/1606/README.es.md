# 1606. Eslalon

[Timus 1606](https://acm.timus.ru/problem.aspx?space=1&num=1606) · dificultad 713 · greedy

Problema original de Alexander Toropov, preparado por Alexander Ipatov, del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

En una pendiente hay hasta 50000 banderines, todos con x distintas e y
distintas. Petya esquía desde la línea de salida y = 100000 hasta la de
meta y = 0 por una línea quebrada con vértices en banderines, siempre
hacia abajo, y debe cambiar de dirección izquierda/derecha en cada
banderín que toca; también se puede pasar por un banderín en línea
recta sin tocarlo. Hay que tocar tantos banderines como sea posible e
imprimirlos en orden. Vale cualquier lista óptima.

Todas las coordenadas son enteras y cumplen `1 <= x_i, y_i <= 99999`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero n, 1 ≤ n ≤ 50000. Las n líneas siguientes contienen pares enteros (xᵢ,yᵢ), 1 ≤ xᵢ,yᵢ ≤ 99999. Las x son distintas entre sí, al igual que las y. El banderín i es el i-ésimo par de entrada, numerado desde 1; la entrada no tiene que estar ordenada por altura.

## Salida

Imprime el máximo número k de banderines tocados en la primera línea y k IDs originales distintos de 1..n, en orden de contacto, en la segunda. Las alturas decrecen estrictamente y los pasos horizontales alternan dirección. Vale cualquier lista máxima; el camino del ejemplo no es único.

## Comprobación

El verificador local separa por blancos y exige tokens enteros formados solo por cifras. Compara el recuento con el primer entero de la salida de referencia y exige exactamente ese número de IDs distintos en 1..n. Comprueba y estrictamente decreciente y signos alternos de las diferencias consecutivas de x. No exige el camino de referencia y la distribución de blancos no importa. Rechaza IDs repetidos o fuera de rango, tokens faltantes o extra, recuentos incorrectos, pasos ascendentes o falta de giro. El recuento de referencia aporta el óptimo; el verificador no resuelve por sí mismo la optimización.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
4 7
9 3
2 9
5 1
8 8
1 5
```

Salida:

```
5
3 5 6 2 4
```

### Ejemplo 2

Entrada:

```
3
3 3
1 1
2 2
```

Salida:

```
2
1 2
```

## Solución

El esquiador siempre baja, así que los banderines tocados van por y
decreciente. En ese orden, sus coordenadas x deben ir en zigzag: cada
paso va hacia el lado contrario al del paso anterior. A las líneas de
salida y meta se puede llegar en cualquier punto, así que el primer y el
último paso no imponen nada. El problema es la subsecuencia en zigzag
más larga de las coordenadas x.

Se divide la secuencia ordenada en tramos máximos en los que x solo
crece o solo decrece. Tomar el primer banderín, el banderín donde gira
cada tramo y el último da un zigzag con un banderín más que tramos, y
ningún zigzag puede ser más largo, porque cada uno de sus pasos necesita
un tramo propio. Tras ordenar es una sola pasada: `O(n log n)`.

Las pruebas usan un verificador que acepta cualquier lista de la
longitud correcta que baje y gire en cada banderín. La longitud se
contrastó con una búsqueda exhaustiva sobre todos los subconjuntos de
hasta 8 banderines.

Detalles a tener en cuenta:

- la respuesta no es única: en el primer ejemplo el tercer banderín
  puede ser el de x = 4 o el de x = 1, y la salida puede diferir del
  ejemplo;
- un solo banderín es un descenso válido con un toque (prueba 03);
- si x solo crece pendiente abajo, solo se pueden tocar como máximo
  dos banderines (prueba 05).

## Soluciones optimizadas

Sea H=100000 el índice máximo del array de alturas, no la mayor altura presente en la entrada. Cada variante indexada reserva y recorre H+1 casillas incluso con n=1 o alturas pequeñas. Con inicialización y salida, tarda O(n+H) y usa O(n+H) memoria; ordenar tarda O(n log n) y almacena O(n) banderines y camino. A lo sumo n−1 diferencias laterales no nulas permiten como máximo n contactos. Sustituir el extremo por otro más lejano mientras sigue la dirección conserva los giros y al menos las mismas opciones para invertir después; una inversión añade un extremo nuevo. Recorrer alturas decrecientes equivale a ordenar porque las y son distintas.

Se indexan las banderas por altura y se recorre la pista desde la salida hasta la meta. De cada tramo en la misma dirección lateral se conserva solo la bandera del extremo.

**Envíos de las versiones optimizadas en Timus**

`1606_sorting_greedy.cpp` (G++ 13.2 x64) №11321028 · `1606_sorting_greedy.go` (Go 1.14 x64) №11317457 · `1606_sorting_greedy.java` (Java 1.8) №11317468.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322284 · Python 3.12 x64 №11321792 · Rust 1.75 x64 №11321797 · Go 1.14 x64 №11322427 · Java 1.8 №11322428.

## Notas de lenguaje

C++/Go/Rust guardan IDs por altura y en el camino en enteros sin signo de 16 bits; Java usa char de 16 bits sin signo y Python array("H") en las plataformas probadas. Los IDs hasta 50000 caben; las x hasta 99999 necesitan arrays de int de 32 bits separados, u objetos enteros en Python. C++ reserva arrays fijos para el máximo de 50000 banderines; Go/Java/Rust dimensionan coordenadas y camino según n. Estos cambios de representación no alteran el algoritmo voraz. Python lee tokens por líneas y emite bloques de 1024 IDs; C++/Go/Java/Rust usan búferes de E/S acotados. Python/Rust didácticos conservan la entrada completa; el texto de longitud I y la línea actual en Python pueden añadir O(I) espacio máximo aparte de los arrays numéricos.

Según la caché actual, las versiones optimizadas de C++, Java, Python y Rust cumplen; Java/Python/Rust didácticos también cumplen, mientras C++ didáctico conserva una alternativa clara por ordenación. Go carece de rivales válidos incluso tras ampliar a todas las versiones del lenguaje: su clasificación numérica es desconocida, no un incumplimiento medido. Su fuente indexada exacta Accepted tiene aprobación cualitativa separada y ligada a los fuentes frente a C++; no se inventa un puesto. Se aplica la política común: con memoria estrictamente menor que 1024 KB solo cuenta el tiempo (C++604 KB/Rust 596 KB optimizados); las demás filas comparan ambas métricas. Se conservan las variantes didácticas y cada pareja de ID Accepted, tiempo y memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1606_greedy.cpp](1606_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log n) | AC | 0.062 s | 1372 KB | 11322284 |
| [1606_greedy.go](1606_greedy.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.109 s | 7556 KB | 11322427 |
| [1606_greedy.java](1606_greedy.java) | Java 1.8 | greedy | O(n log n) | AC | 0.187 s | 7152 KB | 11322428 |
| [1606_greedy.py](1606_greedy.py) | Python 3.12 x64 | greedy | O(n log n) | AC | 0.187 s | 18324 KB | 11321792 |
| [1606_greedy.rs](1606_greedy.rs) | Rust 1.75 x64 | greedy | O(n log n) | AC | 0.031 s | 5976 KB | 11321797 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1606_sorting_greedy.go](1606_sorting_greedy.go) \* | Go 1.14 x64 | sorting, greedy | O(n + H) | AC | 0.031 s | 1544 KB | 11317457 |
| [1606_sorting_greedy.java](1606_sorting_greedy.java) | Java 1.8 | sorting, greedy | O(n + H) | AC | 0.14 s | 2936 KB | 11317468 |
| [1606_sorting_greedy.cpp](1606_sorting_greedy.cpp) | G++ 13.2 x64 | sorting, greedy | O(n + H) | AC | 0.031 s | 604 KB | 11321028 |
| [1606_sorting_greedy.py](1606_sorting_greedy.py) | Python 3.12 x64 | sorting, greedy | O(n + H) | AC | 0.14 s | 2996 KB | 11322429 |
| [1606_sorting_greedy.rs](1606_sorting_greedy.rs) | Rust 1.75 x64 | sorting, greedy | O(n + H) | AC | 0.046 s | 596 KB | 11322430 |

\* La marca conservada de Go indica clasificación numérica desconocida por falta de rivales válidos, no un incumplimiento medido. La aprobación cualitativa ligada al código es distinta de una clasificación. Ni los datos ausentes ni esa aprobación añaden o quitan automáticamente la marca.
