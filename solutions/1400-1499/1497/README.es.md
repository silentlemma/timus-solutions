# 1497. Cortar un cuadrado

[Timus 1497](https://acm.timus.ru/problem.aspx?space=1&num=1497) · dificultad 304 · implementation

Problema original de Alexander Toropov, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una cuadrícula de N × N (3 ≤ N ≤ 1000) consta de dos piezas rígidas no vacías, negra (1) y blanca (0). Las casillas de cada color están conectadas por lados. Al principio las piezas forman el cuadrado en un plano infinito. ¿Pueden moverse continuamente en ese plano hasta quedar arbitrariamente lejos sin solaparse ni levantarse? Escribir «Yes» o «No».

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N. Cada una de las N siguientes contiene N cifras sin separadores, 0 para blanco y 1 para negro.

## Salida

«Yes» o «No».

## Comprobación

El modo exact normaliza los saltos de línea y quita los espacios en blanco finales. Siguen contando los espacios iniciales e internos, las mayúsculas y cualquier texto adicional.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
1001
1001
1111
1111
```

Salida:

```
Yes
```

### Ejemplo 2

Entrada:

```
6
110011
110011
100001
100001
111111
111111
```

Salida:

```
No
```

## Solución

Alejar una pieza es lo mismo que mover la otra en sentido contrario,
así que solo hay que mover la pieza negra. Puede salir hacia arriba
cuando ninguna columna tiene una casilla blanca encima de una negra, y
lo mismo hacia abajo, la izquierda y la derecha. Un deslizamiento en
diagonal no añade nada: cada arista entre las piezas debe mirar en
contra del movimiento, y entonces los dos deslizamientos por los ejes
que forman la diagonal también están libres. Así que basta comprobar
las cuatro direcciones, con una pasada por la hoja para cada una.
`O(N²)`.

¿Por qué no ayuda girar? Los lados comunes forman un camino o un ciclo. Al quitar las aristas entre colores del grafo de celdas quedan dos componentes conexas. Restaurar cualquier arista las une, por lo que el corte es minimal. En el dual plano forma un solo ciclo simple (alrededor de cada cara el color cambia un número par de veces y cualquier ciclo simple del dual ya separa celdas). Si pasa por la cara exterior, en el papel queda un camino.

Fijemos la pieza blanca. Si la negra puede empezar a moverse de forma continua, tomemos posiciones distintas de la inicial que converjan a ella. Dividimos las dos coordenadas del desplazamiento y el ángulo por la norma de esa terna y extraemos una subsucesión convergente. El movimiento infinitesimal no nulo resultante no puede apuntar hacia el blanco en el interior de ningún lado común, pues habría solapamiento para desplazamientos pequeños. Una traslación deja libre algún eje. En otro caso la velocidad en p es un múltiplo constante no nulo de p − c girado 90° para cierto centro c. Recorramos la frontera con el negro a la izquierda. La condición normal implica que el producto escalar de p − c y la tangente tiene siempre el mismo signo o es cero. Invertimos el recorrido si hace falta para que sea no negativo. Cada paso a la derecha debe empezar en la vertical del centro o a su derecha, y cada paso a la izquierda en esa vertical o a su izquierda. Después de un paso a la derecha el siguiente paso horizontal no puede ir a la izquierda, incluso tras varios pasos verticales, y viceversa. Lo mismo vale en vertical. Por tanto no pueden quedar bloqueadas las cuatro direcciones.

Las versiones sencillas con matriz guardada usan O(N²) tiempo en hasta cuatro recorridos direccionales y O(N²) memoria matricial. C++ guarda celdas; Go y Java todas las filas; Rust conserva el texto completo y O(N) vistas prestadas, sin copiar otra matriz. Python sencillo guarda las filas, crea una lista inversa de referencias y una transpuesta de N cadenas y recorre esas vistas; la transposición también cuesta O(N²) tiempo y memoria. Las tuplas temporales de columnas de `zip` tienen O(N) referencias. Los lectores completos retienen además I bytes; el recorrido usa O(1) salvo los O(N) iteradores y elementos de tupla en Python. Esto difiere de O(N) estado por filas de los archivos optimizados en flujo.

Detalles a tener en cuenta:

- una pieza rodeada por la otra nunca puede salir (prueba 03, gen2);
- un saliente de una casilla sobre una blanca impide bajar. En las pruebas 05, 07 y gen4 están bloqueadas las cuatro direcciones. En la prueba 08 las casillas negras de cada fila forman un sufijo y la pieza aún puede salir hacia la derecha.
- un corte en escalera se separa a lo largo de un eje, aunque sus
  aristas miren en dos sentidos (prueba 04, gen1).

## Soluciones optimizadas

Cada cambio de color entre celdas adyacentes impide una dirección. Se mantienen cuatro indicadores en una pasada. Go compara búferes de filas. C++ usa SSE2 para obtener máscaras de 16 bits y conserva el último bit entre bloques para las pruebas horizontales. Las máscaras de la fila anterior permiten las verticales. El relleno protege la última lectura y una máscara descarta sus bits. Tiempo O(N²) y espacio de filas O(N).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.

## Notas por lenguaje

Python busca 01 y 10 en cada fila y cruza las máscaras con las del color opuesto acumuladas en filas anteriores. Necesita O(N) espacio de fila y bits y O(N²) tiempo. Java y Rust conservan la cuadrícula.

La versión optimizada de Python vacía explícitamente el búfer de salida antes de llamar a `os._exit(0)`. Así se reduce el trabajo al terminar, pero se omiten la limpieza normal y los manejadores de salida. El tiempo refleja todos los cambios juntos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1497_implementation.cpp](1497_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.031 s | 868 KB | 11287233 |
| [1497_implementation.go](1497_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.046 s | 2192 KB | 11287234 |
| [1497_implementation.java](1497_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.109 s | 2952 KB | 11287236 |
| [1497_implementation.py](1497_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.109 s | 4276 KB | 11287235 |
| [1497_implementation.rs](1497_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.031 s | 2116 KB | 11287237 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1497_implementation_optimized.cpp](1497_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N²) | AC | 0.015 s | 92 KB | 11344003 |
| [1497_implementation_optimized.go](1497_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N²) | AC | 0.031 s | 908 KB | 11344062 |
| [1497_bitmask_optimized.py](1497_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(n²) time; O(n) row/bit state | AC | 0.078 s | 792 KB | 11333496 |
