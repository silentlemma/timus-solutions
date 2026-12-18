# 1650. Días de liderazgo en solitario de cada ciudad

[Timus 1650](https://acm.timus.ru/problem.aspx?space=1&num=1650) · dificultad 174 · segment_tree

Problema original de Pavel Atnashev, del cuarto de final de la subregión oriental del NEERC 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada persona tiene un peso positivo fijo y reside en una ciudad. El peso de cada ciudad es la suma de los pesos de sus residentes. En cada uno de los m días, solo la ciudad que supera estrictamente a todas las demás obtiene un punto. Los traslados del día d cuentan desde la mañana del día d + 1. Enumera por nombre las ciudades que puntúan.

Límite de tiempo: 3 segundos. Límite de memoria: 64 MB.

## Entrada

n (1 ≤ n ≤ 10000) y luego n líneas «nombre ciudad fortuna» (fortunas de
1 a 10¹¹). Después m y k (1 ≤ m ≤ 50000, 0 ≤ k ≤ 50000) y k líneas «día
nombre destino» (1 ≤ día ≤ m − 1) en orden no decreciente de día; varias personas pueden viajar el mismo día,
pero cada persona viaja como máximo una vez al día. Nombres y ciudades tienen hasta 20 letras
latinas, distinguiendo mayúsculas.

## Salida

«ciudad días» para cada ciudad que lideró al menos un día, en el orden
llano de los caracteres (ABC…Zabc…z).

## Evaluación

Las pruebas comparan los elementos en orden, incluidas las mayúsculas y la escritura de los números. Los separadores pueden variar. Un empate en cabeza no da puntos, por lo que la salida puede estar vacía. Una prueba independiente vuelve a sumar las fortunas cada día en los casos fijos y contrasta casos pequeños generados con el árbol de Python. Puntúa antes de aplicar todos los traslados de la tarde. En el ejemplo hay empate el primer día y el último, Alpha gana el día 2 y Beta los días 3 y 4.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
Ada Alpha 10
Ben Beta 10
Cyd Gamma 5
5 3
1 Cyd Alpha
2 Ada Beta
4 Ben Gamma
```

Salida:

```
Alpha 1
Beta 2
```

## Solución

Cada ciudad que aparece recibe un índice y se mantiene un árbol de
segmentos sobre los totales de las ciudades. Cada nodo guarda el mayor
total por debajo, cuántas hojas lo alcanzan y una de ellas, así que la
raíz dice al instante si una ciudad va estrictamente delante y cuál. Un
viaje son dos actualizaciones puntuales: la fortuna sale de una ciudad y
entra en otra.

Sea p el día anterior con viajes, inicialmente 0. Antes del primer viaje del día d, se acreditan al líder único, si existe, los días de p+1 a d, ambos inclusive. Se fija p = d. Los demás viajes del mismo día no suman más puntos. Al final se cuentan igual los días de p+1 a m. Los totales pueden alcanzar 10¹⁵ y caben en 64 bits con signo.

Detalles a tener en cuenta:

- un empate arriba significa que nadie lidera ese día (prueba 03), así
  que la entrada puede no producir salida alguna;
- los viajes del día d aún dejan el día d a la ciudad de antes;
- el orden es por códigos de carácter, así que los nombres con mayúscula
  van antes que todos los de minúscula (prueba 05).

Sean C las ciudades distintas reales, C0 las iniciales e I los bytes de entrada. Los didácticos reúnen viajes y dimensionan el árbol por C. Tiempo esperado con orden de nombres O(I+(n+k)log(C+1)); espacio O(n+k+C) registros más entrada/nombres/salida retenidos. La riqueza total positiva impide que hojas vacías de cero ganen. Sumas≤10^15, índices de ciudad<60000 y días≤50000.

Los árboles en flujo reservan S hojas, la menor potencia de dos≥C0+k. S≤65536, pero puede ser grande aunque viajes repetidos mantengan C pequeño. Construir desde abajo cuesta O(S); cada viaje exige hasta dos cambios O(log(S+1)), incluso con parada temprana. Con orden final: tiempo esperado O(I+n+S+k·log(S+1)+C·log(C+1)), espacio O(n+C+S) registros más nombres/salida. Solo log C ocultaba construcción y altura real. Los mapas tienen cotas esperadas, no garantía del peor caso de hashing.

## Soluciones optimizadas

C++, Go y Java procesan cada viaje al leerlo con un árbol de S hojas. Cada nodo guarda el máximo y el índice del líder único, o −1 en caso de empate. Si los máximos de los hijos coinciden, hay empate. En otro caso se hereda el resultado del hijo mayor, incluido un posible empate interno. Si ambos campos se conservan, los antepasados tampoco cambian.

Python usa un montículo con borrado diferido. La clave −fortuna · 2¹⁶ + ciudad sitúa primero el total más alto. Se descartan raíces caducadas hasta que el total coincida. Una ciudad vacía no puede ganar con riqueza total positiva. Solo se ordenan ciudades con días de liderazgo. Cada ciudad con riqueza positiva tiene una entrada vigente y el mapa de frecuencias cuenta ciudades incluso si un viaje de vuelta repite una clave. Por encima de 3C + 1024 entradas se reconstruye el montículo. Al menos 2C inserciones adicionales desde la construcción anterior pagan el coste lineal. Cada entrada caducada se elimina a lo sumo una vez. Con la ordenación, el tiempo esperado amortizado es O(I + (n+k) log(C+1) + C log(C+1)) y se usan O(n+C+1024) registros más nombres y salida.

## Notas por lenguaje

Rust conserva el árbol fuera de línea y toma los nombres prestados de la entrada. C++ y Java leen bloques ASCII en las versiones en línea. C++ compara nombres completos si hay colisiones. Go lee palabras y guarda líderes y días en vectores de 32 bits. Python lee líneas, usa enteros de precisión arbitraria para claves cuya magnitud puede necesitar 66 bits y completa todas las escrituras directas antes de salir. Los índices caben en 16 bits. Los cinco lenguajes coinciden en el orden ASCII.

Las cuatro alternativas reducen tanto el tiempo como la memoria frente a las versiones originales. El árbol básico de Rust ya cumple el objetivo.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree.cpp](1650_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.125 s | 20700 KB | 11304018 |
| [1650_segment_tree.go](1650_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.171 s | 18416 KB | 11288517 |
| [1650_segment_tree.java](1650_segment_tree.java) | Java 1.8 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.203 s | 27324 KB | 11288519 |
| [1650_segment_tree.py](1650_segment_tree.py) | Python 3.12 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 1.062 s | 27776 KB | 11288518 |
| [1650_segment_tree.rs](1650_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.046 s | 13036 KB | 11304019 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree_optimized.cpp](1650_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.031 s | 8976 KB | 11341416 |
| [1650_segment_tree_optimized.java](1650_segment_tree_optimized.java) | Java 1.8 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.187 s | 14476 KB | 11341419 |
| [1650_greedy_optimized.py](1650_greedy_optimized.py) | Python 3.12 x64 | greedy | Expected/amortized O(I+(n+k)log(C+1)+C log(C+1)); O(n+C+1024) records plus names/output | AC | 0.312 s | 12324 KB | 11341371 |
| [1650_segment_tree_parsing_optimized.go](1650_segment_tree_parsing_optimized.go) | Go 1.14 x64 | segment_tree, parsing | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.093 s | 15588 KB | 11328883 |
