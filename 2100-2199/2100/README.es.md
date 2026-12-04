# 2100. Contar los invitados y evitar el trece

[Timus 2100](https://acm.timus.ru/problem.aspx?space=1&num=2100) · dificultad 29 · implementation

Problema original de Alexey Danilyuk, del Campeonato Juvenil de la UrFU 2016.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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

## Solución

Se empieza por los dos anfitriones, se suma 2 por cada respuesta que
termina en `+one` y 1 por las demás, se convierte 13 en 14 y se
multiplica por 100.

El primer ejemplo propio tiene cuatro amigos solos y dos anfitriones:600. El segundo tiene ocho amigos, tres acompañantes y dos anfitriones:13 antes del maniquí,14 plazas pagadas después y 1400.

Sea I el número de bytes de entrada y T la longitud máxima de línea/token. Todas las versiones leen en O(I), también O(n) con respuestas acotadas, y mantienen un contador constante. Rust sencillo conserva todo read_to_string: espacio auxiliar O(I). Ambos Python leen por líneas, O(T); C++ y Go sencillos guardan un token, O(T). Scanner de Java sencillo tiene cota conservadora O(I) para el búfer, constante con entrada corta normal. C++/Go/Java/Rust optimizados usan búferes fijos, O(1) auxiliar. Respuestas canónicas≤24 hacen constantes las cotas de línea/token. Máximo 42 plazas y 4200; el maniquí cambia 13 por 14 sin aumentar ese máximo.

## Soluciones optimizadas

La solución optimizada en C++ lee las respuestas con `scanf` en un búfer de 25 bytes en lugar de `iostream` y cuenta las que contienen `+`, porque solo lo tiene una respuesta que termina en `+one`.

La solución optimizada en Java lee la entrada en bloques de 1 KB y, como la de C++, cuenta byte a byte los signos `+` de las respuestas en lugar de usar `Scanner` y cadenas.

**Python.** Lee las invitaciones línea por línea desde un búfer de bytes y cuenta los acompañantes por el sufijo de cada línea, sin conservar todas las respuestas.

**Rust.** Las invitaciones se leen como flujo acotado y solo se guarda el sufijo de cuatro bytes para detectar +one. No se conserva la entrada completa ni cadenas de invitación; no cambia el recuento. Recorre las secuencias de dígitos dentro del bloque actual, manteniendo local el cursor hasta el límite del token o bloque; así evita una llamada de lectura por dígito. La acumulación negativa admite el mínimo con signo sin decidir el signo en cada dígito; conserva EOF y signos opcionales.

Go optimizado recorre los tokens de invitación byte a byte y cuenta signos más. Equivale a comprobar +one porque el nombre solo contiene letras latinas y no se permiten otros sufijos.

## Notas por lenguaje

C++ usa array 25 bytes incluido cero final y scanf `%24s`; contar signos más equivale al sufijo solo porque los nombres son letras latinas y la única opción es+one. Go escanea n tokens con bufio.Reader 256 bytes; Java rellena un búfer 1024. Python usa buffered readline y generador perezoso de pruebas de sufijo, no una lista completa. Rust usa búfer native-read 4096, sufijo circular 4 y salida 64 bytes; el coste requiere como máximo 4 dígitos y salto. EOF termina el último token; native-write avanza hasta escribir todo (manejo de escrituras cortas/errores comprobado por inspección, sin inyectar fallos I/O). Máxima entrada canónica 503 bytes LF o 524 CRLF; los lectores de flujo admiten recargas.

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
