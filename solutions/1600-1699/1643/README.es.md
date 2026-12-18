# 1643. Ataque a la Fortaleza Oscura

[Timus 1643](https://acm.timus.ru/problem.aspx?space=1&num=1643) · dificultad 425 · bfs

Problema original de Denis Dublennykh, del USU Junior Contest, octubre de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Dos ejércitos están en un mapa de n × m con distritos transitables e
intransitables. En un día un ejército pasa a cualquiera de los 8
distritos vecinos transitables; un distrito con una letra de teletransporte
puede enviarlo al instante a cualquier distrito con la misma letra. Cuando ambos
ejércitos están en un mismo distrito se unen y avanzan juntos. Antes de
eso, ninguno puede entrar en la fortaleza. Hay que hallar el menor número
de días hasta que el ejército unido llegue a la fortaleza.

Cada ejército puede esperar durante un día en vez de moverse.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene enteros n,m, 1≤n,m≤100. Siguen n filas de exactamente m caracteres: `#` bloqueada, `.` transitable, `A`–`Z` portales transitables, `$` y `!` ejércitos iniciales, `*` fortaleza. Los tres últimos aparecen exactamente una vez; son celdas transitables salvo la prohibición previa a la reunión.

## Salida

El menor número de días o `Impossible`.

## Comprobación

El repositorio usa `judging: tokens`: exige un token entero decimal exacto o `Impossible`. Ignora blancos iniciales/finales; rechaza tokens extra/ausentes, otra escritura o mayúsculas. Pide días mínimos, no una ruta o celda de reunión. Las diagonales se permiten incluso entre esquinas ortogonales bloqueadas, teletransportar cuesta cero, se puede esperar y la fortaleza queda prohibida hasta reunirse.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 3
$A#
!A*
```

Salida:

```
2
```

### Ejemplo 2

Entrada:

```
1 3
$*!
```

Salida:

```
Impossible
```

## Solución

Un ejército que llega antes puede esperar, así que reunirse en el
distrito c cuesta max(d₁(c), d₂(c)) días, donde d₁ y d₂ son las
distancias de los dos ejércitos con la fortaleza cerrada. Después el
ejército unido necesita d(c) días más hasta la fortaleza, y como todo
movimiento es reversible (un paso vale en ambos sentidos y un
teletransporte une su letra en las dos direcciones), d es la distancia
desde la propia fortaleza. La respuesta es el mínimo de
max(d₁, d₂) + d sobre todos los distritos salvo la fortaleza.

Cada distancia es una búsqueda en anchura en la que los teletransportes
cuestan 0: un 0-1 BFS, donde los movimientos gratuitos van primero: una
pila en Go, el frente de la cola doble en los demás. El primer distrito
procesado de una letra ya tiene la menor distancia entre los de esa letra,
así que cada letra se propaga una sola vez. `O(n · m)` por búsqueda, tres en total.

Detalles a tener en cuenta:

- un ejército no puede atravesar la fortaleza antes de la reunión
  (prueba 06), pero el ejército unido sí puede salir justo a su lado;
- el grupo de una letra debe propagarse una sola vez, o un mapa lleno de
  la misma letra cuesta tiempo cuadrático;
- el ejército unido también puede usar teletransportes (prueba 07).

Las respuestas coinciden con una implementación aceptada independiente
en 180 mapas aleatorios.

## Soluciones optimizadas

C++ y Go guardan la cuadrícula plana en celdas char/byte de un byte. IDs, enlaces de portales, entradas de cola y tres distancias usan elementos sin signo de 16 bits; la cuadrícula no es de 16 bits. Con V=n·m≤10000, la distancia mínima no supera V−1; 65535 indica inalcanzable. Al descubrir una letra el día d se asigna d a todas sus celdas y se encolan. Se contrae así la componente gratuita antes de continuar BFS; las demás transiciones cuestan un día. Visitas posteriores ven una distancia finita y saltan el grupo, por lo que cada celda entra una sola vez. Basta la capacidad MAX_CELLS=10000.

Dos búsquedas prohíben la fortaleza y la tercera parte de ella abierta. Se minimiza max(d₁,d₂)+d₃ en celdas no fortaleza alcanzables en las tres. La reversibilidad da la ruta posterior y la primera tropa espera. Cada término finito no supera V−1: suma hasta 19998, distinta de 65535. Tiempo O(V). Los arreglos globales reservan MAX_CELLS incluso en mapas pequeños: espacio O(MAX_CELLS+26), con 110052 bytes de datos de cuadrícula/enlaces/cabeceras/cola/distancias, aparte de búferes de E/S y escalares. No hay objetos de montón por celda. Se conservan todas las fuentes ordinarias; Java/Python/Rust reutilizan sus bases aptas.

## Notas de lenguaje

Las versiones ordinarias hacen tres 0-1 BFS y guardan O(V) de cuadrícula/listas/distancias. C++/Java/Rust usan deques de pares de coordenadas; Go ordinario procesa primero una pila de relajaciones gratuitas y después FIFO. Java guarda char[][], int[][] de distancias y pequeños int[] de coordenadas; C++ usa vectores anidados y objetos de coordenadas, Rust Vec<Vec<u8>> y distancias/coordenadas usize. Python añade borde de muros, cadena plana, listas de objetos y deque; diccionario/set tienen a lo sumo 26 letras. El texto completo Python/Rust añade O(I). Go optimizado usa el mismo BFS contraído y datos de 16 bits que C++ optimizado, más entrada fija 256 bytes/salida 64 bytes; su bucle maneja escrituras parciales de la respuesta.

La caché actual confirma numéricamente las bases Java/Python/Rust y C++ optimizado; no hacen falta copias rápidas idénticas. C++/Go ordinarios se conservan por claridad sin exigirles velocidad optimizada. Go optimizado tiene Accepted verificado, pero ningún rival apto incluso tras el fallback; una revisión cualitativa vinculada a fuentes contra C++ aporta cobertura sin inventar puesto. La marca se conserva como objetivo numérico desconocido, sin afirmar un fallo medido. Los [criterios comunes](../../RATING_CRITERIA.md) rigen todas las familias: solo tiempo estrictamente bajo 1024 KB y reglas de muestras pequeñas/ticks. Seis fuentes y sus mediciones Accepted emparejadas no cambian. Rust [1643_bfs.rs](1643_bfs.rs) solo reubica los dos comentarios ingleses existentes junto al BFS inverso para cumplir 100 columnas; la secuencia de tokens sin comentarios no cambia. El #11328285 de la tabla, 0,031 s / 1092 KB, pertenece a la disposición anterior. Es evidencia histórica mientras la fuente final espera su propio Accepted; no se atribuyen nuevas métricas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1643_bfs.cpp](1643_bfs.cpp) | G++ 13.2 x64 | bfs | O(n · m) | AC | 0.031 s | 1064 KB | 11328281 |
| [1643_bfs.go](1643_bfs.go) | Go 1.14 x64 | bfs | O(n · m) | AC | 0.031 s | 4792 KB | 11288482 |
| [1643_bfs.java](1643_bfs.java) | Java 1.8 | bfs | O(n · m) | AC | 0.14 s | 2216 KB | 11328282 |
| [1643_bfs.py](1643_bfs.py) | Python 3.12 x64 | bfs | O(n · m) | AC | 0.125 s | 2176 KB | 11288483 |
| [1643_bfs.rs](1643_bfs.rs) | Rust 1.75 x64 | bfs | O(n · m) | AC | 0.046 s | 1104 KB | 11333954 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1643_bfs_optimized.cpp](1643_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(n·m) | AC | 0.015 s | 220 KB | 11314974 |
| [1643_bfs_optimized.go](1643_bfs_optimized.go) \* | Go 1.14 x64 | bfs | O(n·m) | AC | 0.015 s | 388 KB | 11314986 |

\* Accepted; sin rivales comparables que establezcan el objetivo numérico de Go. La revisión cualitativa de la fuente se registra aparte y se conserva la marca anterior.
