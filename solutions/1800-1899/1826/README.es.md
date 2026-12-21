# 1826. Campo de minas

[Timus 1826](https://acm.timus.ru/problem.aspx?space=1&num=1826) · dificultad 309 · greedy

Problema original de Dmitry Teryaev, del XII Concurso Individual Abierto de la Universidad Estatal de los Urales, 19 de marzo de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada una de n personas tiene un tiempo de viaje. Al principio todas están en A con un solo pase. Dos personas llevan el pase a B en el tiempo de la más lenta. Si aún queda alguien en A, una persona en B debe devolver el pase en su propio tiempo. Hallar el tiempo total mínimo para que todas lleguen a B.

Tiempo límite: 0.5 segundos. Memoria límite: 64 MB.

## Entrada

La primera línea contiene n (2 ≤ n ≤ 100). Cada una de las n siguientes da un tiempo de cruce, un entero positivo de hasta 600.

## Salida

El menor tiempo total.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
4
1
7
2
9
```

Salida:

```
21
```

## Solución

Es el acertijo del puente y la linterna. Se ordenan los tiempos
a ≤ b ≤ … ≤ y ≤ z. Mientras esperan más de tres, se pasa a las dos más
lentas de una de dos maneras, la más barata:

- la más rápida escolta a cada una: z + a + y + a = 2a + y + z;
- cruzan las dos más rápidas, vuelve a, cruzan juntas las dos más
  lentas, vuelve b: b + a + z + b = a + 2b + z.

En ambos casos las dos más rápidas vuelven al inicio y quedan dos
menos. Tres personas tardan a + b + c (a escolta a ambas), dos tardan
el tiempo de la más lenta.

Para probar la optimalidad, ignoremos el orden de las n − 1 parejas de ida. Quien participa en d parejas vuelve d − 1 veces. El coste es la suma de x + 2y sobre las parejas x ≤ y menos la suma de los tiempos individuales. Minimizar sobre las listas de parejas que cubren a todos da una cota inferior, aunque algunas listas no permitan un horario válido.

Conservamos una aparición de cada persona salvo a y b. Sustituimos las demás apariciones de esas personas por a o b sin repetir a nadie dentro de una pareja. El coste no aumenta y debe haber una pareja (a,b), pues n − 2 apariciones no cubren n − 1 parejas. Cuando b escolta a alguien más lento lo sustituimos por a. Frente al plan en que a escolta a todos, cada pareja lenta (x,y) exige una pareja extra (a,b) y ahorra a + x − 2b. Para k parejas disjuntas, los mayores valores posibles de x corresponden a las posiciones 2, 4, …, 2k desde el extremo lento. Se alcanzan emparejando vecinos desde allí. Los ahorros no aumentan, así que tomamos los positivos en orden. Los dos planes anteriores realizan la cota y ambos sirven en caso de empate.

Una ordenación con garantía O(n log n) y un recorrido lineal tardan O(n log n). Ambas versiones Java 8 ordenan un arreglo de primitivos en O(n log n) de media y O(n²) en el peor caso. Python tarda O(n²) por copiar el resto de la lista en cada corte. Los cinco programas básicos usan O(n) de espacio máximo.

En el ejemplo propio, los tiempos ordenados son 1,2,4,7,9. Emparejar 7 y 9 cuesta 1+2·2+9=14, frente a 2·1+7+9=18 escoltándolos por separado. Los tres restantes tardan 1+2+4=7: total 21.

Trampas:

- escoltar siempre con el más rápido no es óptimo: 2,3,11,20 tarda 38 así, frente al óptimo 31;
- emparejar siempre a las lentas tampoco lo es cuando la segunda más
  rápida es lenta;
- la elección se hace de nuevo en cada ronda;
- los cortes de listas de Python copian elementos: en el test 07, con
  n = 100, se copian 98 + 96 + … + 2 = 2450 elementos, así que la
  ordenación no domina su tiempo de ejecución.

La prueba independiente compara el programa Python con Dijkstra exacto en los 325 grupos no decrecientes de 2 a 7 tiempos de 1 a 4 y en 200 grupos aleatorios con semilla 1826. El estado registra quién está en B y dónde se encuentra el pase. También comprueba todos los casos enumerando la cantidad de parejas lentas según la fórmula anterior, sin recorrer el grafo exponencial de los grupos grandes.

## Soluciones optimizadas

Go ordena in situ un arreglo fijo de tiempos de 16 bits mediante heapsort. Con a,b como tiempos más rápidos e y,z como los más lentos restantes, cada paso cuesta z+min(2a+y,a+2b) y elimina a los dos más lentos. Solo cambia la longitud activa. El almacenamiento compacto mantiene el tiempo O(n log n).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Java conserva el paso voraz y cambia Scanner por un lector de bytes con búfer para reducir el coste del análisis. Los demás lenguajes usan los programas básicos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1826_greedy.cpp](1826_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log n) | AC | 0.015 s | 176 KB | 11325582 |
| [1826_greedy.go](1826_greedy.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.031 s | 1096 KB | 11290377 |
| [1826_greedy.java](1826_greedy.java) | Java 1.8 | greedy | O(n log n) avg, O(n²) worst | AC | 0.109 s | 1764 KB | 11290382 |
| [1826_greedy.py](1826_greedy.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.078 s | 400 KB | 11325595 |
| [1826_greedy.rs](1826_greedy.rs) | Rust 1.75 x64 | greedy | O(n log n) | AC | 0.015 s | 236 KB | 11325608 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1826_greedy_optimized.go](1826_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.031 s | 284 KB | 11311235 |
| [1826_greedy_optimized.java](1826_greedy_optimized.java) | Java 1.8 | greedy | O(n log n) avg, O(n²) worst | AC | 0.078 s | 516 KB | 11324789 |
