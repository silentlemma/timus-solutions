# 1876. Peor tiempo al procesar dos tipos de piezas

[Timus 1876](https://acm.timus.ru/problem.aspx?space=1&num=1876) · dificultad 55 · math

Problema original de Mikhail Rubinchik, del Concurso Regional de Programación por Equipos de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que llenar 40 posiciones izquierdas y 40 derechas con a piezas izquierdas y b derechas disponibles, extraídas en un orden arbitrario. Se llenan primero las posiciones izquierdas y después las derechas que sigan vacías. Cada extracción cuesta un segundo. Una pieza del tipo de la fase ocupa inmediatamente la siguiente posición correspondiente libre. Una pieza del otro tipo cuesta un segundo adicional: ocupa una posición de su tipo si queda alguna libre y, en caso contrario, se descarta. El proceso termina cuando ambos grupos están completos. Halle el mayor tiempo posible.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Una línea con enteros a y b (40≤a,b≤100), cantidades disponibles de piezas izquierdas y derechas.

## Salida

El número de segundos en el peor caso.

## Evaluación

El manifiesto compara tokens: exige exactamente un entero. Ignora blancos exteriores, pero no tokens extra, ceros iniciales, signo más o sufijo decimal distintos del texto esperado. La suite contiene diez casos guardados y cuatro entradas generadas; el ejecutor usa respuestas guardadas y la fórmula C++ básica declarada como referencia de los casos generados. El método separado de estados de abajo explica una validación independiente y no es una etapa adicional del ejecutor.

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

Un método independiente usa un grafo acíclico de cantidades ya extraídas en vez de permutaciones factoriales de piezas individuales. Cada arista extrae una pieza izquierda o derecha por un segundo, más otro si corresponde al lado incorrecto de la fase; se detiene al llenar ambos grupos de 40 posiciones. Calcular el camino más largo y reconstruirlo para cada par válido cubriría todos los patrones distinguibles sin listar permutaciones individuales. Se describe el método, no un informe exhaustivo ejecutado por la suite.

La fórmula, dos valores acotados y salida 120..240 requieren O(1) estado aritmético. Contando I bytes, el análisis tarda O(I), como indican las tablas. Python básico guarda una línea, Python compacto lee/divide toda la entrada binaria y Rust básico conserva String y vector de dos números: O(I) de entrada. Java Scanner tiene cota segura O(I) de búfer. C++/Go usan conversión acotada, Java compacto lee System.in byte a byte y Rust compacto usa 4096 bytes de entrada y 64 de salida fijos: espacio auxiliar O(1) para los dos enteros. Ninguna solución enumera órdenes en ejecución.

## Soluciones optimizadas

Python optimizado conserva max(2*b+40,2*a+39), pero lee y divide toda la entrada binaria en lugar de input(). Sigue reteniendo O(I) bytes y termina normalmente, sin os._exit ni tabla de respuestas.

Java sustituye Scanner por análisis entero byte a byte desde System.in, conservando la fórmula y println. Rust compacto usa entrada/salida nativa, conserva números parciales entre recargas de 4096 bytes y escribe cifras mediante un arreglo fijo de 64 bytes. Aquí los conteos son positivos, de 40 a 100, y bastan tres cifras y un salto. En Unix reintenta interrupciones y completa escrituras parciales; en Windows configura los descriptores 0 y 1 en modo binario.

## Notas por lenguaje

Todas las versiones usan la misma fórmula constante probada; solo cambian análisis, búferes y formato. C++, Go y Rust básicos ya cumplen y cubren familias sin copias idénticas. Java/Python básicos quedan didácticos y los compactos distintos aportan cobertura. Existe una única [meta de clasificación](../../RATING_CRITERIA.md), no una meta lingüística separada para marcadores: top 10 O top 15%, solo tiempo estrictamente bajo 1024 KB;1–10 exactos usan referencia primera/segunda/tercera indicada,15% y al menos un tick mostrado. Se excluyen tiempos ajenos inferiores a 0.015 s antes de elegir cohorte, declarando fallback antiguo si procede.

Los pares de las tablas registran menos tiempo y más memoria para Python optimizado. Una observación favorable no demuestra una aceleración general.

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
