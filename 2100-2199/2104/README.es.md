# 2104. Doblar una tira de dos caras hasta que muestre un color

[Timus 2104](https://acm.timus.ru/problem.aspx?space=1&num=2104) · dificultad 375 · games

Problema original de Nikita Sivukhin, del Campeonato Juvenil de la UrFU 2016.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una tira de 1 × n tiene sus casillas de colores A y B por ambas caras.
Alice y Bob juegan por turnos, empezando Alice; un turno dobla la tira
por la mitad (solo si su longitud es par), hacia dentro o hacia fuera.
Si tras un turno la tira muestra un solo color por ambas caras, A
significa que gana Alice y B que gana Bob, haya doblado quien haya
doblado. Si el jugador al que toca no puede doblar y nadie ha ganado, es
empate. ¿Quién gana con juego óptimo? Los límites son 2 segundos y
64 MB.

## Entrada

Primera línea: entero n,1 ≤ n ≤ 500000. Las dos líneas siguientes tienen exactamente n letras mayúsculas A/B cada una. Posiciones verticalmente correspondientes son caras opuestas de la MISMA casilla; la segunda fila no está invertida inicialmente.

## Salida

`Alice`, `Bob` o `Draw`.

## Evaluación

Comparación local exacta: run_tests.same compara textos COMPLETOS real y esperado tras rstrip(). Solo ignora espacio blanco al final de toda la salida. Mayúsculas, espacios iniciales/interiores y salida extra importan. Imprimir Alice, Bob o Draw. Tira inicial impar incluso uniforme empata: solo se comprueba victoria DESPUÉS de un pliegue legal.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
BBAB
BBBA
```

Salida:

```
Bob
```

### Ejemplo 2

Entrada:

```
5
ABABA
BABAB
```

Salida:

```
Draw
```

### Ejemplo 3

Entrada:

```
6
AAAAAA
BABABB
```

Salida:

```
Alice
```

## Solución

Un doblez pone la mitad derecha encima o debajo de la izquierda. De un
modo, las caras de fuera son la mitad izquierda de la cara superior y la
mitad derecha invertida de la cara superior; del otro, la mitad derecha
invertida de la cara inferior y la mitad izquierda de la cara inferior.
Las caras que quedan dentro no se vuelven a ver. Así que cada posición
tiene a lo sumo dos jugadas, cada una divide la longitud entre dos, y el
juego tiene a lo sumo log₂ n ≈ 19 niveles.

Basta un minimax sencillo sobre este árbol: tras cada doblez se mira si
la tira nueva muestra un solo color; si no, se recurre con el otro
jugador, y una longitud impar es empate. Cada jugador toma el resultado
más favorable a su bando, parando en cuanto una jugada gana. El
nivel k tiene a lo sumo 2ᵏ tiras de longitud n / 2ᵏ, así que el trabajo
es O(n log n).

Primer ejemplo propio: elegir arriba produce BB/BA, abajo AB/BB. Bob puede elegir la cara uniforme BB en ambos y ganar. Segundo: longitud 5 impide primer pliegue, Draw. Tercero: Alice elige cara uniforme A y vence tras primer pliegue con longitud 3.

Sea d el exponente de 2 en n, máximo número de pliegues legales; n≤500000 implica d≤18, máximo 19 estados con raíz. Con I bytes de entrada, bases y C++/Go/Rust por tramos toman O(I+n*(1+d)), por tanto O(I+n*log(n)); copias/escaneos suman O(n) por nivel. Longitudes copiadas en una ruta forman suma geométrica: espacio auxiliar base O(n), no O(n*log(n)); Python/Rust sencillo además retienen O(I) entrada completa. Tramos guardan caras O(n) y pila O(d). Java rápida construye dos prefijos, O(n) nodos con prueba uniforme O(1): O(I+n) tiempo y O(n) espacio. Cota de peor caso; cortes tempranos reducen visitas. Modo 4 generador:n=500000=15625*2^5 permite CINCO pliegues, no dos.

## Soluciones optimizadas

`2104_games_optimized.java`. Conserva minimax de pliegues y Alice/Draw/Bob, representando cada cara por lado original, inicio, dirección±1 y longitud. Dos prefijos de colores prueban en O(1) si ambas caras nuevas son todas A o B, sin subcadenas, reversos ni recorridos. Cada rama divide longitud: O(n) nodos máximos y pila O(log n); prefijos O(n), espacio total O(n). Longitud impar sigue dando empate antes de plegar; un color vence solo después del pliegue, con la misma semántica y cortes tempranos.

Frente a `2104_games.java`: tiempo 0.125 s → 0.125 s; memoria 14 904 KB → 5 032 KB.

C++, Go y Rust representan cada cara mediante un tramo de la tira original y un indicador de inversión. Al doblar toman dos subtramos e invierten la orientación de uno. Las dos mitades expuestas contienen justo las celdas de la cara elegida, así que basta recorrer esa cara para comprobar si tiene un color uniforme. El minimax sigue usando O(n log n) tiempo y O(log n) de pila además de la entrada.

El envío aceptado en Rust 1.75 x64 tarda 0.046 s frente a 0.015 s de la base y usa 1 152 KB frente a 2132 KB.

Cobertura actual distingue didácticos de aprobados. Java usa 2104_games_optimized.java:tiempo 5/27 y memoria 1/27 cumplen top 10; base tiempo 5/27 pero memoria 24/27 falla, se quita estrella didáctica. Python tiene 4 rivales EXACTOS CPython 3.12:TERCERO#10587512 a 0.671 s/47528 KB da topes 0.77165 s/54657.20 KB; archivo único sencillo/rápido 0.265 s/3968 KB pasa AMBAS sin estrella ni copia. C++ rápido tiempo 1/46 y memoria 2/46 pasa; base tiempo 23/46 y memoria 12/46 falla. Go tiene 2 rivales EXACTOS:SEGUNDO#10537351 a 0.906 s/5832 KB da topes 1.04190 s/6706.80 KB; rápido 0.015 s/1896 KB pasa AMBAS, base 0.046 s/8076 KB falla memoria pese tiempo 1/3. Rust tiene CERO rivales incluso con todas las versiones: rango numérico DESCONOCIDO. Su base intacta se cubre por revisión individual frente al C++ rápido Accepted intacto; Rust rápido distinto conserva marcador previo de rango desconocido, no fallo medido.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% ordinario, empates comparten puesto y porcentaje redondea arriba.1–10 rivales del compilador EXACTO SUSTITUYEN puestos por referencia 1/2/3,margen 15% y mínimo un tic. Nuestra memoria<1024 KB exime memoria; si no, ambas. Aquí todas las filas usan al menos 1024 KB, por tanto AMBAS. Excluir autor propio y tiempos externos bajo 0.015 s ANTES de cohorte; elevar solo nuestros inferiores al mínimo. Sin primer puesto separado, alternativa de mejora 30% ni corteID/fecha. Conservar pares Accepted y bases significativas. Input/Checking completos nuevos requieren renovar revisión individual Rust; rango numérico sigue desconocido.

Java rápida llama nextInt y read directamente; sus helpers genéricos token/line/output no usados no guardan todas las filas. Prefijos O(n), rangos orientados y búfer 1024 bytes. C++ string_view, Go tramos de un array 2*n bytes y Rust de un vector 2*n conservan orientación sin copiar ramas. Go io.ReadFull/Rust read_exact consumen caracteres contiguos de fila; EOF tras último carácter válido. Comparación Java siguiente histórica conserva pares originales:

`2104_games_optimized.java`: puesto de tiempo 5/27 y de memoria 1/27 en esta muestra comparable.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2104_games.cpp](2104_games.cpp) | G++ 13.2 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.046 s | 3812 KB | 11325592 |
| [2104_games.go](2104_games.go) | Go 1.14 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.046 s | 8076 KB | 11294757 |
| [2104_games.java](2104_games.java) | Java 1.8 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.125 s | 14904 KB | 11325571 |
| [2104_games.py](2104_games.py) | Python 3.12 x64 | games | O(I+n*(1+d)) time; O(I+n) space | AC | 0.265 s | 3968 KB | 11294760 |
| [2104_games.rs](2104_games.rs) | Rust 1.75 x64 | games | O(I+n*(1+d)) time; O(I+n) space | AC | 0.015 s | 2132 KB | 11294764 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2104_games_optimized.cpp](2104_games_optimized.cpp) | G++ 13.2 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.015 s | 1424 KB | 11310425 |
| [2104_games_optimized.go](2104_games_optimized.go) | Go 1.14 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.015 s | 1896 KB | 11310428 |
| [2104_games_optimized.rs](2104_games_optimized.rs) \* | Rust 1.75 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.046 s | 1152 KB | 11310427 |
| [2104_games_optimized.java](2104_games_optimized.java) | Java 1.8 | games | O(I+n) time; O(n) space | AC | 0.125 s | 5032 KB | 11325036 |

\* Rust optimizado sin rivales elegibles tiene rango numérico desconocido. Marcador previo conservado; base Rust tiene aprobación cualitativa individual separada. No es un fallo medido de clasificación.
