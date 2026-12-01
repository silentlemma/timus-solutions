# 1891. Lenguaje Ocean

[Timus 1891](https://acm.timus.ru/problem.aspx?space=1&num=1891) · dificultad 710 · parsing

Problema original de Alex Samsonov, de la subregión oriental del NEERC 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Comprobar los tipos de una secuencia de declaraciones de variables.
Los tipos disponibles son `int`, `real` y `string`. Cada declaración
inicializa una nueva variable mediante una llamada a función. El tipo
declarado puede ser uno de estos tres o `auto`, que adopta el tipo
devuelto por la función.

Las funciones pueden compartir nombre. Una llamada selecciona una
función por su nombre y la lista ordenada de tipos de los argumentos,
incluida su cantidad. Los argumentos deben ser variables declaradas
en líneas anteriores. Los tipos deben coincidir exactamente: no hay
conversiones implícitas. Los nombres de funciones y variables pertenecen
a espacios separados, así que pueden coincidir.

Encontrar la primera declaración errónea. Dentro de una misma línea,
comprobar los errores en este orden de prioridad:

- `Double declaration`: el nombre de la variable ya fue declarado;
- `Unknown variable`: al menos un argumento todavía no está declarado;
- `No such function`: ninguna función tiene el nombre y los tipos requeridos;
- `Invalid initialization`: el tipo explícito difiere del tipo devuelto.

Si todo el programa es válido, listar los tipos inferidos de las
variables `auto` en orden de declaración. Los límites son 1 segundo
y 64 MB.

## Entrada

Primero se indica f, el número de cabeceras de funciones, con
1 ≤ f ≤ 100. Las siguientes f líneas tienen la forma
`name(type, ..., type) : type`; la lista de parámetros puede estar vacía.
No hay dos cabeceras con el mismo nombre y la misma lista ordenada
de tipos de parámetros a la vez.

Después se indica n, el número de declaraciones, con 1 ≤ n ≤ 100.
Las siguientes n líneas tienen la forma
`type variable = name(argument, ..., argument)`, donde `type` también
puede ser `auto` y los argumentos son nombres de variables. Cada
cabecera y llamada tiene como máximo 10 argumentos.

Los nombres contienen de 1 a 20 letras. Los nombres de variables solo
usan letras inglesas minúsculas; los de funciones también pueden usar
mayúsculas y distinguen entre ambas. Las palabras `int`, `real`,
`string` y `auto` no pueden ser nombres. Los espacios siguen los ejemplos;
la sintaxis es válida y solo deben comprobarse los errores semánticos
indicados.

## Salida

Si hay un error, escribir `Error on line k: message`, usando el número
de declaración desde 1 y el texto exacto del error. En este caso no se
escriben tipos inferidos, ni siquiera los de líneas anteriores válidas.

En otro caso, escribir `name : type` para cada variable `auto` en orden
de declaración. Si no hay declaraciones `auto`, la salida está vacía.

## Evaluación

Las salidas se comparan como secuencias de tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
Digit() : int
Promote(int) : real
Echo(real) : string
4
auto count = Digit()
real value = Promote(count)
auto label = Echo(value)
int saved = Digit()
```

Salida:

```
count : int
label : string
```

### Ejemplo 2

Entrada:

```
1
Fresh() : string
2
auto item = Fresh()
int item = Missing(later)
```

Salida:

```
Error on line 2: Double declaration
```

### Ejemplo 3

Entrada:

```
3
MakeInt() : int
MakeText() : string
Combine(string, int) : real
3
auto number = MakeInt()
auto text = MakeText()
real result = Combine(number, text)
```

Salida:

```
Error on line 3: No such function
```

## Solución

Analizar las cabeceras y guardar un mapa de firma de función a tipo
devuelto. Una firma contiene el nombre y la secuencia ordenada de tipos
de parámetros; la secuencia vacía representa una función sin parámetros.
Otro mapa guarda los nombres y tipos de las variables declaradas.
Los signos de puntuación separan campos y no aparecen dentro de nombres.

Procesar las declaraciones en orden. Primero comprobar si el nuevo
nombre ya existe. Solo entonces buscar cada argumento: cualquiera
desconocido produce `Unknown variable` antes de intentar resolver la
función. Construir la firma con los tipos de los argumentos y buscarla
en el mapa de funciones. Si existe, comparar el tipo devuelto con el
tipo explícito, o adoptarlo como tipo inferido para `auto`.

Añadir la nueva variable solo después de superar todas las comprobaciones.
Para `auto`, añadir también su nombre y tipo a una lista de salida.
Escribir esta lista solo si todo el programa es válido; si una línea
posterior falla, escribir únicamente su error.

Antes de cada línea, el mapa de variables contiene exactamente los
tipos establecidos por las declaraciones anteriores válidas. Por tanto,
la búsqueda de argumentos usa precisamente las variables permitidas.
La firma aplica la regla exacta de sobrecarga, y la comparación del tipo
devuelto comprueba la inicialización. Ejecutar los pasos en el orden
exigido obtiene el error de mayor prioridad de la primera línea errónea.

Sea L la longitud total de la entrada. Con tablas hash, el análisis,
la construcción de firmas y las búsquedas cuestan `O(L)` esperado,
con memoria `O(L)`.

En el primer ejemplo propio count es int y label string; se omiten value y saved explícitos. En el segundo se repite item en línea 2: Double declaration prevalece sobre argumento y función desconocidos. En el tercero Combine requiere (string, int), pero recibe (int, string); el error de línea 3 suprime también ambos tipos anteriores.

Trampas:

- conservar el orden de argumentos y las mayúsculas del nombre de función;
- un argumento desconocido tiene prioridad sobre una función inexistente;
- comprobar la redeclaración antes de examinar la parte derecha;
- la nueva variable no puede referirse a sí misma antes de declararse;
- `auto` pasa a ser un tipo concreto y nunca aparece en una firma de llamada;
- no convertir `int` a `real` implícitamente;
- son válidas las funciones sin argumentos y la salida vacía de un programa correcto.

La verificación independiente analiza gramática con puntuación y coincidencia completa para construir AST, recorre listas de funciones/variables y elige el error prioritario entre las infracciones encontradas. No usa firmas empaquetadas ni claves hash de firma. Cubre alternativas finales con nombres conocidos/desconocidos/autorreferencia/duplicación, orden y cantidad de argumentos, mayúsculas, salida vacía, nombres máximos, colisiones y errores tras auto anteriores.

## Soluciones optimizadas

Solo C++, Go y Rust optimizados codifican argumentos en dos bits. Códigos no nulos 1/2/3 conservan orden y aridad; diez argumentos ocupan como máximo 20 bits. Vacío vale cero. El retorno se guarda aparte y no elige sobrecarga. C++ lee identificadores string_view de cada línea, conserva nombre string y usa mapa anidado para código de argumentos.

Go codifica exactamente cada nombre en dos uint64; Rust en un u128. Cada letra es dígito no nulo de seis bits 1..52, veinte letras ocupan hasta 120 bits, distinguiendo longitud, mayúsculas y prefijos. Funciones y variables tienen tablas separadas. Se comparan claves completas al sondear: colisión de hash no iguala nombres. Cada tabla Go tiene 256 casillas y Rust 128, con hasta 100 entradas: siempre queda alguna vacía. Argumentos caben en uint32/u32. Tipo cero señala casilla vacía; auto adquiere tipo concreto antes de insertarse.

Python en cambio lee líneas de bytes, traduce puntuación a espacios y usa tuplas de cadenas de bytes: nombre y tipos de argumentos. No usa argumentos de dos bits ni identificadores empaquetados. Python sencillo divide toda entrada mediante expresión regular y usa tuplas de strings. Todas las versiones respetan prioridad de errores y aplazan la salida inferida hasta el éxito total.

C++ #11317599: 0.015 s / 444 KB, base #11321281: 0.015 s / 512 KB, tiempo mostrado empatado y menos memoria. Go #11322931: 0.031 s / 332 KB frente a #11322077: 0.015 s / 1300 KB; Rust #11323109: 0.046 s / 212 KB frente a #11322078: 0.031 s / 480 KB. Compactas Go/Rust ahorran memoria pero muestran más tiempo: no son mejoras temporales medidas. Python #11322360: 0.078 s / 576 KB frente a #11321164: 0.093 s / 652 KB; un tick observado no demuestra aceleración causal estable. Se conservan bases significativas, incluida única Java #11321204. Cada par procede de su propia ejecución Accepted.

## Notas por lenguaje

Sean L los bytes de entrada, f/n cabeceras/declaraciones, M línea más larga y U bytes de salida inferida acumulada. Los mapas hash habituales dan tiempo esperado O(L) con nombres/diez argumentos acotados; no garantía constante del hash en peor caso. Cota común conservadora de espacio O(L). Python/Rust básicos retienen entrada completa; C++/Go/Java y Python rápido procesan líneas con mapas y respuesta: O(f+n+M+U) bajo los límites de identificadores y argumentos.

Go/Rust fijos usan sondeo lineal determinista, no garantía aleatoria. Con T casillas (256/128), peor tiempo O(L+(f+n)T), absorbiendo hasta diez búsquedas de argumento por declaración. Espacio O(T+M+U) y búferes fijos, sin guardar toda entrada. Go lee syscall de 4096 bytes y reintenta EINTR; su búfer inicial de línea de 512 bytes puede crecer mediante append. Rust usa BufRead bloqueado/read_until y Vec inicialmente de 512 bytes. Con espacios prescritos una declaración ocupa hasta 370 caracteres antes del salto. Ambos búferes inferidos caben 100·(20+3+6+1)=3000 bytes. Go avanza escrituras parciales y reintenta EINTR; Rust escribe solo prefijo usado del Cursor al éxito. Ante error tardío Go reinicia prefijo y Rust no lo escribe. Las pruebas llenan 3000 bytes, fuerzan 100 claves de 20 letras al mismo slot y fallan aparte en declaración 100 tras 99 auto. Identificadores cruzan límites de 4096/8192 bytes sin espacios ajenos a la gramática válida.

Los [criterios comunes](../../RATING_CRITERIA.md) comparan solo tiempo estrictamente bajo 1024 KB, ambas métricas en otro caso. Grupos exactos de 1–10 sustituyen puestos por rival seleccionado y tolerancia temporal prescrita. C++ tiene 16 actuales tras excluir cuatro resultados bajo 0.015 s: ambos tiempos 1/17 pasan. Java nueve exactos: tercero #6682630 a 0.124 s / 1948 KB permite 0.14260 s / 2240.20 KB; propio 0.109 s / 1224 KB pasa ambas. Python tiene cuatro CPython exactos entre siete familiares actuales: tercero #10889211 a 0.093 s / 800 KB permite 0.109 s, ambos 0.093/0.078 pasan solo tiempo. Rust sin actuales, fallback explícito a uno Rust 1.45; ambos tiempos 2/2 pasan top diez ordinario, sin comparar memoria bajo 1024 KB.

La caché familiar completa Go no contiene rivales elegibles: objetivo numérico compacto desconocido, no fallo medido. Se mantiene asterisco previo y se explica incertidumbre. Go básico intacto y referencia C++ Accepted apoyan revisión cualitativa individual en libro privado, cubriendo lenguaje sin asignar puestos numéricos a Go ni exención por mejora del 30%. Se conserva aparte procedencia anterior de lote asistido por modelo. Son instantáneas guardadas, no consulta nueva; bytes fuente y pares de métricas/IDs Accepted intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1891_parsing.cpp](1891_parsing.cpp) | G++ 13.2 x64 | parsing | O(L) expected time; O(L) space | AC | 0.015 s | 512 KB | 11321281 |
| [1891_parsing.go](1891_parsing.go) | Go 1.14 x64 | parsing | O(L) expected time; O(L) space | AC | 0.015 s | 1300 KB | 11322077 |
| [1891_parsing.java](1891_parsing.java) | Java 1.8 | parsing | O(L) expected time; O(L) space | AC | 0.109 s | 1224 KB | 11321204 |
| [1891_parsing.py](1891_parsing.py) | Python 3.12 x64 | parsing | O(L) expected time; O(L) space | AC | 0.093 s | 652 KB | 11321164 |
| [1891_parsing.rs](1891_parsing.rs) | Rust 1.75 x64 | parsing | O(L) expected time; O(L) space | AC | 0.031 s | 480 KB | 11322078 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1891_parsing_optimized.cpp](1891_parsing_optimized.cpp) | G++ 13.2 x64 | parsing | O(L) expected time; O(L) space | AC | 0.015 s | 444 KB | 11317599 |
| [1891_parsing_optimized.go](1891_parsing_optimized.go) \* | Go 1.14 x64 | parsing | O(L + (f + n) T) worst time; O(T + M + U) space | AC | 0.031 s | 332 KB | 11322931 |
| [1891_parsing_optimized.rs](1891_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(L + (f + n) T) worst time; O(T + M + U) space | AC | 0.046 s | 212 KB | 11323109 |
| [1891_parsing_optimized.py](1891_parsing_optimized.py) | Python 3.12 x64 | parsing | O(L) expected time; O(L) space | AC | 0.078 s | 576 KB | 11322360 |

\* Go: Accepted, pero sin rivales elegibles no se establece ranking numérico. La marca existente indica desconocimiento, no fallo medido; cobertura cualitativa usa la base intacta revisada aparte.
