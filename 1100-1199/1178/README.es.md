# 1178. Emparejar ciudades con carreteras rectas que no se crucen

[Timus 1178](https://acm.timus.ru/problem.aspx?space=1&num=1178) · dificultad 151 · geometry

Problema original de Pavel Atnashev, del Tercer Concurso Individual de Programación de la Universidad Estatal de los Urales, Ekaterimburgo, 16 de febrero de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay un número par `N ≤ 10000` de ciudades en puntos enteros con
coordenadas de hasta `10⁹` en valor absoluto, sin tres en una misma
recta. Hay que unirlas por parejas con carreteras rectas, cada ciudad en
exactamente una carretera, sin que dos carreteras se crucen.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas, cada una con las dos coordenadas de una ciudad.

## Salida

Las ciudades se numeran de 1 a N en el orden de entrada: la ciudad i es el i-ésimo par de coordenadas. Se imprimen esos identificadores originales; ordenarlas no cambia su numeración.

`N/2` líneas, cada una con los números de las dos ciudades que une una
carretera.

## Evaluación

Se acepta cualquier plan que empareje cada ciudad exactamente una vez y en
el que dos carreteras nunca se toquen; el comprobador compara las
carreteras cuyos rangos de `x` se solapan.

El verificador exige exactamente N/2 líneas de carreteras, con dos índices decimales ASCII por línea. Se admiten espacios horizontales y espacio en blanco final; se rechaza unir carreteras en una línea o dividir una carretera entre líneas. Después comprueba la permutación y la ausencia de intersecciones.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
0 5
3 4
5 0
0 -5
-3 -4
-5 0
```

Salida:

```
6 5
4 1
2 3
```

## Solución

Se ordenan las ciudades por `x` y se une la primera con la segunda, la
tercera con la cuarta, y así sucesivamente. Cada carretera queda en su
propia franja vertical entre las `x` de sus extremos, y las franjas de
carreteras distintas se solapan como mucho en una recta de borde. En esa
recta cada carretera solo tiene un extremo, y esos extremos son ciudades
distintas, así que ahí no se tocan. Una carretera puede ser vertical si
sus dos ciudades comparten `x`, pero entonces no hay otra ciudad en esa
recta, pues no hay tres ciudades alineadas. Así que dos carreteras nunca
se tocan. `O(N log N)`.

Detalles a tener en cuenta:

- los empates en `x` no necesitan cuidado especial, aunque las soluciones
  los ordenan por `y` para que la salida sea reproducible;
- las coordenadas llegan a `10⁹` y caben en enteros de 32 bits;
  la solución solo las compara.

Cada plan impreso pasó el comprobador en todas las pruebas, incluidas diez
mil ciudades sobre cónicas con muchos valores de `x` compartidos.

Todas las versiones guardan O(N) coordenadas/índices o claves, más espacio de ordenación. Java/Python/Rust básicos conservan entrada completa O(I); cadenas de salida pueden añadir O(N log(N+1)) caracteres. Java optimizado también conserva texto y puede reservar espacio lineal de ordenación primitiva; tiempo típico O(N log N), peor conservador O(N²). Python guarda una línea, O(N) claves de ancho acotado y espacio lineal de ordenación, emitiendo directamente. Pilas C++/Go logarítmicas. Los anchos acotados dan tiempo en palabras O(N log N), salvo el peor caso Java; E/S física se cuenta aparte.

## Soluciones optimizadas

Java analiza números con un búfer de 4096 bytes y empaqueta x e índice de 14 bits en long. La ordenación primitiva evita índices objeto y comparador; una pasada posterior ordena por y las como máximo dos ciudades con igual x. Python lee una ciudad por línea y empaqueta x e y de 31 bits encima del índice de 14 bits; ordena enteros y emite parejas sin lista de salida. Ambos usan el mismo argumento de parejas adyacentes sin cruces. Java reduce tiempo y memoria; Python empata en tiempo con menos memoria. El parser Rust duplicado y más lento se preserva en privado, quedando su base legible admisible.

## Notas por lenguaje

La admisión sigue los [criterios compartidos](../../RATING_CRITERIA.md), con parejas de medidas de cada fuente y entorno. Para un candidato estrictamente por debajo de 1024 KB se compara solo tiempo. Las bases se conservan por corrección y legibilidad; una base admisible cubre su familia sin duplicado. Distintos entornos y un solo tic no demuestran una aceleración algorítmica causal.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1178_geometry.cpp](1178_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 388 KB | 11283266 |
| [1178_geometry.go](1178_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1676 KB | 11283270 |
| [1178_geometry.java](1178_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.140 s | 6872 KB | 11283277 |
| [1178_geometry.py](1178_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 3276 KB | 11283275 |
| [1178_geometry.rs](1178_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.015 s | 764 KB | 11283279 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1178_geometry_optimized.java](1178_geometry_optimized.java) | Java 1.8 | geometry | O(N log N) typical; O(N²) worst-case sort | AC | 0.093 s | 1020 KB | 11305836 |
| [1178_geometry_optimized.py](1178_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 1104 KB | 11305838 |
