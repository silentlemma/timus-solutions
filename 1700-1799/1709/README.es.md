# 1709. Pingüino-Avia

[Timus 1709](https://acm.timus.ru/problem.aspx?space=1&num=1709) · dificultad 153 · dsu

Problema original de Alexander Ipatov, del XIII Campeonato de los Urales de Programación Competitiva, 4 de abril de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 1 segundo. Memoria: 64 MB.

Una aerolínea vuela entre algunos pares de n aeropuertos, dados por una
matriz simétrica de 0 y 1. La nueva red debe unir cualquier par de
aeropuertos, quizá con escalas, y usar tan pocos vuelos como cualquier
red conexa. Cancelar un vuelo cuesta d y abrir uno cuesta a. Hallar el
cambio más barato e imprimirlo como matriz con d en un vuelo cancelado,
a en uno nuevo y 0 en el resto.

## Entrada

Primera línea: n (2 ≤ n ≤ 100); segunda: precio d de cancelar y a de añadir (1 ≤ d, a ≤ 10⁶). Siguen n filas de n dígitos sin espacios. Matriz simétrica con diagonal cero:1 indica vuelo no dirigido existente;0, ausente.

## Salida

Imprimir coste mínimo y después n filas de n caracteres. Matriz simétrica: `d` solo cancela un vuelo existente, `a` solo añade uno ausente, `0` deja igual, incluida la diagonal. Cada par no ordenado se paga una vez aunque aparezca dos veces. La red final debe ser un árbol generador. Se acepta cualquier plan de coste mínimo.

## Evaluación

El manifiesto usa `judging: checker`: exactamente n+1 tokens, coste entero y n filas compactas. Comprueba longitud, alfabeto, diagonal cero, simetría, legalidad de cambios, pago único por par y grafo final conexo con n−1 aristas. Compara el coste con el primer entero de referencia; no recalcula independientemente el óptimo ni compara la matriz de referencia. Pruebas locales separadas enumeran todos los árboles etiquetados pequeños y recorren grafos mayores, aceptando planes óptimos distintos. Ejemplo propio; anterior conservado 09.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
5 2
0110
1010
1100
0000
```

Salida:

```
7
000a
00d0
0d00
a000
```

## Solución

Una red conexa con la menor cantidad de vuelos es un árbol generador
con n − 1 vuelos. Si el árbol conserva k de los m vuelos antiguos, el
plan cancela m − k y abre n − 1 − k, así que conservar más es más
barato sean cuales sean d y a. Los vuelos conservados forman un bosque
dentro de la red antigua, así que k es a lo sumo n − c, donde c es su
número de componentes conexas, y un bosque generador lo alcanza.

Así que se construye un bosque generador con unión de conjuntos
disjuntos: un vuelo antiguo entre dos árboles distintos se conserva y
cualquier otro se cancela. Después se unen los c árboles con c − 1
vuelos nuevos desde el aeropuerto 1 hasta un aeropuerto de cada otro
árbol. La suma es d(m − n + c) + a(c − 1).

Trampas:

- la suma llega a 4851 · 10⁶ cuando existen todos los vuelos, lo que
  exige 64 bits (test 04);
- un vuelo nuevo entre dos árboles nunca repite uno antiguo, pues un
  vuelo antiguo ya los habría unido;
- las filas de la matriz se escriben sin espacios.

Escanear e imprimir las matrices requiere Θ(n²) operaciones; hay O(n²) búsquedas y como máximo n−1 uniones exitosas. Todas usan división de caminos por mitades, sin rangos ni tamaños. Cota amortizada general conservadora O(n² log n), sin atribuir la inversa de Ackermann de rangos más compresión. Con F saltos reales de padres, cota directa O(n²+F).

Las versiones sencillas retienen matriz original, plan n×n y O(n) padres: O(n²) espacio auxiliar. C++ cadenas de bytes; Go cadenas/filas de bytes; Java matriz char, entrada completa en StringBuilder/tokenizador y salida StringBuilder; Python n² referencias más tokens y salida unida; Rust entrada completa que respalda filas prestadas, plan de bytes y String de salida. Con longitudes físicas I,B, las de entrada completa usan O(n²+I+B), no solo O(n) del DSU. Formato compacto: I,B=O(n²). C++/Go escriben filas con búfer.

C++ optimizado lee por fila y conserva todo el plan: 100×101=10100 bytes, 100 padres enteros y 101 bytes de fila, más stdio. La inicialización global a cero aporta terminadores para `puts`, incluso n=100. Ahorra segunda matriz y cadenas dinámicas; no elimina el plan. Espacio generalizado O(n²); arreglos fijos constantes respecto al n real dentro del límite 100.

## Soluciones optimizadas

La solución optimizada en C++ lee la matriz fila a fila con `scanf` en
un búfer de 101 bytes y procesa en el acto los vuelos de esa fila, así
que la matriz nunca se guarda; el plan es un arreglo global de 100 filas
de 101 caracteres, ya que n ≤ 100, y se imprime con `puts`. Usa `stdio`
en lugar de `iostream` y `std::string`: {1709_dsu_optimized.cpp}.

### Mejora medida

Son mediciones Accepted emparejadas de fuentes conservadas, no condición general de admisión del 30%. Rige [RATING_CRITERIA.md](../../RATING_CRITERIA.md); se conserva la versión sencilla distinta por claridad aunque la rápida use menos memoria. Igual tiempo mostrado no prueba igual coste computacional. IDs y pares intactos.

- `1709_dsu_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +71.30%; base: `1709_dsu.cpp`.

## Notas por lenguaje

Las cinco familias cumplen con tablas guardadas y fuentes verificadas; una base apta no necesita copia. Ambas C++ y Java bajo 1024 KB solo tiempo, puestos 1/148 y 1/71. Go 1188 KB compara ambas métricas: 2 rivales exactos, segundo #9461419 (0.671 s /9108 KB), límites 0.77165 s /10474.20 KB; nuestro par 0.031 s /1188 KB cumple. CPython 6 rivales exactos, tercero #11016838 (0.093 s /1280 KB), límite temporal 0.109 s; nuestros 636 KB solo tiempo, 0.078 s cumple. Rust 1 rival exacto #11235639 (0.031 s /356 KB), límite 0.046 s; 0.015 s /288 KB cumple solo tiempo. La comparación pequeña reemplaza puestos. Se conservan ambas C++; un archivo basta en cada otro lenguaje.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1709_dsu.cpp](1709_dsu.cpp) | G++ 13.2 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.015 s | 460 KB | 11304077 |
| [1709_dsu.go](1709_dsu.go) | Go 1.14 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.031 s | 1188 KB | 11289190 |
| [1709_dsu.java](1709_dsu.java) | Java 1.8 | dsu | O(n² log n) time; O(n²) space | AC | 0.093 s | 796 KB | 11289192 |
| [1709_dsu.py](1709_dsu.py) | Python 3.12 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.078 s | 636 KB | 11304078 |
| [1709_dsu.rs](1709_dsu.rs) | Rust 1.75 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.015 s | 288 KB | 11289193 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1709_dsu_optimized.cpp](1709_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.015 s | 132 KB | 11305852 |
