# 2027. Ejecutar una cuadrícula de registros acotados

[Timus 2027](https://acm.timus.ru/problem.aspx?space=1&num=2027) · dificultad 541 · simulation

Problema original de Kirill Borozdin, del Concurso Regional de Programación por Equipos de los Urales 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Interpreta una cuadrícula rectangular de instrucciones. Hay un registro
entero actual y 26 registros de memoria `A` a `Z`, todos inicialmente
cero. El puntero empieza arriba a la izquierda mirando a la derecha.
Cada paso ejecuta primero su celda y después avanza una celda en la
dirección resultante. Los bordes no se conectan.

| Instrucción | Efecto antes de moverse |
| --- | --- |
| `^`, `>`, `v`, `<` | Fijar arriba, derecha, abajo, izquierda, respectivamente. |
| `.` | No hacer nada. |
| `A`…`Z` | Intercambiar el valor actual y el registro indicado. |
| `?` | Sustituir el valor actual por la siguiente entrada; agotadas las entradas, repetir siempre la última. |
| `!` | Imprimir el valor actual y después ponerlo a cero. |
| `+`, `-` | Incrementar o decrementar en uno. |
| `@` | Girar en sentido antihorario si el valor es cero; en caso contrario, horario, incluidos negativos. |
| `#` | Terminar inmediatamente sin moverse. |

Tras la instrucción, un valor fuera de `[-100000,100000]` causa
`OVERFLOW ERROR`. Si el movimiento posterior sale de la cuadrícula,
causa `RUNTIME ERROR`. Tras completar 1000000 pasos sin terminar ni
causar esos errores, se produce `TIME LIMIT EXCEEDED`. Conserva todos
los números ya impresos. Operación y desbordamiento preceden al
movimiento, y ambos errores preceden al límite de pasos. Terminar en el
paso 1000000 es válido.

Dimensiones `1 ≤ H,W ≤ 100`; hay `1 ≤ N ≤ 100000` enteros de entrada, de
valor absoluto como máximo 100000. No consumir toda la entrada está
permitido. Límites: 2 segundos y 64 MB.

## Entrada

Lee `H W`, las `H` filas de `W` instrucciones válidas, después `N` y los
`N` enteros, uno en cada línea.

## Salida

Por cada `!` ejecutado, imprime un entero en su propia línea. Si ocurre
un error, añade su mensaje exacto en una línea. La terminación normal no
añade nada; la salida puede estar vacía.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
1 10
?Q?Q!Q!+!#
2
-4
7
```

```
-4
7
1
```

```
2 5
?!>>v
#..^<
1
-2
```

```
-2
TIME LIMIT EXCEEDED
```

```
1 6
???+!#
1
-3
```

```
-2
```

## Solución

Lee cada entero como un token decimal: consume un signo opcional `+` o
`-`, acumula sus dígitos y aplica el signo. Usa estos pasos para las
dimensiones, la cantidad de entradas y sus valores antes de simular.

Simula directamente coordenadas, dirección, valor actual, memoria,
cursor y búfer de salida. Codifica las direcciones en orden horario:
derecha, abajo, izquierda, arriba. En `@`, suma uno módulo cuatro para
un valor no nulo, o resta uno para cero. Tras consumir el último número,
deja el cursor en su índice.

En cada uno de hasta 1000000 pasos, ejecuta la instrucción. Devuelve
inmediatamente al encontrar `#`. En otro caso comprueba desbordamiento,
mueve el puntero y comprueba los bordes. El primer error termina la
ejecución. Si el bucle se agota, añade el mensaje de tiempo. El búfer
conserva valores anteriores a un error. No hace falta detectar ciclos:
volver a una posición todavía puede generar muchas salidas que no se
pueden omitir.

La demostración es por inducción sobre los pasos. Inicialmente coinciden
registros, puntero, dirección, entrada pendiente y salida vacía. Cada
instrucción hace su actualización: el intercambio conserva ambos
valores, la lectura toma el siguiente número o repite el último, y la
salida ocurre antes del reinicio a cero. Los cambios de dirección
preceden al movimiento. Así coinciden el estado siguiente y el prefijo
de salida. Las comprobaciones en sus fases producen el mismo primer
error; `#` termina antes de moverse. Después del millonésimo paso
completo solo queda el límite temporal. Por tanto, toda la salida y el
error final son exactos.

El primer ejemplo intercambia con Q: imprime -4, recupera Q e imprime 7, y luego incrementa el registro ya borrado e imprime 1. El segundo imprime -2 y entra en el ciclo de cuatro flechas hasta agotar los pasos. El tercero pide tres veces su única entrada, repite -3 al agotarse, incrementa e imprime -2 antes de parar.

Para `S ≤ 1000000` pasos y `B` caracteres de salida, el tiempo es `O(HW
+ N + S + B)`. Con búferes, el espacio es `O(HW + N + B)`; los registros
y el puntero ocupan espacio constante. La salida en flujo podría
eliminar el término de almacenamiento `B`, conservando todo lo anterior
al error.

Trampas:

- Acepta un `+` explícito en los enteros, incluida la cantidad de entradas.
  La prueba `028` usa `+1`; tratar el signo como dígito da una cantidad negativa.
- La letra intercambia valores, no copia; `!` pone a cero después de imprimir.
- Agotada la entrada, se repite el último número; sobrar entradas no es
  un error.
- Los valores negativos también giran en sentido horario en `@`.
- No conectes bordes ni muevas tras `#`; el desbordamiento gana al
  movimiento fuera.
- Ejecuta la instrucción y el movimiento del paso un millón antes de
  decidir el límite.
- Conserva salidas grandes; terminar inmediatamente ni siquiera exige un
  salto de línea.

El intérprete didáctico en Python guarda la rejilla de caracteres y usa match para ejecutar cada instrucción. Mantiene la fila y columna por separado. El iterador convierte con int el siguiente valor cuando ? lo pide. next(values, last) repite el último valor al agotarse. StringIO reúne la salida y el mensaje final. La instrucción de parada termina de inmediato. Los demás pasos ejecutan la instrucción, comprueban desbordamiento, se mueven y comprueban el borde. Con N valores de entrada, T pasos y B bytes de salida, el tiempo es O(HW + N + T + B) y el espacio O(HW + N + B).

## Soluciones optimizadas

`2027_simulation_optimized.java`. Conserva el orden exacto del intérprete y sus ticks/errores. Guarda la cuadrícula en byte[] y consume números solo al ejecutar ?, reteniendo el último tras agotarse. Emite ! y errores terminales en flujo, sin todos los números ni respuesta creciente. Halt precede a movimiento, overflow a límites, y el millón se comprueba tras instrucción y movimiento completos. Un valor negativo gira en sentido horario en @. Con T ticks, tiempo O(HW+T), espacio O(HW+26) y búferes fijos, independiente de entrada sin usar y salida.

Frente a `2027_simulation.java`: tiempo 0.156 s → 0.14 s; memoria 21 392 KB → 552 KB.

C++, Go y Rust conservan la semántica, pero compilan una vez la rejilla H×W a opcodes de un byte con marco cero y cuatro desplazamientos lineales. Cada paso empieza dentro de la rejilla y un movimiento solo puede alcanzar el marco circundante. El marco tiene el código cero reservado. Comprobar el destino detecta una salida antes del próximo paso. Solo leen un valor al ejecutar ?; agotados, repiten el último valor de entrada, independiente del acumulador o intercambios. Salida por búferes fijos (Rust usa caracteres C), sin guardar toda la entrada o respuesta. Cada instrucción comprueba primero desbordamiento, luego mueve y comprueba inmediatamente la salida del tablero. Esos errores preceden TIME LIMIT EXCEEDED incluso en el paso1,000,000; # termina antes de mover y el paso1,000,001 no se ejecuta. Para T≤1,000,000, tiempo O(HW+T), espacio O(HW) más búferes y26 registros fijos, sin depender de las cantidades de entrada/salida. Se conservan intérpretes sencillos; Las versiones aptas de Java y Python se identifican por separado abajo; Java sencillo se conserva para enseñanza.

El envío aceptado en Rust 1.75 x64 tarda 0.078 s frente a 0.031 s de la base y usa 72 KB frente a 6264 KB.

Java queda cubierto por [2027_simulation_optimized.java](2027_simulation_optimized.java), Accepted #11325034 (0.140 s / 552 KB): tiempo guardado 4/34 cumple la regla ordinaria y la memoria bajo 1024 KB queda exenta. La base #11325568 (0.156 s / 21392 KB) tiene tiempo 9/34 pero memoria 32/34, por lo que no cubre el conjunto rápido; se conserva como versión didáctica sin marcador de optimización. Ambos Python cumplen sin duplicados: #11298005 mide 0.875 s / 21712 KB y #11315921, 0.937 s / 20624 KB. Cuatro rivales exactos de CPython 3.12 seleccionan el tercero, #11122179 (1.421 s / 39176 KB), con límites obligatorios de 1.63415 s y 45052.40 KB. Se comparan ambas métricas. Los puestos ordinarios de la familia no sustituyen esta comparación exacta.

## Notas por lenguaje

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): normalmente diez primeros o 15% superior, sustituidos por referencia/tick prescritos con 1–10 rivales exactos; nuestra memoria bajo 1024 KB queda exenta. Se excluyen tiempos ajenos inferiores a 0.015 s antes de contar/seleccionar; solo se normalizan nuestros tiempos inferiores. No hay primer puesto separado ni admisión por mejora del 30%.

Las tablas se obtuvieron en fechas distintas: C++/Go/Python el 9 de noviembre de 2026, Java el 18 y Rust el 23. C++ usa 27 rivales de compiladores actuales. Go no tiene rivales actuales y recurre explícitamente al único Go 1.3 con clasificación ordinaria, sin inventar una referencia exacta. Rust no tiene rivales elegibles en ninguna versión: su clasificación numérica es desconocida, no un fallo medido. La aprobación previa asistida por modelo, con adjudicación manual de respuestas señaladas o inválidas, se aplica al Rust sencillo #11298006 frente a C++ #11315741; no cambiaron las vinculaciones de candidato, referencia y condiciones inglesas. No es una nueva prueba individual independiente ni aprobación de Rust optimizado #11315747. Conserva su marcador previo de clasificación desconocida y todas las versiones sencillas significativas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2027_simulation.cpp](2027_simulation.cpp) | G++ 13.2 x64 | simulation | O(HW + N + S + B) | AC | 0.031 s | 8132 KB | 11293002 |
| [2027_simulation.go](2027_simulation.go) | Go 1.14 x64 | simulation | O(HW + N + S + B) | AC | 0.093 s | 11016 KB | 11298002 |
| [2027_simulation.java](2027_simulation.java) | Java 1.8 | simulation | O(HW + N + S + B) | AC | 0.156 s | 21392 KB | 11325568 |
| [2027_simulation.py](2027_simulation.py) | Python 3.12 x64 | simulation | O(HW + N + S + B) | AC | 0.875 s | 21712 KB | 11298005 |
| [2027_simulation.rs](2027_simulation.rs) | Rust 1.75 x64 | simulation | O(HW + N + S + B) | AC | 0.031 s | 6264 KB | 11298006 |
| [2027_implementation.py](2027_implementation.py) | Python 3.12 x64 | implementation | O(HW + N + T + B) | AC | 0.937 s | 20624 KB | 11315921 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2027_simulation_optimized.cpp](2027_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(HW + T) | AC | 0.015 s | 144 KB | 11315741 |
| [2027_simulation_optimized.go](2027_simulation_optimized.go) | Go 1.14 x64 | simulation | O(HW + T) | AC | 0.031 s | 920 KB | 11315743 |
| [2027_simulation_optimized.rs](2027_simulation_optimized.rs) \* | Rust 1.75 x64 | simulation | O(HW + T) | AC | 0.078 s | 72 KB | 11315747 |
| [2027_simulation_optimized.java](2027_simulation_optimized.java) | Java 1.8 | simulation | O(HW+T) | AC | 0.14 s | 552 KB | 11325034 |

\* Accepted. Solo Rust optimizado conserva su marcador previo: no hay rivales elegibles para establecer un puesto numérico. La aprobación cualitativa registrada corresponde al Rust sencillo distinto. Java sencillo no es objetivo de optimización y ambos Python cumplen su comparación obligatoria de muestra pequeña.
