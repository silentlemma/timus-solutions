# 1792. Corregir una palabra de siete bits con paridad

[Timus 1792](https://acm.timus.ru/problem.aspx?space=1&num=1792) · dificultad 84 · implementation

Problema original de Sofia Tekhazheva (preparado por Olga Soboleva), del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una palabra válida es d₁, d₂, d₃, d₄, p₁, p₂, p₃, con p₁=d₂⊕d₃⊕d₄, p₂=d₁⊕d₃⊕d₄ y p₃=d₁⊕d₂⊕d₄. Cada valor es 0 o 1 y ⊕ es XOR. Se cambió como máximo una posición de una palabra válida; recuperar la palabra a distancia de Hamming como máximo uno. Las ecuaciones fijan el orden de la figura original sin necesitarla.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

Una línea contiene siete enteros binarios (0 o 1) separados por espacios: los cuatro bits de datos y después los tres de paridad, en el orden indicado.

## Salida

Los siete bits de un código válido que difiera de la entrada en a lo
sumo un lugar.

## Evaluación

Exactamente siete tokens 0/1 canónicos en orden original. La palabra recuperada es única, así que se comparan tokens exactamente. Se ignoran espacios; tokens extra/ausentes, bits incorrectos, signos explícitos o ceros iniciales fallan si difieren del esperado. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
1 0 1 0 1 1 1
```

Salida:

```
1 0 1 0 1 0 1
```

### Ejemplo 2

Entrada:

```
0 1 1 0 0 1 1
```

Salida:

```
0 1 1 0 0 1 1
```

## Solución

Las bases prueban la palabra intacta y después siete inversiones individuales; un candidato es válido si cumple las tres ecuaciones. Python/Rust crean ocho listas/vectores candidatos; C++/Go/Java invierten y deshacen una posición. Para siete bits fijos, trabajo y estado lógicos O(1).

Numerando comprobaciones por bits 0, 1, 2 del síndrome, las columnas d₁, d₂, d₃, d₄, p₁, p₂, p₃ son 6, 5, 3, 7, 1, 2, 4: siete patrones no nulos distintos. Ni uno ni dos cambios preservan todas las comprobaciones; palabras válidas distintas difieren en al menos tres posiciones. Hay 16 palabras válidas con vecindarios disjuntos de radio uno, 8 palabras cada uno, cubriendo las 128 entradas. Cada entrada tiene una única respuesta a distancia≤1. La enumeración independiente de palabra más cercana verifica esto sin usar el decodificador por síndrome.

En el primer ejemplo propio solo p₂ cambia de 1 a 0, sin cambiar datos. La segunda palabra válida no uniforme queda intacta. No reordenar posiciones según otra disposición convencional de Hamming.

L es longitud física de entrada con espacios. Todo Python, Rust base y Go optimizado leen toda entrada: O(L) tiempo/espacio de entrada pese a lógica O(1). Las copias candidatas solo contienen ocho palabras de siete elementos. Las bases C++/Java/Go y versiones nativas por carácter/síndrome consumen incrementalmente con almacenamiento acotado, pero leer L bytes todavía tarda O(L). La respuesta contiene siete dígitos ASCII, seis espacios y un final de línea: 14 bytes con LF o 15 con CRLF. Los arreglos explícitos de bytes de Java y Python usan LF.

## Soluciones optimizadas

Se conservan cinco bases legibles y comentarios útiles. C++ y Java por caracteres mantienen ensayos de inversión. Java escribe14 bytes de respuesta y C++ compacto emite caracteres. Cambian E/S y espacio, no la regla correctora.

Rust usa siete bytes fijos y síndrome de tres bits, comparándolo con las columnas afectadas. getchar/putchar de C evitan guardar String completo y construir salida formateada.

La alternativa PyPy obtiene el síndrome de siete enteros, localiza columna, vacía stdout y llama os._exit(0). CPython empaquetado distinto guarda siete bits en un entero, cuenta paridad con máscaras e invierte la misma columna. restore devuelve14 bytes, escritos directamente antes de salir, sin búfer TextIO. Máscaras y siete columnas proceden de ecuaciones, no de respuestas tabuladas para128 entradas. La finalización no garantiza mejoras portables.

Go conserva inversiones y lee todo con ioutil.ReadAll, usando O(L) espacio de entrada intencionadamente. La conversión tipada de tokens y un búfer de salida con capacidad inicial de64 bytes sustituyen fmt; fastWord formatea temporalmente siete elementos fijos. Solo se escriben los14 bytes usados por la respuesta. El estado lógico es constante, no el almacenamiento físico.

## Notas por lenguaje

Aplicar [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% por familia, solo tiempo bajo 1024 KB; 1–10 rivales exactos usan referencia escasa y mayor límite relativo/de un tick. Excluir tiempos ajenos bajo 0.015 s. Sin regla separada de primer puesto o mejora 30%.

C++ básico aporta cobertura; la alternativa por caracteres sigue Accepted con asterisco. Java y Python usan alternativas conformes y conservan bases legibles; el decodificador PyPy separado sigue marcado. Memoria bajo el umbral común no exime tiempo. Métricas e identificadores exactos quedan en tablas.

Go alternativo cumple por tiempo bajo exención de memoria; su base falla memoria obligatoria. Rust no tiene rival actual y ambas versiones cumplen por rango ordinario con el respaldo histórico explícito de su familia. La regla de referencia exacta pequeña no se aplica a ese respaldo. Son auditorías guardadas, no rangos vivos ni admisión por ahorro.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1792_implementation.cpp](1792_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 396 KB | 11303512 |
| [1792_implementation.go](1792_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1168 KB | 11289857 |
| [1792_implementation.java](1792_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.156 s | 1604 KB | 11303513 |
| [1792_implementation.py](1792_implementation.py) | Python 3.12 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.093 s | 464 KB | 11303514 |
| [1792_implementation.rs](1792_implementation.rs) | Rust 1.75 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.046 s | 228 KB | 11303515 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1792_implementation_optimized.cpp](1792_implementation_optimized.cpp) \* | G++ 13.2 x64 | implementation | O(1) | AC | 0.031 s | 84 KB | 11303639 |
| [1792_implementation_optimized.java](1792_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 380 KB | 11303516 |
| [1792_bitmask.rs](1792_bitmask.rs) | Rust 1.75 x64 | bitmask | O(1) | AC | 0.046 s | 60 KB | 11324860 |
| [1792_bitmask.py](1792_bitmask.py) \* | PyPy 3.10 x64 | bitmask | O(1) logical work; O(L) input time/storage | AC | 0.171 s | 264 KB | 11338193 |
| [1792_bitmask_optimized.py](1792_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(1) logical work; O(L) input time/storage | AC | 0.078 s | 780 KB | 11335771 |
| [1792_implementation_optimized.go](1792_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.031 s | 988 KB | 11328650 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
