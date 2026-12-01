# 1826. Campo de minas

[Timus 1826](https://acm.timus.ru/problem.aspx?space=1&num=1826) · dificultad 309 · greedy

Problema original de Dmitry Teryaev, del XII Concurso Individual Abierto de la Universidad Estatal de los Urales, 19 de marzo de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un grupo de n personas cruza un campo de minas con un único detector:
dos cruzan juntas, luego una vuelve con el detector, y así
sucesivamente. Cada una tarda su propio tiempo, y una pareja avanza al
ritmo de la más lenta. Hallar el menor tiempo total para que crucen
todas.

Tiempo límite: 0.5 segundos. Memoria límite: 64 MB.

## Entrada

n (2 ≤ n ≤ 100), luego n tiempos de cruce, enteros positivos de hasta
600.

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
el tiempo de la más lenta. Un argumento de intercambio muestra que
algún plan óptimo siempre pasa así a las dos más lentas.
El algoritmo tarda `O(n log n)`, pero la implementación en Python tarda
`O(n^2)` porque cada corte `times[:-2]` copia la lista restante.
El espacio máximo es `O(n)` en las cinco implementaciones.

En el ejemplo propio, los tiempos ordenados son 1,2,4,7,9. Emparejar 7 y 9 cuesta 1+2·2+9=14, frente a 2·1+7+9=18 escoltándolos por separado. Los tres restantes tardan 1+2+4=7: total 21.

Trampas:

- escoltar siempre con el más rápido no es óptimo: 2,3,11,20 tarda 38 así, frente al óptimo 31;
- emparejar siempre a las lentas tampoco lo es cuando la segunda más
  rápida es lenta;
- la elección se hace de nuevo en cada ronda;
- los cortes de listas de Python copian elementos: en el test 07, con
  n = 100, se copian 98 + 96 + … + 2 = 2450 elementos, así que la
  ordenación no domina su tiempo de ejecución.

La validación actual compara el programa Python real con Dijkstra exacto del grafo de estados para los 325 grupos no decrecientes de 2–7 tiempos de 1–4, más 200 grupos aleatorios con semilla fija. El estado guarda quién cruzó y dónde está el detector; avanzan dos cualesquiera y retorna uno. Los casos grandes se comprueban además enumerando cuántos grupos lentos se emparejan: es una comprobación algebraica, no una búsqueda completa para 100 personas.

## Soluciones optimizadas

`1826_greedy_optimized.java`. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a `1826_greedy.java`: tiempo 0.109 s → 0.078 s; memoria 1764 KB → 516 KB.

Go y Rust ordenan los tiempos en vectores fijos y trasladan a los dos soldados más lentos en cada paso. Con tiempos mínimos a, b y máximos restantes y, z, suman z + min(2a+y, a+2b). Terminan con b para dos soldados o a+b+c para tres. Ambas versiones guardan los tiempos en 16 bits. Go usa heapsort in situ y Rust acumula el total en 32 bits. Ambas usan búferes fijos de bytes para la entrada y la salida decimal. Go accede directamente a los descriptores de entrada y salida estándar y Rust usa la biblioteca de ejecución de C.

C++ y Python didácticos ya cubren sus familias sin copias idénticas. Java didáctico se conserva por claridad pero falla en memoria; Java compacto cubre la familia. Las alternativas históricas compactas Go/Rust permanecen junto a las sencillas. No se marcan fuentes sencillas como objetivos de optimización.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior, solo tiempo por debajo de 1024 KB. Con 1–10 envíos ajenos del compilador exacto, la referencia primera/segunda/tercera prescrita sustituye los puestos; el tiempo permite el mayor margen entre 15% y un tick mostrado. La memoria, cuando cuenta, solo admite 15%. Se excluyen tiempos ajenos inferiores a 0.015 s antes de elegir muestra; los propios menores se elevan al límite. Exigir primer puesto a todas las familias y admitir por mejora independiente del 30% son reglas obsoletas.

La muestra C++ guardada tiene 41 rivales actuales elegibles; tiempo didáctico 1/42 y 176 KB implican solo tiempo. Java tiene 27 rivales actuales: tiempo didáctico 10/28 pasa los diez primeros, pero memoria 20/28 con 1764 KB falla. Java compacto tiene tiempo 1/28 y 516 KB, y pasa solo por tiempo (memoria mostrada 5/28).

Python tiene nueve rivales exactos CPython 3.12. La tercera referencia 10693329 mide 0.078 s/540 KB; límite temporal max(0.08970,0.093)=0.093 s. CPython didáctico 0.078 s/400 KB pasa por la regla de muestra pequeña, no por ambas clasificaciones ordinarias. Se conservan sus cortes O(n²) por simplicidad con n≤100.

Go no tiene rivales actuales y recurre a dos Go 1.3: tiempo didáctico 1/3, memoria 2/3 y 1096 KB pasan ambas métricas; el compacto, tiempo 1/3 y 284 KB, solo necesita tiempo. Rust recurre a un rival Rust 1.58: ambas versiones tienen tiempo 1/2 y menos de 1024 KB. Las muestras de respaldo pequeñas no activan la regla del compilador exacto.

Los Go elegidos empatan en 0.031 s y memoria 1096→284 KB. Rust cambia de 0.015 s/236 KB a 0.031 s/52 KB: menos memoria y tiempo mostrado peor. No prueba que toda alternativa acelere. Java ejecuta la ruta directa de enteros con búfer de 1024 bytes; no llama a los auxiliares de cadenas, decimales o anticipación. En formato ordinario acotado I=O(n); Python y Rust didáctico retienen además O(I) de entrada, Go/Rust compactos usan arreglos fijos de 100 y búferes. No se cambiaron vínculos Accepted ni mediciones tabuladas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1826_greedy.cpp](1826_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log n) | AC | 0.015 s | 176 KB | 11325582 |
| [1826_greedy.go](1826_greedy.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.031 s | 1096 KB | 11290377 |
| [1826_greedy.java](1826_greedy.java) | Java 1.8 | greedy | O(n log n) | AC | 0.109 s | 1764 KB | 11290382 |
| [1826_greedy.py](1826_greedy.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.078 s | 400 KB | 11325595 |
| [1826_greedy.rs](1826_greedy.rs) | Rust 1.75 x64 | greedy | O(n log n) | AC | 0.015 s | 236 KB | 11325608 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1826_greedy_optimized.go](1826_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.031 s | 284 KB | 11311235 |
| [1826_greedy_optimized.rs](1826_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n log n) | AC | 0.031 s | 52 KB | 11311229 |
| [1826_greedy_optimized.java](1826_greedy_optimized.java) | Java 1.8 | greedy | O(n log n) | AC | 0.078 s | 516 KB | 11324789 |
