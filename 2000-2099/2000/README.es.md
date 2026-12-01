# 2000. Grand Theft Array V

[Timus 2000](https://acm.timus.ru/problem.aspx?space=1&num=2000) · dificultad 160 · games

Problema original de Ilya Kuchumov, preparado por Kirill Devyatkin; Concurso Regional por Equipos de Programación de los Urales 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos jugadores parten de posiciones dadas en un arreglo no negativo. El
primero comienza y alternan turnos. En cada turno se recoge el valor
actual, se sustituye por cero y se avanza una celda a izquierda o
derecha sin salir. Pueden compartir celda. Termina cuando todos los
valores son cero. Cada cual maximiza su puntuación final y, ante empate,
minimiza la contraria. Hallar ambas puntuaciones óptimas.

`10≤n≤100000`, valores 0–10000, posiciones `p,q` desde 1. Tiempo 0,5
segundos, memoria 64 MB.

## Entrada

Longitud `n`, los `n` valores y después las posiciones del primer y
segundo jugador, en ese orden. La longitud va en la primera línea, los
valores en la segunda y las dos posiciones en la tercera.

## Salida

Dos enteros: puntuaciones del primero y del segundo.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
12
7 0 0 8 0 6 0 5 0 9 0 4
9 3
```

```
24 15
```

En el ejemplo propio el primer jugador empieza en la celda 9 y el segundo en la 3; ambos valores iniciales son cero. La celda 6 equidista de los inicios y pertenece al primero. Este protege las celdas 6–12 y obtiene 6+5+9+4=24; el segundo protege las celdas 1–5 y obtiene 7+8=15. Sus puntuaciones suman el total original 39.

## Solución

Al terminar, la suma de puntuaciones es la suma original, de modo que
maximizar la propia ya minimiza la otra. La no negatividad permite
garantizar el peso de una región completa sin necesitar evitar celdas.

### Inicios diferentes

Los primeros turnos globales posibles para recoger la celda `i` son
`T1(i)=2·|i−p|+1` y `T2(i)=2·|i−q|+2`. Una distancia igual favorece al
primero. Esto divide la línea en territorios contiguos: si `p<q`, con
`c=floor((p+q)/2)` el primero obtiene 1..c; si `p>q`, con
`c=ceil((p+q)/2)` obtiene c..n. El segundo recibe el complemento.

Las distancias por sí solas no prueban que se pueda recorrer en ambas
direcciones. La estrategia de garantía consiste en avanzar hacia el
rival hasta la frontera propia, recogerla antes de que el otro pueda
hacerlo y regresar inmediatamente hacia el extremo exterior. El rival
debe pasar por esa frontera para entrar en la región exterior. Compartir
posiciones está permitido, pero ahora recoge más tarde y tiene la misma
velocidad: puede seguir, sin adelantar el recorrido exterior. Así se
garantiza toda la región.

Ambos pueden garantizar sus sumas y estas suman el total, por lo que
ninguno fuerza más contra la defensa del otro. Las puntuaciones son
óptimas. Es un argumento de prioridad temporal de recogida, no un
bloqueo físico de las celdas ocupadas.

### El mismo inicio

El primero recoge el valor inicial. Sean `L,R` las sumas estrictamente a
izquierda y derecha. Puede elegir la mayor y caminar al extremo,
garantizando `a[p]+max(L,R)`; quien siga permanece detrás. El segundo
observa la primera dirección y elige la opuesta, defendiendo su frente
móvil. Si el primero regresa, no puede recoger antes que ese frente. Así
el primero no supera el inicio más el lado elegido inicialmente, como
máximo la garantía anterior. En un extremo el lado opuesto está vacío y
el segundo sigue, obteniendo cero.

El resultado es `a[p]+max(L,R)` y `min(L,R)`. Un arreglo completamente
nulo termina inmediatamente con dos ceros.

### Complejidad y horizonte de comprobación

Tiempo `O(n)`, memoria de entrada `O(n)` y espacio aritmético adicional
`O(1)`. La suma no supera `10^9`; los C++, Go y Java sencillos usan puntuaciones de 64 bits con signo y Rust sencillo usa u64. Go optimizado amplía uint16 a int64 antes de sumar. C++ y Java optimizados acumulan en int con signo; Rust de prefijos usa u32 y amplía solo al imprimir. Son seguros porque 10^9 es menor que los máximos de 32 bits con y sin signo. Python usa enteros exactos.

Cada defensa recoge su región en como máximo `2n` turnos propios, por lo
que bastan `4n` turnos alternos. En minimax truncado la defensa del
primero da la misma cota inferior y la del segundo la superior
complementaria; el peso no recogido es no negativo. Por tanto este
horizonte ya da el valor completo, y un minimax de `4n` turnos comprueba
exactamente los casos pequeños.

Recoger antes de mover. El empate del punto medio es del primero en
ambos órdenes izquierda/derecha. Inicios iguales requieren el lado de
mayor suma. Cruzar ceros cuesta turnos; compartir celda no bloquea.
Conservar las identidades si el primero empieza a la derecha.

## Soluciones optimizadas

`2000_games_optimized.java`. Java conserva las regiones óptimas. Con inicios distintos, cada celda pertenece al inicio más cercano y los empates al primer jugador; suma el prefijo o sufijo correspondiente al punto medio. Con inicios iguales, el primero toma esa celda y el lado exterior de mayor suma. Guarda valores en char[N], dos bytes por celda, pues no superan 10000. La suma total es como máximo 10^9 y cabe exactamente en int. Entrada entera directa y salida de bytes con búfer evitan análisis genérico long y conversiones de texto. Tiempo O(N), espacio auxiliar O(N); conserva el arreglo porque las posiciones iniciales llegan después. Mantiene las bases didácticas.

Accepted exacto Java 1.8 #11327442: 0.109 s / 748 KB. La comparación del compilador guardada el 20 de noviembre de 2026 da puesto temporal 4/88 y de memoria 3/88. Nuestra memoria es menor de 1024 KB, por lo que solo se exige tiempo y cumple la regla compartida de los diez primeros o el 15% superior; la fila correctamente no tiene asterisco. El registro optimizado anterior #11325024 (0.125 s / 948 KB) es un par histórico distinto, no la medición actual de este fuente. Se conservan las bases didácticas.

- `2000_games_optimized.java`: 0.109 s / 748 KB; base didáctica conservada `2000_games.java`: 0.14 s / 1300 KB.

`2000_prefix_sums.rs`. Construye prefijos u32 al leer y evalúa mismas fórmulas de inicios iguales/distintos en O(1). Total≤10⁹ acota prefijos, sin vector de valores ni sumas repetidas. O(n) tiempo/espacio total. Prefijos tienen nombre propio; conserva versión directa.

Frente a `2000_games.rs`: tiempo 0.046 s → 0.046 s; memoria 2916 KB → 456 KB.

`2000_prefix_sums.py`. Mantiene resultado óptimo por punto medio o inicio coincidente, pero lee bloques4096 y construye solo prefijos. Inicios llegan tras los valores: luego basta consulta o resta de prefijos, conservando empate central para primero. Coincidentes toman celda y lado exterior mayor. No guarda valores aparte ni todos los tokens. O(n) tiempo, O(n) enteros Python y bloques acotados; no espacio constante. Enteros exactos. prefix_sums describe representación; conserva games simple y Java optimizado. Los Accepted son 0.125 s / 6152 KB para este fuente y 0.125 s / 11780 KB para el sencillo. Hay una reducción de memoria, sin una regla separada de admisión por mejora. Ambos cumplen la comparación actual del CPython 3.12 exacto: ocho rivales seleccionan el tercer resultado #11166972 (0.125 s / 12304 KB), con límites 0.14375 s y 14149.60 KB; se exigen tiempo y memoria.

Frente a `2000_games.py`: tiempo 0.125 s → 0.125 s; memoria 11780 KB → 6 152 KB.

La solución optimizada en C++ guarda los valores en un arreglo global de
100 000 `uint16_t` en lugar de un `vector` de enteros de 64 bits, ya que
un valor no pasa de 10000, y los suma en `int`, ya que el total no pasa
de 100000 · 10000 = 10⁹. Los números se analizan a mano desde un búfer
de 4 KB que se rellena con `fread` y las puntuaciones se imprimen con
`printf` en lugar de `iostream`: {2000_games_optimized.cpp}.

La solución optimizada en Go guarda los valores en un slice de `uint16`
en lugar de `int64`, ya que un valor no pasa de 10000, y amplía cada uno
a `int64` al sumar; los números se analizan a mano desde un lector
`bufio` en lugar de `fmt.Fscan`: {2000_games_optimized.go}.

### Mejora medida

Los siguientes porcentajes describen mediciones Accepted emparejadas, no una regla independiente de admisión. Tiempo y memoria proceden del envío propio de cada fuente, y se conservan las bases. La admisión rápida actual sigue los criterios de clasificación compartidos. Una reducción negativa indicaría un coste mayor.

- `2000_games_optimized.cpp`: reducción de tiempo +51.61%; reducción de
  memoria +77.45%; base: `2000_games.cpp`.

- `2000_games_optimized.go`: reducción de tiempo +50.00%; reducción de
  memoria +50.40%; base: `2000_games.go`.

## Notas por lenguaje

Los valores hasta 10000 caben en C++ uint16_t, Go uint16 y Java char: los arreglos optimizados usan dos bytes por valor. Los acumuladores tienen los anchos indicados arriba. Rust guarda prefijos u32 sin otro vector de valores y usa getchar/putchar nativos. Python de prefijos lee bloques de 4096 bytes, conserva O(n) enteros de prefijo exactos, vacía la salida y llama a os._exit(0); el sencillo lee y divide toda la entrada. Cambian la representación y costes constantes, no el resultado óptimo ni la cota temporal lineal.

Las comparaciones anteriores citaron la instantánea del 18 de noviembre de 2026. Los puestos guardados del Python de prefijos son tiempo 2/19 y memoria 1/19; son descriptivos, mientras la admisión actual usa la comparación con la referencia del compilador exacto indicada arriba.

Las cinco familias siguen los [criterios compartidos](../../RATING_CRITERIA.md). Solo se compara tiempo bajo 1024 KB, y ambas métricas en otro caso. Con 1–10 rivales del compilador exacto se usa la referencia prescrita y el límite que contempla ticks en vez del puesto. Se excluyen rivales más rápidos que 0.015 s antes de elegir el grupo; nuestros tiempos menores se normalizan a 0.015 s. No hay meta separada de primer puesto ni regla de mejora del 30%. Las versiones sencillas significativas se conservan aunque no cubran el conjunto rápido.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2000_games.cpp](2000_games.cpp) | G++ 13.2 x64 | games | O(n) | AC | 0.031 s | 1224 KB | 11292433 |
| [2000_games.go](2000_games.go) | Go 1.14 x64 | games | O(n) | AC | 0.062 s | 2484 KB | 11292434 |
| [2000_games.java](2000_games.java) | Java 1.8 | games | O(n) | AC | 0.140 s | 1300 KB | 11307192 |
| [2000_games.py](2000_games.py) | Python 3.12 x64 | games | O(n) | AC | 0.125 s | 11780 KB | 11292435 |
| [2000_games.rs](2000_games.rs) | Rust 1.75 x64 | games | O(n) | AC | 0.046 s | 2916 KB | 11292437 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2000_games_optimized.cpp](2000_games_optimized.cpp) | G++ 13.2 x64 | games | O(n) | AC | 0.015 s | 276 KB | 11307194 |
| [2000_games_optimized.go](2000_games_optimized.go) | Go 1.14 x64 | games | O(n) | AC | 0.031 s | 1232 KB | 11307195 |
| [2000_games_optimized.java](2000_games_optimized.java) | Java 1.8 | games | O(N) time; O(N) auxiliary space | AC | 0.109 s | 748 KB | 11327442 |
| [2000_prefix_sums.py](2000_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(n) | AC | 0.125 s | 6152 KB | 11325460 |
| [2000_prefix_sums.rs](2000_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(n) time; O(n) space | AC | 0.046 s | 456 KB | 11325507 |
