# 2100. Contar los invitados y evitar el trece

[Timus 2100](https://acm.timus.ru/problem.aspx?space=1&num=2100) · dificultad 29 · implementation

Problema original de Alexey Danilyuk, del Campeonato Juvenil de la UrFU 2016.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales verificados.** Estos archivos revisados tienen Accepted propios con fuentes cotejadas: `2100_implementation_optimized.go` — #11334929, 0.031 s / 900 KB; `2100_parsing_optimized.rs` — #11334940, 0.031 s / 48 KB. Las tablas toman tiempo y memoria de una sola entrega indicada. Las comparaciones y posiciones marcadas como históricas se refieren a entregas anteriores y no sustituyen las tablas actuales. Se conservan las versiones básicas legibles.

**Comprobación de ranking actual con tablas guardadas.** Familias cubiertas: cpp, go, java, python, rust. Por debajo de 1024 KB se omite memoria; desde 1024 KB se comprueban ambas métricas. Se conservan las bases didácticas aunque sean lentas si otro archivo cubre el lenguaje.

## Tarea

Una pareja invita a n amigos; una respuesta `name+one` significa que el
amigo viene con su pareja. Todos se sientan a una mesa con los novios, y
si se sentaran exactamente 13, se añade un maniquí. Cada asiento cuesta
100 dólares. Imprimir el coste de la cena. Los límites son 1 segundo y
64 MB.

## Entrada

Primera línea: entero n, 1 ≤ n ≤ 20. Las siguientes n líneas contienen una respuesta `name[+one]`: nombre de hasta 20 letras latinas y sufijo literal opcional `+one` en minúsculas. Los dos anfitriones son adicionales; los acompañantes no pertenecen a los amigos invitados. Una respuesta tiene como máximo 24 caracteres.

## Salida

El coste en dólares.

## Evaluación

Evaluación local exacta: run_tests.same compara los textos COMPLETOS real y esperado tras rstrip(). Solo ignora el espacio blanco al final de toda la salida. Espacios iniciales, salida extra, espacios interiores y otra representación del entero siguen siendo significativos. Se imprime un entero; no hay tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
Ada
Boris
Cleo
Drew
```

Salida:

```
600
```

### Ejemplo 2

Entrada:

```
8
Eve+one
Faye
Gale+one
Hale
Ira
Juno
Kira+one
Liam
```

Salida:

```
1400
```

## Actualización de envíos aceptados

Archivos actualizados: [2100_parsing_optimized.rs](2100_parsing_optimized.rs). Las tablas de soluciones muestran los nuevos Accepted correspondientes exactamente al código fuente de estos archivos. Las mediciones y posiciones comparativas anteriores pertenecen a versiones previas y se conservan como datos históricos. La auditoría en caché confirma implementaciones que cumplen los criterios en todos los lenguajes disponibles. Se conservan las versiones didácticas por su claridad; si un mismo archivo cubre también la versión rápida, debe cumplir el criterio de rendimiento.

## Solución

Se empieza por los dos anfitriones, se suma 2 por cada respuesta que
termina en `+one` y 1 por las demás, se convierte 13 en 14 y se
multiplica por 100.

El primer ejemplo propio tiene cuatro amigos solos y dos anfitriones:600. El segundo tiene ocho amigos, tres acompañantes y dos anfitriones:13 antes del maniquí,14 plazas pagadas después y 1400.

Sea I el número de bytes de entrada y T la longitud máxima de línea/token. Todas las versiones leen en O(I), también O(n) con respuestas acotadas, y mantienen un contador constante. Rust sencillo conserva todo read_to_string: espacio auxiliar O(I). Ambos Python leen por líneas, O(T); C++ y Go sencillos guardan un token, O(T). Scanner de Java sencillo tiene cota conservadora O(I) para el búfer, constante con entrada corta normal. C++/Go/Java/Rust optimizados usan búferes fijos, O(1) auxiliar. Respuestas canónicas≤24 hacen constantes las cotas de línea/token. Máximo 42 plazas y 4200; el maniquí cambia 13 por 14 sin aumentar ese máximo.

## Soluciones optimizadas

La solución optimizada en C++ lee las respuestas con `scanf` en un búfer
de 25 bytes en lugar de `iostream` y cuenta las que contienen `+`,
porque solo lo tiene una respuesta que termina en `+one`: 128 KB en
lugar de 396 KB, con tiempo registrado0.015 s en lugar de0.031 s. Son mediciones individuales, no garantía de aceleración repetible.

La solución optimizada en Java lee la entrada en bloques de 1 KB y, como
la de C++, cuenta byte a byte los signos `+` de las respuestas en lugar
de usar `Scanner` y cadenas: 0.093 s en lugar de 0.140 s y 364 KB en
lugar de 1572 KB.

**Mediciones históricas.** Leer las invitaciones byte por byte y contar un acompañante al encontrar el signo más. El envío aceptado 11301849 tardó 0.031 s y usó 924 KB. La versión sencilla tardó 0.031 s y usó 1076 KB.

Leer las invitaciones desde un búfer de bytes y contar los acompañantes según el sufijo de cada línea. El envío aceptado 11324260 tardó 0.125 s y usó 264 KB. La versión sencilla tardó 0.078 s y usó 420 KB. El tiempo registrado es mayor que el de la versión sencilla.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2100_parsing_optimized.rs`. Las invitaciones se leen como flujo acotado y solo se guarda el sufijo de cuatro bytes para detectar +one. No se conserva la entrada completa ni cadenas de invitación; no cambia el recuento. Los dígitos completos se convierten dentro del bloque, manteniendo local el cursor hasta un límite. La acumulación negativa admite el mínimo con signo y evita una rama o llamada por dígito, conservando EOF y signos opcionales.

**Mediciones históricas.** Fuente histórica: Accepted #11329207 (Rust 1.75 x 64): **0.015 s / 56 KB**. Comparación archivada: `2100_implementation.rs` (Rust 1.75 x 64) — 0.046 s / 236 KB (#11294714). Fuente exacta de entonces:#11330238,0.031 s / 48 KB, como en la tabla; el tiempo anterior no corresponde a los bytes de entonces.

## Notas por lenguaje

C++ usa array 25 bytes incluido cero final y scanf `%24s`; contar signos más equivale al sufijo solo porque los nombres son letras latinas y la única opción es+one. Go escanea n tokens con bufio.Reader 256 bytes; Java rellena un búfer 1024. Python usa buffered readline y generador perezoso de pruebas de sufijo, no una lista completa. Rust usa búfer native-read 4096, sufijo circular 4 y salida 64 bytes; el coste requiere como máximo 4 dígitos y salto. EOF termina el último token; native-write avanza hasta escribir todo (manejo de escrituras cortas/errores comprobado por inspección, sin inyectar fallos I/O). Máxima entrada canónica 503 bytes LF o 524 CRLF; los lectores de flujo admiten recargas.

**Mediciones históricas.** [Criterios compartidos](../../RATING_CRITERIA.md): top 10 O top 15% ordinario;1–10 rivales del compilador EXACTO lo sustituyen por referencia 1/2/3,margen 15% y mínimo un tic. Nuestra memoria<1024 KB exime memoria; si no, ambas métricas. Excluir autor propio y tiempos externos bajo 0.015 s ANTES de cohorte; elevar nuestros menores tiempos. Sin primer puesto separado, porcentaje de mejora ni corteID. Caché:C++ rápido tiempo 1/455 pasa; Go tiempo 6/13 pasa con 924 KB exento (base 1076 KB necesita memoria 11/13 y falla). Java rápida tiempo 11/611 pasa top 15%, no top 10; base tiempo 393/611 y memoria 227/611 falla y sigue didáctica. Python base tiempo 6/549 con 420 KB cubre lenguaje; PyPy tiempo 506/549 con 264 KB falla tiempo, estrella conservada. Rust tiene 4 rivales EXACTOS 1.75:TERCERO#11193289 a 0.015 s/472 KB fija tope 0.031 s. Rápido de entonces 0.031 s/48 KB pasa; base 0.046 s/236 KB falla criterio sustituto aunque aparente puesto 5/5. No hace falta aprobación cualitativa ni rango inventado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2100_implementation.cpp](2100_implementation.cpp) | G++ 13.2 x64 | implementation | O(I) time; O(T) space | AC | 0.031 s | 396 KB | 11303533 |
| [2100_implementation.go](2100_implementation.go) | Go 1.14 x64 | implementation | O(I) time; O(T) space | AC | 0.031 s | 1076 KB | 11294707 |
| [2100_implementation.java](2100_implementation.java) | Java 1.8 | implementation | O(I) time; O(I) space | AC | 0.140 s | 1572 KB | 11303534 |
| [2100_implementation.py](2100_implementation.py) | Python 3.12 x64 | implementation | O(I) time; O(T) space | AC | 0.078 s | 420 KB | 11294708 |
| [2100_implementation.rs](2100_implementation.rs) | Rust 1.75 x64 | implementation | O(I) time; O(I) space | AC | 0.046 s | 236 KB | 11294714 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2100_implementation_optimized.cpp](2100_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I) time; O(1) space | AC | 0.015 s | 128 KB | 11303968 |
| [2100_implementation_optimized.java](2100_implementation_optimized.java) | Java 1.8 | implementation | O(I) time; O(1) space | AC | 0.093 s | 364 KB | 11303969 |
| [2100_implementation_optimized.go](2100_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I) time; O(1) space | AC | 0.031 s | 900 KB | 11334929 |
| [2100_implementation_optimized.py](2100_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(I) time; O(T) space | AC | 0.125 s | 264 KB | 11324260 |
| [2100_parsing_optimized.rs](2100_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(I) time; O(1) space | AC | 0.031 s | 48 KB | 11334940 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
