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

La primera línea contiene el entero n (1 ≤ n ≤ 10⁵). La segunda contiene n enteros de 1 a 10⁹ separados por espacios, los niveles de humedad de izquierda a derecha.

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

Las siete implementaciones guardan O(n) flores, índices o claves. Los cuatro escalares DP usan O(1), pero el programa completo NO tiene espacio constante. Sean I longitud del texto y T línea más larga. Python y Rust base retienen entrada: espacio auxiliar O(n+I). Python optimizado conserva los tokens de la segunda línea al construir las claves, con espacio máximo O(n+T). Los tokens se liberan antes de ordenar. Las demás usan O(n) almacenamiento incluyendo ordenación. Tiempo con análisis O(I+n log n), con la salvedad Java de abajo.

En el ejemplo propio los grupos son{2,4},{7},{3,6},{1},{5}. Regar posiciones 2,4,7,6,3,1,5 desde 1 camina 1+2+3+1+3+2+4=16 pasos. Añadir 7 riegos da 23 minutos; la DP de extremos verifica optimalidad.

## Soluciones optimizadas

Las variantes en C++ y Python empaquetan humedad y posición desde cero en un entero. Como n≤100000, bastan 17 bits bajos para la posición y 30 para la humedad, 47 en total. Al ordenar las claves, cada grupo de igual humedad queda ordenado por posición y se obtienen sus extremos. La transición no cambia. Ambas variantes redujeron tiempo y memoria.

C++ también sustituye la lectura formateada por un analizador decimal que lee bloques de 4096 bytes con fread.

Python lee los valores de la segunda línea. Activar los 17 bits inferiores de la primera clave de un grupo da su límite superior inclusivo. Si hay una sola flor, el destino es único. Si el grupo anterior también era unitario basta una distancia. En otro caso se toma la llegada más barata desde los dos extremos anteriores.

## Notas por lenguaje

Java reserva los 20 bits bajos para la posición y ordena un arreglo de long. En Java 8 el tiempo de ordenación típico es O(n log n). Se usan totales de 64 bits porque n riegos y a lo sumo n desplazamientos de hasta n−1 pasos dan una cota de n² minutos, hasta 10¹⁰. Los enteros de Python crecen según se necesite.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2072_sorting_dp.cpp](2072_sorting_dp.cpp) | G++ 13.2 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.078 s | 960 KB | 11341886 |
| [2072_sorting_dp.go](2072_sorting_dp.go) | Go 1.14 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.046 s | 4224 KB | 11341890 |
| [2072_sorting_dp.java](2072_sorting_dp.java) | Java 1.8 | sorting, dp | O(I+n log n) typical; O(n) space | AC | 0.14 s | 2132 KB | 11341893 |
| [2072_sorting_dp.py](2072_sorting_dp.py) | Python 3.12 x64 | sorting, dp | O(I+n log n) time; O(n+I) space | AC | 0.281 s | 21644 KB | 11341897 |
| [2072_sorting_dp.rs](2072_sorting_dp.rs) | Rust 1.75 x64 | sorting, dp | O(I+n log n) time; O(n+I) space | AC | 0.031 s | 3428 KB | 11341896 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2072_sorting_dp_optimized.cpp](2072_sorting_dp_optimized.cpp) | G++ 13.2 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.015 s | 928 KB | 11341899 |
| [2072_sorting_dp_optimized.py](2072_sorting_dp_optimized.py) | Python 3.12 x64 | sorting, dp | O(I+n log n) time; O(n+T) space | AC | 0.218 s | 10928 KB | 11341853 |
