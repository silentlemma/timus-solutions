# 2012. Doce Tareas Antes del Límite

[Timus 2012](https://acm.timus.ru/problem.aspx?space=1&num=2012) · dificultad 17 · math

Problema original de Alexander Ipatov, preparado por Olga Soboleva, de la subregión oriental del NEERC 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Una sesión de cinco horas contiene doce tareas. Durante la primera hora
se terminan exactamente `f`. Aunque se acaben antes, la tarea siguiente
comienza solo al terminar esa hora completa. Cada tarea restante ocupa
exactamente 45 minutos y se trabaja en secuencia. Decide si todas
terminan dentro de la sesión.

## Entrada

Un entero `f`, `1 ≤ f ≤ 11`. Tiempo límite 1 segundo, memoria 64 MB.

## Salida

Escribe `YES` en mayúsculas si el plan termina a tiempo, o `NO` en caso
contrario. La respuesta única se compara por tokens.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
8
```

```
YES
```

```
6
```

```
NO
```

Nuestros ejemplos usan f=8 y f=6. Tras ocho quedan cuatro tareas: terminan a los 60+45+45+45+45=240 minutos, antes de 300. Tras seis quedan seis y terminan en el minuto 330: NO. La suite comprueba independientemente cada f legal de 1 a 11 exactamente una vez.

## Solución

La primera hora ocupa 60 minutos, y las 12 − f tareas restantes 45
minutos cada una, una tras otra. El plan cabe cuando
60 + 45 · (12 − f) ≤ 300, es decir, cuando f ≥ 7. `O(1)`.

Detalle: las tareas restantes empiezan solo después de la primera hora
completa, aunque las primeras f se terminen antes.

## Soluciones optimizadas

`2012_math_optimized.py`. Conserva el test exacto O(1), 60+(12−F)*45<=300. Convierte el texto decimal leído de sys.stdin.buffer en un entero, imprime el mismo YES/NO, vacía explícitamente y llama a os._exit(0) para omitir la limpieza del intérprete. Los tiempos Accepted emparejados siguientes son observaciones individuales separadas por un tick mostrado, no demuestran una aceleración causal repetible. Es un cambio de E/S y salida, no un nuevo atajo matemático. La revisión actual solo añade un comentario sobre vaciar antes de salir; código ejecutable y base intactos.

Accepted histórico exacto CPython 3.12 x64 #11327060: 0.062 s / 592 KB. El grupo guardado el 20 de noviembre de 2026 de compiladores actuales Python da tiempo 13/812 y memoria 707/812; bajo 1024 KB solo se exige tiempo y el puesto 13 cumple el límite del 15% superior, 122. La revisión que solo añade comentario necesita su propio Accepted. Este párrafo y la tabla conservan mediciones de los bytes anteriores, no son un recibo del archivo revisado.

- `2012_math_optimized.py`: 0.062 s / 592 KB; base didáctica conservada `2012_math.py` (Python 3.12 x64): 0.078 s / 348 KB; cambio de tiempo -20.5%; cambio de memoria +70.1%.

Las soluciones optimizadas en C++ y Java comprueban la misma
desigualdad. C++ lee con `scanf` e imprime con `puts` en lugar de
`iostream`: 116 KB en lugar de 380 KB, con el mismo tiempo. Java analiza
el número a mano desde `System.in` en lugar de usar `Scanner`: 0.078 s
en lugar de 0.125 s y 432 KB en lugar de 1532 KB.

La solución optimizada en Rust escribe la respuesta como bytes en una
sola llamada en lugar de usar `println!`: 0.015 s en lugar de 0.046 s y
220 KB en lugar de 236 KB.

## Notas por lenguaje

Todos comprueban la misma desigualdad. Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): normalmente diez primeros o 15% superior, sustituidos por referencia y tolerancia prescritas con 1–10 rivales del compilador exacto; nuestra memoria inferior a 1024 KB queda exenta. Se excluyen tiempos ajenos inferiores a 0.015 s antes de contar/seleccionar; solo se normalizan nuestros tiempos inferiores. Se conservan las bases correctas y significativas.

Go optimizado usa bufio.Reader de 64 bytes y análisis decimal directo de bytes en lugar de fmt.Fscan. El Accepted histórico optimizado #11301767 (0.015 s / 904 KB) se empareja con base #11292501 (0.015 s / 1080 KB); son costes observados, no prueba de aceleración. El fuente actual solo añade un comentario que explica el lector y requiere su propio Accepted. Las filas antiguas Python y Go siguen siendo históricas hasta recibir nuevos recibos de los bytes definitivos con comentarios.

Cálculo matemático y estado numérico O(1). Analizar I bytes aún cuesta O(I); Python lee todos los bytes y Rust todo el String, por lo que relleno de espacios puede retener O(I) texto. Los lectores formateados o de bytes C++/Java/Go procesan el mismo f decimal acotado. No mezclar tiempo de un envío con memoria de otro.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2012_math.cpp](2012_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 380 KB | 11292500 |
| [2012_math.go](2012_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1080 KB | 11292501 |
| [2012_math.java](2012_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1532 KB | 11303528 |
| [2012_math.py](2012_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 348 KB | 11292502 |
| [2012_math.rs](2012_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 236 KB | 11292505 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2012_math_optimized.cpp](2012_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 116 KB | 11303657 |
| [2012_math_optimized.java](2012_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 432 KB | 11303529 |
| [2012_math_optimized.rs](2012_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 220 KB | 11303792 |
| [2012_math_optimized.go](2012_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 892 KB | 11333014 |
| [2012_math_optimized.py](2012_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 584 KB | 11333472 |
