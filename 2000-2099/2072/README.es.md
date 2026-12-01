# 2072. Regar por humedad, terminando cada grupo en un extremo

[Timus 2072](https://acm.timus.ru/problem.aspx?space=1&num=2072) · dificultad 206 · sorting, dp

Problema original de Ilya Kuchumov, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n flores están en fila, a un paso unas de otras, cada una con su
humedad. Un jardinero empieza junto a la flor de más a la izquierda y
debe regarlas todas en orden de humedad no decreciente; las flores de
igual humedad pueden ir en cualquier orden. Regar una flor y dar un
paso hasta una vecina cuestan un minuto cada uno. Hallar el menor tiempo
total. Los límites son 2 segundos y 64 MB.

## Entrada

n, 1 ≤ n ≤ 10⁵, y después las n humedades de izquierda a derecha, cada
una de 1 a 10⁹.

## Salida

El menor tiempo total en minutos.

## Evaluación

El comparador local exact aplica rstrip() a las salidas completas real y esperada y luego compara exactamente. Los espacios y saltos iniciales o internos siguen siendo significativos; no analiza enteros ni normaliza ceros iniciales.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
4 1 3 1 5 3 2
```

Salida:

```
23
```

## Solución

Regar siempre cuesta n minutos, así que solo importa caminar. Se ordenan
las flores por humedad y se dividen en grupos de igual humedad; los
grupos se hacen uno tras otro. Dentro de un grupo el jardinero debe
pasar por cada flor entre su posición más a la izquierda l y la más a la
derecha r, así que el camino cubre todo el segmento [l; r], y lo mejor
es ir a un extremo y barrer hasta el otro. Termina en l o en r, y nada
más del pasado importa para el grupo siguiente.

Por eso se guardan dos valores por grupo: el menor tiempo para
terminarlo en l y en r. Desde la posición p, terminar en l cuesta
|p − r| + (r − l) (primero se va a r), y terminar en r cuesta
|p − l| + (r − l). Cada uno se minimiza sobre los dos extremos posibles
del grupo anterior; antes del primer grupo el jardinero está en la
posición 1. La respuesta es el menor valor final más n. Domina la
ordenación: O(n log n).

Las siete implementaciones guardan O(n) flores, índices o claves. Los cuatro escalares DP usan O(1), pero el programa completo NO tiene espacio constante. Sean I longitud del texto y T línea más larga. Python y Rust base retienen entrada: espacio auxiliar O(n+I). Python optimizado retiene línea actual y sus tokens al construir claves, pico O(n+T), aunque borrar el generador los libera antes de ordenar. Las demás usan O(n) almacenamiento incluyendo ordenación. Tiempo con análisis O(I+n log n), con la salvedad Java de abajo.

En el ejemplo propio los grupos son{2,4},{7},{3,6},{1},{5}. Regar posiciones 2,4,7,6,3,1,5 desde 1 camina 1+2+3+1+3+2+4=16 pasos. Añadir 7 riegos da 23 minutos; la DP de extremos verifica optimalidad.

## Soluciones optimizadas

Se conserva la DP de dos extremos tras ordenar por humedad y posición. Las cotas permiten empaquetar ambos campos en una clave entera cuyo orden coincide exactamente con el lexicográfico, recuperando la posición sin colisiones. Las claves primitivas sustituyen tuplas y comparadores de objetos; no cambian transiciones ni grupos de humedad igual.

- `2072_sorting_dp_optimized.cpp`: 0.031 s / 924 KB; base `2072_sorting_dp.cpp`: 0.093 s / 956 KB; cambio respecto a la base: tiempo -66.7%, memoria -3.3%.
- `2072_sorting_dp_optimized.py`: 0.328 s / 12940 KB; base `2072_sorting_dp.py`: 0.343 s / 21636 KB; cambio respecto a la base: tiempo -4.4%, memoria -40.2%.

## Notas por lenguaje

Java ya empaqueta humedad y posición en long con 20 bits bajos; C++ y Python optimizados usan 17. Posiciones 0..n-1 caben en 17 bits y humedad hasta 10^9, por lo que las claves caben en 47 bits o 50 para Java, dentro de 64 bits. El orden numérico coincide exactamente con (humedad, posición). Python sustituye claves tupla por enteros; el generador por líneas no implica espacio constante. Para Java 8 Arrays.sort(long[]), O(n log n) denota rendimiento habitual, sin afirmar garantía universal de peor caso; la [documentación Java 8](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-) describe quicksort de doble pivote y su comportamiento en muchos conjuntos. Minutos acumulados requieren 64 bits: n riegos y a lo sumo n trayectos de n-1 pasos dan cota segura n^2<=10^10. Python usa enteros arbitrarios.

Se aplican los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior en todas las métricas requeridas y familias. Bajo 1024 KB solo tiempo; en otro caso ambas. Con 1–10 rivales del compilador exacto se sustituyen puestos por referencia min(3,count), margen 15% y al menos un tick mostrado para tiempo; se toma el mayor límite, no su suma. Se excluyen resultados AJENOS inferiores a 0.015 s antes de contar/elegir compiladores y comparar memoria; solo NUESTRO tiempo se limita inferiormente a 0.015 s. Compiladores actuales primero; sin rivales se registra recurso al mismo lenguaje histórico. Ni primer puesto separado ni mejora 30% son ya admisión.

Los puestos del 1–2 de noviembre de 2026 siguientes son HISTÓRICOS. Las barras separan tiempo/memoria o recuentos de rivales, no puesto y denominador. La cobertura actual usa cohortes completas en caché:

- C++: base didáctica preferida `2072_sorting_dp.cpp`; versión que cubre `2072_sorting_dp_optimized.cpp`; puestos tiempo/memoria 4/2, registros de otros autores 114/114.

- Go: base didáctica preferida `2072_sorting_dp.go`; versión que cubre `2072_sorting_dp.go`; puestos tiempo/memoria 1/1, registros de otros autores 1/1.

- Java: base didáctica preferida `2072_sorting_dp.java`; versión que cubre `2072_sorting_dp.java`; puestos tiempo/memoria 1/1, registros de otros autores 6/6.

- Python/PyPy: base didáctica preferida `2072_sorting_dp.py`; versión que cubre `2072_sorting_dp_optimized.py`; puestos tiempo/memoria 3/1, registros de otros autores 11/11.

- Rust: base didáctica preferida `2072_sorting_dp.rs`; versión que cubre `2072_sorting_dp.rs`; puestos tiempo/memoria 1/1, registros de otros autores 1/1.

C++ optimizado 924 KB cumple tiempo 4/115; base didáctica 956 KB falla tiempo 48/115. DOS rivales exactos Go 1.14 eligen SEGUNDO #10790375 (0.171 s /21520 KB), límites 0.19665 s /24748.00 KB; base 0.078 s /4292 KB exige y cumple AMBAS métricas. Java base 0.140 s /2072 KB cumple AMBAS 1/58. NUEVE rivales exactos CPython 3.12 eligen TERCERO #11124269 (0.343 s /29908 KB), límites 0.39445 s /34394.20 KB: base 0.343 s /21636 KB y optimizado 0.328 s /12940 KB cumplen AMBAS. UN rival exacto Rust 1.75 #11239345 (0.125 s /19588 KB) da límites 0.14375 s /22526.20 KB; base 0.015 s /3420 KB cumple AMBAS. Los puestos ordinarios pequeños no sustituyen referencias exactas obligatorias. Bases suficientes cubren sin copiarse. Se conservan parejas Accepted; un tick Python no aísla la causa de aceleración.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2072_sorting_dp.cpp](2072_sorting_dp.cpp) | G++ 13.2 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.093 s | 956 KB | 11309226 |
| [2072_sorting_dp.go](2072_sorting_dp.go) | Go 1.14 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.078 s | 4292 KB | 11294463 |
| [2072_sorting_dp.java](2072_sorting_dp.java) | Java 1.8 | sorting, dp | O(I+n log n) typical; O(n) space | AC | 0.140 s | 2072 KB | 11309227 |
| [2072_sorting_dp.py](2072_sorting_dp.py) | Python 3.12 x64 | sorting, dp | O(I+n log n) time; O(n+I) space | AC | 0.343 s | 21636 KB | 11309228 |
| [2072_sorting_dp.rs](2072_sorting_dp.rs) | Rust 1.75 x64 | sorting, dp | O(I+n log n) time; O(n+I) space | AC | 0.015 s | 3420 KB | 11309229 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2072_sorting_dp_optimized.cpp](2072_sorting_dp_optimized.cpp) | G++ 13.2 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.031 s | 924 KB | 11308423 |
| [2072_sorting_dp_optimized.py](2072_sorting_dp_optimized.py) | Python 3.12 x64 | sorting, dp | O(I+n log n) time; O(n+T) space | AC | 0.328 s | 12940 KB | 11308422 |
