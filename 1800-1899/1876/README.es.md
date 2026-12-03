# 1876. Peor tiempo al procesar dos tipos de piezas

[Timus 1876](https://acm.timus.ru/problem.aspx?space=1&num=1876) · dificultad 55 · math

Problema original de Mikhail Rubinchik, del Concurso Regional de Programación por Equipos de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1876_parsing_optimized.rs` — #11335669, 0.046 s / 44 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Hay que llenar 40 posiciones izquierdas y 40 derechas con a piezas izquierdas y b derechas disponibles, extraídas en un orden arbitrario. Se llenan primero las posiciones izquierdas y después las derechas que sigan vacías. Cada extracción cuesta un segundo. Una pieza del tipo de la fase ocupa inmediatamente la siguiente posición correspondiente libre. Una pieza del otro tipo cuesta un segundo adicional: ocupa una posición de su tipo si queda alguna libre y, en caso contrario, se descarta. El proceso termina cuando ambos grupos están completos. Halle el mayor tiempo posible.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Una línea con enteros a y b (40≤a,b≤100), cantidades disponibles de piezas izquierdas y derechas.

## Salida

El número de segundos en el peor caso.

## Evaluación

El manifiesto usa tokens: compara literalmente los tokens separados por blancos. Se requiere un entero; blancos extremos o finales de línea pueden variar, pero no son equivalentes un token extra, cero inicial, signo más o sufijo decimal. Una exploración independiente de estados reconstruye el peor coste y un orden realizable para cada una de 61²=3721 entradas, y valida las respuestas fijas y generadas contra ese modelo, no contra otra copia de la fórmula.

## Ejemplos

### Ejemplo 1

Entrada:

```
42 40
```

Salida:

```
123
```

## Solución

Supongamos que salen k piezas derechas mientras se calzan las posiciones
izquierdas; la fase izquierda cuesta 40 + 2 k segundos. Si k ≥ 40, todas
las posiciones derechas ya están ocupadas y la fase derecha queda vacía. El
peor caso así saca primero las b derechas: 2 b + 40 segundos. Si k < 40,
la fase derecha puede sacar primero las a − 40 izquierdas sobrantes, a
dos segundos cada una, y después las 40 − k derechas que faltan. El
total es 2 a + k, máximo con k = 39: 2 a + 39. La respuesta es
max(2 b + 40, 2 a + 39). `O(1)`.

Nuestro a=42,b=40 da max(120,123)=123. Un peor orden:39 derechas,40 izquierdas,2 izquierdas sobrantes y la última derecha,78+40+4+1=123 segundos.

Trampas:

- entre los órdenes que dejan alguna posición derecha vacía tras la fase izquierda, el peor tiene k=39; compite con la rama separada k≥40;
- cuando todas las posiciones derechas están ocupadas, tras la fase
  izquierda no pasa nada más;
- con a = 41 y b = 40 ya gana el segundo caso: 121 frente a 120.

La validación independiente usa un grafo acíclico de cantidades ya sacadas, no permutaciones factoriales de piezas individuales. Una arista toma izquierda o derecha por un segundo, más otro si es el lado incorrecto para la fase actual; se detiene cuando ambos grupos de 40 posiciones están calzados. Caminos más largos y secuencias reconstruidas cubren cada entrada, considerando todo patrón distinguible izquierda/derecha sin afirmar que se enumeró cada permutación.

La fórmula, dos valores acotados y salida 120..240 requieren O(1) estado aritmético. Contando I bytes, el análisis tarda O(I), como indican las tablas. Python básico guarda una línea, Python compacto lee/divide toda la entrada binaria y Rust básico conserva String y vector de dos números: O(I) de entrada. Java Scanner tiene cota segura O(I) de búfer. C++/Go usan conversión acotada, Java compacto lee System.in byte a byte y Rust compacto usa 4096 bytes de entrada y 64 de salida fijos: espacio auxiliar O(1) para los dos enteros. Ninguna solución enumera órdenes en ejecución.

## Soluciones optimizadas

Python compacto conserva max(2*b+40,2*a+39), pero main usa sys.stdin.buffer.read().split() en lugar de input(). Sigue reteniendo O(I) entrada y termina normalmente, sin os._exit ni tabla. Accepted exacto 11302133 es 0.078 s/404 KB; base 11291001 es 0.093 s/376 KB, por lo que el par elegido es más rápido pero algo mayor. Rankings históricos no son nuevo envío ni garantía portátil.

Java sustituye Scanner por análisis directo byte a byte de System.in, manteniendo fórmula y println:0.140 s/1600 KB→0.109 s/412 KB. Rust nativo llama al entorno C de la plataforma, conserva números parciales entre recargas de 4096 bytes y emite dígitos desde 64 bytes en pila. Su iterador general admite signos/EOF, pero aquí solo se dan positivos 40..100. La salida tiene hasta tres dígitos y salto. Unix reintenta Interrupted y termina escrituras parciales; Windows configura descriptores 0/1 binarios.

El envío Rust actual del código exacto es #11335669, 0.046 s / 44 KB, como indica la tabla actual. Los anteriores #11330237 (0.031 s / 48 KB) y #11329209 (0.031 s / 44 KB) son mediciones históricas de fuentes anteriores. Rust básico conservado #11303803 tiene 0.046 s / 232 KB. Esta iteración solo corrige el comentario del búfer de salida del fuente Rust enviado; conserva su algoritmo ejecutable y los demás comentarios útiles.

## Notas por lenguaje

Todas las versiones usan la misma fórmula constante probada; solo cambian análisis, búferes y formato. C++, Go y Rust básicos ya cumplen y cubren familias sin copias idénticas. Java/Python básicos quedan didácticos y los compactos distintos aportan cobertura. Existe una única [meta de clasificación](../../RATING_CRITERIA.md), no una meta lingüística separada para marcadores: top 10 O top 15%, solo tiempo estrictamente bajo 1024 KB;1–10 exactos usan referencia primera/segunda/tercera indicada,15% y al menos un tick mostrado. Se excluyen tiempos ajenos inferiores a 0.015 s antes de elegir cohorte, declarando fallback antiguo si procede.

Caché C++ tiene 203 actuales: tiempo 1/204 a 128 KB pasa. Go dos exactos, segundo 10413440 a 0.031 s/1048 KB da 0.046 s/1205.20 KB; base 0.031 s/1076 KB pasa ambas, no hace falta copia Go. Java 287 actuales: base tiempo 182/288 memoria 132/288 falla, compacto tiempo 19/288 a 412 KB pasa top 15% solo tiempo.

**Mediciones históricas anteriores al reenvío de comentarios.** Python tiene 78 CPython exactos entre 113 rivales familiares actuales. Regla ordinaria: base tiempo 27/114 falla top 10/15%, compacto tiempo 1/114 a 404 KB pasa; memoria 48/114 no cuenta bajo 1024 KB, sin meta separada de primera memoria. Rust tiene un exacto 10673886 a 0.031 s/224 KB, límite por tick 0.046 s; base 0.046 s/232 KB y compacto 0.031 s/48 KB pasan solo tiempo. Compilador/Accepted/tiempo/memoria pertenecen a cada fuente, las cohortes guardadas no se presentan como nuevo corte calendario.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1876_math.cpp](1876_math.cpp) | G++ 13.2 x64 | math | O(I) | AC | 0.015 s | 128 KB | 11303802 |
| [1876_math.go](1876_math.go) | Go 1.14 x64 | math | O(I) | AC | 0.031 s | 1076 KB | 11290999 |
| [1876_math.java](1876_math.java) | Java 1.8 | math | O(I) | AC | 0.140 s | 1600 KB | 11291002 |
| [1876_math.py](1876_math.py) | Python 3.12 x64 | math | O(I) | AC | 0.093 s | 376 KB | 11291001 |
| [1876_math.rs](1876_math.rs) | Rust 1.75 x64 | math | O(I) | AC | 0.046 s | 232 KB | 11303803 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1876_math_optimized.java](1876_math_optimized.java) | Java 1.8 | math | O(I) | AC | 0.109 s | 412 KB | 11303781 |
| [1876_math_optimized.py](1876_math_optimized.py) | Python 3.12 x64 | math | O(I) | AC | 0.078 s | 404 KB | 11302133 |
| [1876_parsing_optimized.rs](1876_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(I) | AC | 0.046 s | 44 KB | 11335669 |
