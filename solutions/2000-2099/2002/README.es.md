# 2002. Registrar cuentas y controlar sesiones

[Timus 2002](https://acm.timus.ru/problem.aspx?space=1&num=2002) · dificultad 72 · implementation

Problema original de Kirill Borozdin; Concurso Regional por Equipos de Programación de los Urales 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Simular un registro inicialmente vacío con registro de nombre y
contraseña, entrada con contraseña y salida por nombre. Cada petición
emite una respuesta fija siguiendo exactamente la prioridad de errores.
Una cuenta nueva empieza desconectada y las operaciones fallidas no
cambian contraseñas ni sesiones.

## Entrada

La primera línea contiene el entero n (1≤n≤100). Cada una de las n líneas siguientes contiene una solicitud: `register name password`, `login name password` o `logout name`. Los nombres y contraseñas distinguen mayúsculas, no están vacíos y tienen hasta 30 caracteres ASCII de códigos 33–126. No contienen blancos, pero pueden incluir puntuación o coincidir con palabras de comando. Tiempo: 0,5 segundos; memoria: 64 MB.

## Salida

Una línea por petición, conservando exactamente inglés, dos puntos,
espacios y puntuación. Para cada comando, revisar las filas de arriba
abajo.

| Condición | Respuesta | Cambio |
| --- | --- | --- |
| register: nombre existente | `fail: user already exists` | ninguno |
| register: otro caso | `success: new user added` | guardar contraseña, desconectado |
| login: nombre ausente | `fail: no such user` | ninguno |
| login: contraseña errónea | `fail: incorrect password` | ninguno |
| login: ya conectado | `fail: already logged in` | ninguno |
| login: otro caso | `success: user logged in` | conectado |
| logout: nombre ausente | `fail: no such user` | ninguno |
| logout: ya desconectado | `fail: already logged out` | ninguno |
| logout: otro caso | `success: user logged out` | desconectado |

## Evaluación

El repositorio lee la salida esperada y la obtenida en modo de texto, normalizando CRLF y CR a LF. Después elimina todos los caracteres en blanco al final de cada salida completa y compara exactamente los caracteres restantes. Se ignoran espacios y líneas vacías finales; los demás espacios y saltos de línea normalizados deben coincidir.

## Ejemplos

```
14
register Orbit p!7
login Orbit p!7
login Orbit wrong
register Orbit new
login Orbit p!7
logout Orbit
login orbit p!7
logout Orbit
login Orbit new
login Orbit p!7
logout missing
register logout login
login logout login
logout logout
```

```
success: new user added
success: user logged in
fail: incorrect password
fail: user already exists
fail: already logged in
success: user logged out
fail: no such user
fail: already logged out
fail: incorrect password
success: user logged in
fail: no such user
success: new user added
success: user logged in
success: user logged out
```

El ejemplo propio registra Orbit con p!7 e inicia sesión. Una contraseña errónea tiene prioridad incluso conectado; repetir el registro con new no cambia contraseña ni sesión. Tras salir, orbit en minúsculas es otro nombre ausente y salir de nuevo falla. La contraseña de reemplazo rechazada sigue sin funcionar y p!7 permite entrar. Finalmente se registra una cuenta llamada literalmente logout con contraseña login, se entra y se sale. Las catorce solicitudes cubren las ocho respuestas y los errores de contraseña tanto con sesión activa como sin ella.

## Solución

Una tabla hash asocia cada nombre a contraseña y estado conectado. Para cada solicitud se busca el nombre y se prueba la tabla de respuestas de arriba abajo; la primera condición válida determina respuesta y único cambio. Sea L≤30 la longitud máxima de nombre o contraseña. Con consulta hash de coste medio constante, procesar n solicitudes cuesta O(nL) esperado, no un peor caso incondicional. Una cota conservadora entre estas implementaciones con muchas colisiones es O(n²L), sin exigir que sea ajustada en todos los entornos. Leer y escribir añade O(I+O), con I/O bytes de entrada/salida.

Las cinco bases conservan historial y respuestas además de hasta n cuentas: O(nL) datos lógicos, incluidas O(n) respuestas de tamaño fijo. Rust ordinario también retiene toda la String de entrada; Java y Python leen la línea actual completa al construir historiales. Con formato normal de líneas acotadas I=O(nL), el espacio es O(nL). Un relleno arbitrario de espacios puede añadir hasta O(I) almacenamiento de entrada/línea.

Detalles a tener en cuenta:

- al entrar, una contraseña incorrecta se informa antes que «ya
  conectado»;
- el registro no conecta al usuario;
- las peticiones fallidas no cambian nada, y una búsqueda nunca crea una
  cuenta;
- nombres y contraseñas se comparan exactamente, con mayúsculas y
  minúsculas.

## Soluciones optimizadas

versión optimizada en Python conserva diccionario, credenciales byte exactas y prioridad de errores. Divide la entrada una vez y consume todos los argumentos incluso al fallar; reúne respuestas, une y escribe una sola vez. Tiempo esperado O(I+O), espacio O(I+O+A) con datos de cuentas A, reteniendo entrada/salida en lugar del flujo Java/Rust. El diccionario y la lista de respuestas pertenecen a respond y se liberan cuando devuelve los bytes unidos. El posterior os._exit(0) dentro de main omite limpieza de tokens retenidos y cierre del intérprete, no los locales ya finalizados de respond. Los mensajes fijos proceden de la especificación, no de una tabla de respuestas del problema. Se conservan las bases.

versión optimizada en Rust. Conserva HashMap de cuentas y máquina de login, incluida precedencia de errores. Procesa cada comando al leer, guarda nombres/contraseñas byte solo registrados y emite respuesta fija. Sin historial ni cadenas de respuesta. Hash aleatorio estándar: tiempo esperado O(I+O) para bytes de E/S, espacio O(A+T) para cuentas A y comando máximo T.

versión optimizada en Java. Conserva mapa y prioridad de errores, comprobando contraseña antes de sesión ya activa. Procesa y responde cada solicitud sin guardar todas las órdenes, respuestas ni cadena unida. Java usa un Account por nombre y búferes fijos. Espacio O(U) registros y solicitud actual acotada, U<=n. Con nombres/contraseñas de hasta 30 caracteres, el procesamiento hash esperado es O(n), sin prometer peor caso. Fallos no cambian estado; registro queda desconectado.

C++ optimizado lee palabras con scanf en arreglos de 31 bytes en lugar de cadenas iostream y responde inmediatamente a cada petición, sin guardar todo el historial y las respuestas.

Go optimizado analiza peticiones a mano desde un lector de 1 KB en lugar de fmt.Fscan y responde por un escritor con búfer, sin conservar una lista de comandos.

Comparaciones registradas: C++: igual tiempo con menos memoria; Go: menos tiempo y memoria; Java: menos tiempo y memoria; Python: menos tiempo a costa de más memoria; Rust: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

Las cinco bases guardan órdenes y respuestas: vectores de cadenas C++, slices Go, listas String[] Java, listas de solicitudes Python y cadenas propias Rust junto a toda la String de entrada. C++ optimizado usa scanf con arreglos de 31 bytes y responde con puts; Go usa búferes de E/S de 1 KB y un token de 30 bytes; Java búferes fijos de 1 KB y objetos por cuenta; Rust lee bytes nativos con getchar, guarda vectores byte de cuentas registradas y escribe con putchar. Esos cuatro no retienen historial. La representación por lotes Python y vida real de sus locales al salir se describen arriba. Credenciales ASCII 33–126 de hasta 30 caracteres caben en los arreglos fijos y distinguen mayúsculas.

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md), con tiempo solo por debajo de 1024 KB y referencia/tolerancia de ticks prescritas para 1–10 rivales del compilador exacto. Antes de seleccionar el grupo se excluyen rivales más rápidos que 0.015 s; solo nuestros tiempos menores se normalizan a 0.015 s. Las versiones sencillas distintas necesitan corrección y se conservan aunque solo la optimizada cubra el conjunto rápido.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2002_implementation.cpp](2002_implementation.cpp) | G++ 13.2 x64 | implementation | O(n L) expected | AC | 0.015 s | 516 KB | 11292443 |
| [2002_implementation.go](2002_implementation.go) | Go 1.14 x64 | implementation | O(n L) expected | AC | 0.046 s | 1124 KB | 11292444 |
| [2002_implementation.java](2002_implementation.java) | Java 1.8 | implementation | O(n L) expected | AC | 0.140 s | 664 KB | 11303527 |
| [2002_implementation.py](2002_implementation.py) | Python 3.12 x64 | implementation | O(n L) expected | AC | 0.093 s | 576 KB | 11292445 |
| [2002_implementation.rs](2002_implementation.rs) | Rust 1.75 x64 | implementation | O(n L) expected | AC | 0.046 s | 460 KB | 11292448 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2002_implementation_optimized.cpp](2002_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n L) expected | AC | 0.015 s | 212 KB | 11303656 |
| [2002_implementation_optimized.go](2002_implementation_optimized.go) | Go 1.14 x64 | implementation | O(n L) expected | AC | 0.015 s | 936 KB | 11303790 |
| [2002_implementation_optimized.java](2002_implementation_optimized.java) | Java 1.8 | implementation | O(n) expected | AC | 0.109 s | 640 KB | 11325028 |
| [2002_implementation_optimized.py](2002_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I + O) expected time; O(I + O + A) storage | AC | 0.062 s | 808 KB | 11335706 |
| [2002_implementation_optimized.rs](2002_implementation_optimized.rs) | Rust 1.75 x64 | implementation | Expected O(I+O) time; O(A+T) space | AC | 0.015 s | 280 KB | 11325537 |
