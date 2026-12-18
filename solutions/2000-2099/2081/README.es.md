# 2081. Tiempos decrecientes tras un visor averiado

[Timus 2081](https://acm.timus.ru/problem.aspx?space=1&num=2081) · dificultad 721 · greedy

Problema original de Pavel Egorov, preparado por Ivan Burmistrov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un temporizador muestra MM:SS en un visor de siete segmentos dibujado
con `_`, `|` y `.`, pero algunos segmentos encendidos pueden no verse
(un segmento visible siempre es correcto). Dadas n lecturas, recuperar
tiempos de 00:00 a 59:59, estrictamente decrecientes y coherentes con
cada lectura. Se acepta cualquier respuesta válida. Los límites son
2 segundos y 256 MB.

## Entrada

La primera línea contiene 1 ≤ n ≤ 100. Siguen n pantallas de tres líneas de exactamente 17 caracteres. Numerando columnas desde 1, los minutos ocupan 1–3 y 5–7, y los segundos 11–13 y 15–17. La columna 9 lleva `*` en las filas 2 y 3; las demás posiciones separadoras son puntos. La tabla define los diez dígitos completos (las etiquetas de fila son explicativas). Un segmento encendido `_` o `|` averiado se sustituye por `.`, y un punto original permanece. Se garantiza una secuencia válida estrictamente decreciente entre 00:00 y 59:59.

| Dígito | Fila 1 | Fila 2 | Fila 3 |
|---|---|---|---|
| 0 | `._.` | `|.|` | `|_|` |
| 1 | `...` | `..|` | `..|` |
| 2 | `._.` | `._|` | `|_.` |
| 3 | `._.` | `._|` | `._|` |
| 4 | `...` | `|_|` | `..|` |
| 5 | `._.` | `|_.` | `._|` |
| 6 | `._.` | `|_.` | `|_|` |
| 7 | `._.` | `..|` | `..|` |
| 8 | `._.` | `|_|` | `|_|` |
| 9 | `._.` | `|_|` | `._|` |

## Salida

n líneas MM:SS.

## Evaluación

El checker local exige exactamente n líneas no vacías, cada una sin espacios y conforme a `[0-5][0-9]:[0-5][0-9]`; comprueba descenso estricto y todos los segmentos visibles. Acepta LF, CRLF y ausencia del salto final; rechaza líneas vacías, varios tiempos por línea y salida extra. Valida cualquier respuesta factible sin leer la salida de referencia ni exigir la respuesta voraz.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
.................
..|...|.*...|...|
..|...|.*...|...|
.................
..|...|.*...|...|
..|...|.*...|...|
.................
..|...|.*...|...|
..|...|.*...|...|
```

Salida:

```
11:19
11:18
11:17
```

## Solución

Un dígito encaja en una celda si cada carácter visible coincide con el
del dígito en ese lugar. Para cada lectura las cuatro celdas dan una
tabla de dígitos que encajan. Recorriendo las lecturas en orden, se toma
el mayor tiempo que encaja y queda por debajo de la respuesta anterior,
bajando desde ella.

Esto nunca falla si existe alguna respuesta: por inducción el valor
voraz de cada lectura es al menos el de esa respuesta, porque el valor
de la respuesta encaja y está por debajo de su valor anterior, que es a
lo sumo el valor voraz anterior.

El recorrido nunca vuelve a comprobar el mismo segundo: la lectura siguiente empieza uno por debajo de la respuesta anterior. En TOTAL hay como máximo 3600 candidatos, más trabajo constante de comparar dígitos por lectura. Para I bytes de entrada, tiempo O(I + n + 3600), por tanto O(n) con ancho y rango temporales fijos. C++ y Go procesan entrada/salida por flujo con espacio O(1); Java conserva salida O(n), Python/Rust toda la entrada y salida, espacio O(I + n). Se incluyen los búferes, no solo la tabla de dígitos.

En el ejemplo propio las tres pantallas muestran 11:11. La respuesta 11:19, 11:18, 11:17 es válida: sus dígitos contienen todos los segmentos visibles. El voraz puede imprimir 49:49, 49:48, 49:47. Imágenes iguales no implican tiempos reales iguales.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321978 · Java 1.8 №11321972 · Python 3.12 x64 №11321979 · Rust 1.75 x64 №11321974 · Go 1.14 x64 №11322308.

## Soluciones optimizadas

`2081_bitmask_optimized.java`. Conserva máscaras exactas de 60 bits para minutos/segundos y la elección voraz del mayor tiempo bajo el límite. Lee pantallas de ancho fijo como bytes, sin reader, cadenas decodificadas ni recodificación; cada respuesta ocupa seis bytes. No cambian factibilidad ni orden decreciente. Para R pantallas: O(R) tiempo y salida O(R), máscaras/búfer constantes. Conserva la anterior implementación bitmask y la didáctica.

Accepted de fuente exacto Java 1.8 #11326954: 0.125 s / 464 KB. Comparación guardada de Java actual, 2026-11-20: tiempo 10/17, memoria 1/17. Al usar menos de 1024 KB, la admisión estricta usa solo tiempo.

- `2081_bitmask_optimized.java`: 0.125 s / 464 KB; base didáctica conservada `2081_greedy.java`: 0.14 s / 2372 KB; cambio de tiempo -10.7%; cambio de memoria -80.4%.

Dos máscaras de bits representan por separado los minutos y los segundos posibles. El bit activo más alto da el mayor valor dentro del límite actual. Si el minuto actual no admite ningún segundo, se elige el minuto válido anterior y su mayor segundo.

Go 1.14 x64, envío 11322015. Tiempo 0,031 → 0,031 s, memoria 1128 → 928 KB.

Java 1.8, envío 11322017. Tiempo 0,14 → 0,156 s, memoria 2372 → 536 KB.

Rust asigna a cada patrón de celdas encendidas una máscara de dígitos y elige el mayor tiempo inferior a la lectura anterior. Rust 1.75 x64, envío 11323256. Tiempo 0,062 → 0,046 s, memoria 252 → 64 KB.

## Notas de los lenguajes

C++ conserva solo la lectura actual y escribe inmediatamente; Go sencillo usa lectura/escritura con búfer. Java sencillo usa Scanner, String.format y un StringBuilder completo. Python lee y divide toda la entrada y une respuestas; Rust sencillo conserva entrada y salida completas. Go optimizado usa conjuntos de 60 bits para minutos/segundos y escritor con búfer. Ambos Java optimizados conservan 6n caracteres/bytes de salida; el nuevo usa búfer de entrada de 4096 bytes y formato directo. Rust optimizado usa tabla de 512 máscaras calculada al compilar, consultas de bit más alto y envoltorios native read/write. Sus arrays de entrada/salida tienen 8192/600 bytes; la entrada máxima canónica con contador y CRLF ocupa 5705 bytes. Espacio blanco adicional puede activar un Vec O(I): espacio O(1) para entrada canónica y O(I) con relleno arbitrario, no constante sin condiciones. La regla voraz no cambia.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2081_greedy.cpp](2081_greedy.cpp) | G++ 13.2 x64 | greedy | O(I+n+3600) time; O(1) space | AC | 0.015 s | 372 KB | 11321978 |
| [2081_greedy.go](2081_greedy.go) | Go 1.14 x64 | greedy | O(I+n+3600) time; O(1) space | AC | 0.031 s | 1128 KB | 11322308 |
| [2081_greedy.java](2081_greedy.java) | Java 1.8 | greedy | O(I+n+3600) time; O(n) space | AC | 0.14 s | 2372 KB | 11321972 |
| [2081_greedy.py](2081_greedy.py) | Python 3.12 x64 | greedy | O(I+n+3600) time; O(I+n) space | AC | 0.109 s | 596 KB | 11321979 |
| [2081_greedy.rs](2081_greedy.rs) | Rust 1.75 x64 | greedy | O(I+n+3600) time; O(I+n) space | AC | 0.062 s | 252 KB | 11321974 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2081_bitmask.go](2081_bitmask.go) | Go 1.14 x64 | bitmask | O(I+n) time; O(1) space | AC | 0.031 s | 928 KB | 11322015 |
| [2081_bitmask_optimized.java](2081_bitmask_optimized.java) | Java 1.8 | bitmask | O(I+n) time; O(n) space | AC | 0.125 s | 464 KB | 11326954 |
| [2081_bitmask.java](2081_bitmask.java) \* | Java 1.8 | bitmask | O(I+n) time; O(n) space | AC | 0.156 s | 536 KB | 11322017 |
| [2081_bitmask.rs](2081_bitmask.rs) \* | Rust 1.75 x64 | bitmask | O(I+n) time; O(1) canonical / O(I) padded space | AC | 0.046 s | 64 KB | 11323256 |

\* Los [criterios comunes](../../RATING_CRITERIA.md) usan top 10 o top 15% en cohortes ordinarias; con 1–10 envíos externos del compilador exacto usan la referencia primera/segunda/tercera designada, margen del 15% y regla del tic. Se excluyen tiempos externos inferiores a 0.015 s; los propios menores se elevan a ese suelo al comparar. Con NUESTRA memoria inferior a 1024 KB solo se compara tiempo. C++ guardado: tiempo 1/22. Go tiene un rival exacto #10796212: 0.046 s / 1036 KB; límites 0.062 s / 1191.40 KB: ambas versiones pasan (solo la optimizada de 928 KB queda exenta de memoria). Python tiene cuatro rivales EXACTOS CPython; el tercero #11264215 es 0.265 s / 29596 KB, límite temporal 0.30475 s: nuestro 0.109 s / 596 KB pasa solo por tiempo. Java actual #11326954 pasa con tiempo 10/17; Java antiguo marcado es un incumplimiento numérico CONOCIDO: tiempo 13/17 pese a 536 KB. Rust no tiene rivales externos ni ampliando versiones: rango numérico DESCONOCIDO, con aprobación algorítmica individual independiente; no es un fallo medido. Se conservan ambos marcadores optimizados. Las versiones didácticas separadas requieren corrección, no admisión por velocidad. Los pares tiempo/memoria son ejecuciones individuales; un tic de diferencia o menos memoria no demuestra aceleración reproducible.
