# 1860. Fiborial

[Timus 1860](https://acm.timus.ru/problem.aspx?space=1&num=1860) · dificultad 469 · number_theory

Problema original de Denis Dublennykh (idea de Grigoriy Nazarov), del Ural SU Team.GOV Contest en la sesión de verano de Petrozavodsk, agosto de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Sean F₀ = F₁ = 1 y Fᵢ = i·Fᵢ₋₁·Fᵢ₋₂. Hallar el número de divisores de
Fₙ módulo 10⁹ + 7.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

n (1 ≤ n ≤ 10⁶).

## Salida

El número de divisores de Fₙ módulo 10⁹ + 7.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
```

Salida:

```
36
```

## Solución

Sea f(0)=0, f(1)=1 la sucesión de Fibonacci ordinaria. Para k≥2, el factor k aparece una vez en F_k y F_(k+1), y después sigue esa recurrencia. Por tanto F_n=product(k^f(n-k+1), k=1..n); k=1 no aporta factores primos. Para cada primo p, e_p=sum(v_p(k) f(n-k+1)). Como v_p(k) cuenta las potencias p^a que dividen k, se suman los pesos de los múltiplos de cada potencia prima. Los divisores son product(e_p+1) módulo M=10^9+7. Se pueden reducir también los exponentes: después solo se usan sumas y productos de residuos.

Se criban primos, calculan residuos Fibonacci y suman progresiones. El total de términos sum_p sum_a floor(n/p^a)=O(n log log n); el preprocesamiento tiene la misma cota. Para n pequeño se entiende log log como mínimo constante. Tiempo O(n log log n), espacio auxiliar O(n) en todos los puertos. C++/Go/Java/Rust sencillos conservan dos secuencias de 64 bits y marcas; Python sencillo conserva dos listas de referencias a enteros, bytearray y cortes temporales. Esos cortes cuestan O(n) de memoria máxima, no O(1). Leer I bytes añade O(I) de tiempo; Python/Rust que leen todo retienen O(I) adicional. La entrada canónica es un entero de hasta siete dígitos.

Ejemplo propio: F_2=2, F_3=6, F_4=48, F_5=1440=2^5·3^2·5, con 6·3·2=36 divisores. Para n=1, el producto vacío es 1. Las potencias primas deben terminar sin desbordamiento al superar n; las cotas caben en64 bits. Los Accepted Python son PyPy3.10, sin afirmar igual rendimiento en CPython.

## Soluciones optimizadas

C++, Go y Rust conservan un solo arreglo uint32 Fibonacci: weight(k)=fib[n-k+1]. Dos residuos suman como máximo 2(M-1)=2000000012<2^31; basta una resta condicional. Para impar p, el índice de bit es p/2: byte (p/2)/8, posición (p/2)%8. Se trata 2 aparte y se marcan solo múltiplos impares desde p² con paso 2p. La cantidad de bytes floor((floor(n/2)+8)/8) cubre el último índice y ronda n/16.

Para un primo p, TODAS sus potencias suman sum_a floor(n/p^a)≤n/(p-1)≤n términos. Cada peso es menor que M, así que el exponente uint64 sin reducir es menor que nM≤1000000007000000<2^63. Reducir una vez por primo es seguro. El producto de respuesta es como máximo(M-1)M<2^63. Se comprueba power>n/p antes de multiplicar y p≤n/p al cribar. Esto justifica compresión y módulo diferido; tiempo O(n log log n), espacio O(n).

Java compacto usa un solo int[] pero criba boolean[] completa, no bits de impares. Las sumas long se reducen tras cada potencia prima. Python compacto usa array("I"), invierte in situ y elimina el cero final: weight[k]=f(n-k+1). Bytearray y cortes temporales siguen en O(n); los residuos caben en unsigned int del entorno x64 aceptado. Ambos Python usan el mismo algoritmo matemático. El proceso compacto vacía stdout/stderr antes de os._exit(0); evitar limpieza del intérprete no demuestra aceleración.

Pares históricos: C++0.031 s/15492 KB→0.031 s/3700 KB; Go0.046 s/18860 KB→0.031 s/4800 KB; Rust0.046 s/16684 KB→0.046 s/3888 KB; Java0.187 s/18412 KB→0.125 s/8368 KB; PyPy0.171 s/34140 KB→0.218 s/14116 KB. Python es menor pero más lento en estas ejecuciones; C++ y Rust empatan en tiempo. Se conservan sencillos. Tres compactos C++/Go/Rust solo añaden comentarios explicativos: los tokens ejecutables no cambian, pero las parejas de tabla son Accepted anteriores; faltan Accepted de los bytes finales.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md) para todos: diez primeros O 15% superior, solo tiempo bajo 1024 KB. Con1–10 rivales elegibles del compilador exacto se usa la referencia primera/segunda/tercera prescrita, margen 15% y al menos un tick temporal mostrado, en vez de puestos. Se excluyen tiempos ajenos menores de 0.015 s antes de elegir muestra; se declara la vuelta a compiladores históricos. No hay otra regla de primer puesto ni mejora 30%.

La muestra C++ actual guardada tiene 45 rivales: sencillo tiempo 1/46 pero memoria 31/46 falla objetivo rápido; compacto histórico1/46 y2/46 pasa. Java tiene 15 rivales: sencillo tiempo 3/16, memoria 14/16 falla; compacto 3/16 y5/16 pasa. El Java sencillo se conserva por claridad, sin afirmar que cubre rápidos. PyPy tiene dos rivales exactos: segunda referencia 10598544 de 0.406 s/18108 KB, límites 0.46690 s/20824.20 KB. Sencillo0.171 s/34140 KB falla memoria; compacto 0.218 s/14116 KB pasa ambas. Todas estas memorias superan1024 KB y cuentan.

Go carece de rivales actuales: se compara con uno Go1.3, ambos dentro de diez primeros ordinarios. Rust recurre a dos Rust1.58 x64, ambos dentro de diez primeros. Esos compiladores antiguos no prueban velocidad en el actual. Los compactos C++/Go/Rust con nuevos comentarios esperan Accepted final; sencillos Go/Rust y compactos Java/Python intactos mantienen cobertura verificada. Se conservan IDs y parejas de métricas de la misma ejecución; no se transfieren a bytes nuevos.

Go compacto usa 32 bytes de entrada/64 de salida: caben siete dígitos de entrada y hasta diez de respuesta; recarga al encontrar espacios. Rust getchar/putchar retorna normalmente y vacía salida C, preservando comentarios de seguridad. Java lee un entero mediante búfer de 1024 bytes; main no usa su ayudante genérico de salida. Ambos Python y Rust sencillo leen toda la entrada. Los arreglos dominan memoria en todos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1860_number_theory.cpp](1860_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.031 s | 15492 KB | 11325590 |
| [1860_number_theory.go](1860_number_theory.go) | Go 1.14 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.046 s | 18860 KB | 11290853 |
| [1860_number_theory.java](1860_number_theory.java) | Java 1.8 | number_theory | O(n log log n) time; O(n) space | AC | 0.187 s | 18412 KB | 11325560 |
| [1860_number_theory.py](1860_number_theory.py) | PyPy 3.10 x64 | number_theory | O(n log log n) time; O(n+I) space | AC | 0.171 s | 34140 KB | 11325600 |
| [1860_number_theory.rs](1860_number_theory.rs) | Rust 1.75 x64 | number_theory | O(n log log n) time; O(n+I) space | AC | 0.046 s | 16684 KB | 11325614 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1860_number_theory_optimized.cpp](1860_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.015 s | 3708 KB | 11333978 |
| [1860_number_theory_optimized.go](1860_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.031 s | 4836 KB | 11333372 |
| [1860_number_theory_optimized.rs](1860_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(n log log n) time; O(n) space | AC | 0.015 s | 3884 KB | 11333980 |
| [1860_number_theory_optimized.java](1860_number_theory_optimized.java) | Java 1.8 | number_theory | O(n log log n) time; O(n) space | AC | 0.125 s | 8368 KB | 11325040 |
| [1860_number_theory_optimized.py](1860_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(n log log n) time; O(n+I) space | AC | 0.218 s | 14116 KB | 11328686 |
