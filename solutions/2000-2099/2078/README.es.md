# 2078. Cotas del marcador de bolos a partir de los totales por cuadro

[Timus 2078](https://acm.timus.ru/problem.aspx?space=1&num=2078) · dificultad 275 · dp, simulation

Problema original de Alexander Krasnoselskikh, preparado por Oleg Dolgorukov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada bolo derribado vale un punto. En los cuadros 1 a 9 se deben usar dos lanzamientos salvo que el primero derribe los diez bolos. Un pleno los derriba en uno y suma los dos lanzamientos siguientes. Un semipleno los derriba en dos y suma el siguiente lanzamiento. En el décimo cuadro se deben usar ambos lanzamientos y un tercero si los diez bolos iniciales caen en uno o dos. Al caer todos los bolos se reponen los diez si quedan lanzamientos. No se conceden más lanzamientos ni bonificaciones. Dados los totales de los diez cuadros, hallar las puntuaciones mínima y máxima posibles. Límites de 2 segundos y 256 MB.

## Entrada

Una línea contiene diez enteros separados por espacios. Los nueve primeros totales van de 0 a 10 y el último de 0 a 30.

## Salida

El menor y el mayor marcador.

## Evaluación

El comparador local exact aplica rstrip() a las salidas COMPLETAS real y esperada y luego compara exactamente. No separa enteros en tokens: espacios iniciales, espacios internos extra, tabuladores o salto entre respuestas siguen siendo significativos. Escribir mínimo, un espacio y máximo.

## Ejemplos

### Ejemplo 1

Entrada:

```
0 0 0 0 0 0 0 0 10 17
```

Salida:

```
27 44
```

### Ejemplo 2

Entrada:

```
0 0 0 0 0 0 0 10 10 25
```

Salida:

```
55 85
```

## Solución

Los bolos en sí suman lo mismo con cualquier reparto de los cuadros en
lanzamientos; solo cambian los bonos, y estos miran a lo sumo dos
lanzamientos adelante. Así que una DP recorre los cuadros del último al
primero y guarda, para cada par (x, y) de los dos primeros lanzamientos
desde el cuadro actual, el menor y el mayor marcador de los cuadros de
ahí al final.

Para el último cuadro se prueban todas las secuencias válidas con el
total correcto: dos lanzamientos sin pleno ni semipleno, y en otro caso un
tercero con bolos nuevos (o con los que quedan tras un pleno y un
segundo lanzamiento parcial). Su par son sus dos primeros lanzamientos y
su marcador es su total.

Un cuadro con menos de 10 bolos se reparte como (r, t − r) para
cualquier r, y su par son esos dos lanzamientos. Un cuadro con 10 bolos
es un pleno, con par (10, x) para el par (x, y) del cuadro siguiente y
bono x + y, o un semipleno (r, 10 − r) con bono x. La respuesta es el
extremo sobre los pares del primer cuadro; hay a lo sumo 121 pares, así
que el trabajo es O(1).

En el ejemplo propio 1 los primeros ocho cuadros están vacíos. Semipleno(0,10) en el 9 y final(0,10,7) dan 27; pleno(10) en el 9 y final(10,7,0) dan 44. En el ejemplo 2 los primeros siete están vacíos; total final 25 obliga a primeras tiradas 10,10. Semiplenos(0,10),(0,10) en 8,9 dan 55, dos plenos 85. Son mínimo y máximo, no solo dos puntuaciones posibles.

## Soluciones optimizadas

Se conserva el DP inverso claro. dp_simulation cronológico guarda los bonos pendientes de las dos próximas tiradas: solo (0,0), (1,0), (1,1), (2,1), con mínimo/máximo por estado. En un frame de dos tiradas y total t, el bono adicional es b*t+(a-b)*first; como a >= b, sus extremos están en los extremos legales de la primera tirada. Un strike consume el primer bono viejo, desplaza el segundo y añade sus dos bonos. El último frame no crea bonos; las reglas de reposición dan los extremos, y un total > 20 obliga a dos primeras tiradas de 10. Las transiciones cubren toda secuencia legal. Cuatro estados sustituyen 121 pares futuros: O(F) tiempo y memoria constante de puntuación. Cada E/S tiene Accepted propio.

## Notas por lenguaje

C++ conserva la programación dinámica hacia atrás. Go, Java, Python y Rust también implementan el recorrido hacia delante con cuatro estados. Go usó menos memoria en el mismo tiempo. Java y Rust mejoraron ambas medidas. Python tardó menos y usó más memoria. Las dos versiones de Python usan CPython. Una diferencia de un intervalo del reloj puede variar entre ejecuciones.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2078_dp.cpp](2078_dp.cpp) | G++ 13.2 x64 | dp | O(1) | AC | 0.015 s | 116 KB | 11342427 |
| [2078_dp.go](2078_dp.go) | Go 1.14 x64 | dp | O(1) | AC | 0.031 s | 1144 KB | 11294529 |
| [2078_dp.java](2078_dp.java) | Java 1.8 | dp | O(1) | AC | 0.125 s | 1660 KB | 11309236 |
| [2078_dp.py](2078_dp.py) | Python 3.12 x64 | dp | O(1) | AC | 0.093 s | 708 KB | 11294532 |
| [2078_dp.rs](2078_dp.rs) | Rust 1.75 x64 | dp | O(1) | AC | 0.031 s | 224 KB | 11309237 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2078_dp_simulation_optimized.go](2078_dp_simulation_optimized.go) | Go 1.14 x64 | dp, simulation | O(F) time; O(1) score state | AC | 0.031 s | 324 KB | 11342592 |
| [2078_dp_simulation_optimized.java](2078_dp_simulation_optimized.java) | Java 1.8 | dp, simulation | O(F) time; O(1) score state | AC | 0.109 s | 376 KB | 11342682 |
| [2078_dp_simulation_optimized.py](2078_dp_simulation_optimized.py) | Python 3.12 x64 | dp, simulation | O(F) time; O(1) score state plus O(F) input | AC | 0.078 s | 808 KB | 11342441 |
| [2078_dp_simulation_optimized.rs](2078_dp_simulation_optimized.rs) | Rust 1.75 x64 | dp, simulation | O(F) time; O(1) score state | AC | 0.015 s | 60 KB | 11342698 |
