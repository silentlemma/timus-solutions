# 2069. La mejor ruta con a lo sumo dos giros

[Timus 2069](https://acm.timus.ru/problem.aspx?space=1&num=2069) · dificultad 226 · greedy

Problema original de Oleg Merkurev, preparado por Alexander Borzunov, del Concurso Regional de Programación por Equipos de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una ciudad es una cuadrícula de n calles verticales y m horizontales, y
cada calle tiene su propia popularidad. Una ruta va por las calles desde
la esquina superior izquierda hasta la inferior derecha, y su genialidad
es la menor popularidad entre las calles en las que recorre una
distancia no nula. Hallar la mayor genialidad posible. Los límites son
1 segundo y 64 MB.

## Entrada

La primera línea contiene los enteros n y m (2 ≤ n, m ≤ 10⁵). Las siguientes n líneas dan la popularidad de las calles verticales de izquierda a derecha y las m siguientes la de las horizontales de arriba abajo. Cada valor es un entero de 1 a 10⁹ en su propia línea.

## Salida

La mayor genialidad.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 3
4
2
8
3
11
2
```

Salida:

```
4
```

### Ejemplo 2

Entrada:

```
4 4
7
19
6
13
17
4
5
16
```

Salida:

```
16
```

## Solución

Sean v₁ … vₙ las calles verticales y h₁ … hₘ las horizontales; la ruta
empieza donde se cruzan v₁ y h₁ y termina donde se cruzan vₙ y hₘ. Su
primer paso va por v₁ o por h₁, y el último por vₙ o por hₘ, así que hay
cuatro casos.

- Empieza en v₁ y termina en hₘ. La genialidad es como mucho
  min(v₁, hₘ), y bajar por v₁ y luego ir a la derecha por hₘ la alcanza.
- Empieza en h₁ y termina en vₙ: como mucho min(h₁, vₙ), que se alcanza
  yendo a la derecha y luego hacia abajo.
- Empieza en h₁ y termina en hₘ. Para cambiar de fila la ruta debe
  recorrer alguna calle vertical, así que la genialidad es como mucho
  min(h₁, max v, hₘ). Ir a la derecha por h₁ hasta la mejor calle
  vertical, bajar por ella e ir a la derecha por hₘ da al menos ese valor.
- Empieza en v₁ y termina en vₙ: de forma simétrica min(v₁, max h, vₙ).

Cada ruta está acotada por uno de los cuatro valores. A su vez, cada construcción consigue al menos su valor. Si la mejor calle intermedia está en el borde, se omite el tramo de longitud cero. Puede cambiar la categoría del primer o último tramo, sin reducir la garantía. Por tanto, el máximo de los cuatro valores es óptimo y se obtiene en O(n+m).

Sean I la longitud del texto de entrada y T la línea más larga. Todas las implementaciones tardan O(I+n+m); los decimales acotados dan el habitual O(n+m). Las bases C++, Go y Java guardan ambos arreglos de calles: espacio auxiliar O(n+m). Las bases Python y Rust conservan además texto o tokens de toda la entrada: espacio O(I+n+m).

En el ejemplo propio 1 las cotas con un giro son min(4,2)=2 y min(3,8)=3. Bajar por v₁=4, ir a la derecha por h₂=11 y bajar por v₃=8 alcanza 4. En el ejemplo propio 2, derecha por h₁=17, abajo por v₂=19 y derecha por h₄=16 alcanza 16.

## Soluciones optimizadas

Para lograr al menos x hace falta una calle de cada orientación con valor al menos x y una calle así en cada esquina del recorrido. Esto basta. Si las calles elegidas en las esquinas son perpendiculares, se cruzan. Si son paralelas, se unen mediante cualquier calle apta de la otra orientación. Se omiten los tramos de longitud cero. La respuesta es el mínimo de los dos máximos por orientación y los dos máximos de las esquinas. Solo se conservan el primer valor, el último y el máximo de cada orientación.

## Notas por lenguaje

Las versiones en flujo de C++, Go, Java y Rust usan búferes fijos y O(1) de espacio auxiliar. Python lee una calle por línea y usa O(T) de espacio. Calcula el máximo de las líneas interiores con islice y map. Si no hay ninguna, se toma cero porque las popularidades son positivas. Todas las versiones en flujo reducen la memoria registrada.

Rust conserva los números incompletos entre bloques de 32 KiB y trata el fin de archivo como separador del último valor. Su tiempo registrado iguala al básico. Las otras cuatro implementaciones en flujo registraron tiempos menores. Son mediciones individuales.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2069_greedy.cpp](2069_greedy.cpp) | G++ 13.2 x64 | greedy | O(I+n+m) time; O(n+m) space | AC | 0.156 s | 964 KB | 11309218 |
| [2069_greedy.go](2069_greedy.go) | Go 1.14 x64 | greedy | O(I+n+m) time; O(n+m) space | AC | 0.062 s | 5704 KB | 11294438 |
| [2069_greedy.java](2069_greedy.java) | Java 1.8 | greedy | O(I+n+m) time; O(n+m) space | AC | 0.140 s | 1260 KB | 11309219 |
| [2069_greedy.py](2069_greedy.py) | Python 3.12 x64 | greedy | O(I+n+m) time; O(I+n+m) space | AC | 0.125 s | 21628 KB | 11309220 |
| [2069_greedy.rs](2069_greedy.rs) | Rust 1.75 x64 | greedy | O(I+n+m) time; O(I+n+m) space | AC | 0.015 s | 6308 KB | 11309221 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2069_greedy_optimized.cpp](2069_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(I+n+m) time; O(1) space | AC | 0.015 s | 84 KB | 11308572 |
| [2069_greedy_optimized.go](2069_greedy_optimized.go) | Go 1.14 x64 | greedy | O(I+n+m) time; O(1) space | AC | 0.031 s | 1020 KB | 11308575 |
| [2069_greedy_optimized.java](2069_greedy_optimized.java) | Java 1.8 | greedy | O(I+n+m) time; O(1) space | AC | 0.109 s | 404 KB | 11308581 |
| [2069_greedy_optimized.py](2069_greedy_optimized.py) | Python 3.12 x64 | greedy | O(I+n+m) time; O(T) space | AC | 0.093 s | 452 KB | 11341724 |
| [2069_greedy_optimized.rs](2069_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(I+n+m) time; O(1) space | AC | 0.015 s | 232 KB | 11341856 |
