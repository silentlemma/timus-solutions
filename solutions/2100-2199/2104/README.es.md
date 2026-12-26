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

Cada jugador busca primero ganar. Si no puede forzar una victoria, prefiere empatar a perder.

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

Sea d el exponente de 2 en n, máximo número de pliegues legales; n≤500000 implica d≤18, máximo 19 estados con raíz. Con I bytes de entrada, bases y C++/Go por tramos toman O(I+n*(1+d)), por tanto O(I+n*log(n)); copias/escaneos suman O(n) por nivel. Longitudes copiadas en una ruta forman suma geométrica: espacio auxiliar base O(n), no O(n*log(n)); Python/Rust sencillo además retienen O(I) entrada completa. Tramos guardan caras O(n) y pila O(d). Java rápida construye dos prefijos, O(n) nodos con prueba uniforme O(1): O(I+n) tiempo y O(n) espacio. Cota de peor caso; cortes tempranos reducen visitas. Modo 4 generador:n=500000=15625*2^5 permite CINCO pliegues, no dos.

## Soluciones optimizadas

C++ representa las caras con vistas orientadas de cadenas y Go con slices orientados sobre una sola reserva de 2n bytes. Cada pliegue expone la mitad izquierda y la derecha reflejada de la cara elegida; la otra queda dentro y no afecta a estados posteriores. La orientación se guarda aparte para compartir la entrada sin copiar ramas. Una cara elegida uniforme gana de inmediato. Java conserva lado original, inicio, dirección y longitud, y comprueba uniformidad en O(1) con prefijos de A. Java cuesta O(I+n); las vistas que se recorren cuestan O(I+n(1+d)), con d el exponente de dos en n. Los envíos optimizados indicados mejoran tiempo, o empatan con menor memoria, frente a sus bases. Los comentarios explican las vistas de Go; cambiar esa fuente exige otro Accepted.

## Notas por lenguaje

Se conservan las cinco implementaciones básicas. Rust básico tiene una revisión individual del algoritmo frente a la referencia C++ Accepted porque no existen envíos Rust ajenos elegibles; no se afirma un puesto numérico. La variante adicional con slices más lenta queda en el archivo privado. Java usa nextInt y lectura directa; los auxiliares genéricos sin usar no cambian el algoritmo. Go lee cada fila continua con io.ReadFull; EOF inmediatamente después del último carácter es válido. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md) y una revisión cualitativa ligada a la fuente cuando no hay cohorte numérica.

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
| [2104_games_optimized.go](2104_games_optimized.go) | Go 1.14 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.031 s | 1916 KB | 11345739 |
| [2104_games_optimized.java](2104_games_optimized.java) | Java 1.8 | games | O(I+n) time; O(n) space | AC | 0.125 s | 5032 KB | 11325036 |
