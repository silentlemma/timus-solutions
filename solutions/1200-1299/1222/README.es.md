# 1222. El mayor producto de números con una suma dada

[Timus 1222](https://acm.timus.ru/problem.aspx?space=1&num=1222) · dificultad 144 · math

Problema original del folclore, propuesto por Leonid Volkov, del séptimo concurso universitario de programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Para `1 ≤ N ≤ 3000`, descompón N en uno o más enteros positivos cuyo producto sea máximo. Imprime el producto exacto.

Límite de tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

`N`.

## Salida

El mayor producto.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
```

Salida:

```
12
```

## Solución

Para N≤3 conviene un solo sumando. Con N mayor, una parte k>4 se sustituye por 2 y k−2 mejorando el producto porque 2(k−2)>k; 4 se puede cambiar por dos 2 sin variación. Si hay un 1 y otra parte positiva k, unirlas conserva la suma y aumenta estrictamente su producto: 1·k = k < k+1. Por tanto una partición óptima con otra parte no contiene un 1. Por tanto usamos 2 y 3; tres 2 son peores que dos 3 porque 8<9, de modo que quedan como máximo dos 2. Usamos solo 3 con resto cero, un 2 con resto dos, o sustituimos un 3 y el 1 restante por 4 con resto uno.

Para N=3000 el resultado tiene como máximo 478 cifras, mucho más de 64 bits. La multiplicación repetida por un entero pequeño cuesta O(N²) operaciones de cifras conservadoramente y O(N) espacio vivo de resultado/salida, más espacio de biblioteca. La potencia incorporada puede usar multiplicaciones grandes sin repetir literalmente N operaciones. C++ compacto reserva un arreglo fijo de 1000 cifras.

Detalles: N=1 da 1; N=4 da 4; nunca dejamos el resto 1 como factor. El comprobador compara el texto decimal exacto, normalizando finales de línea e ignorando blancos finales. Las pruebas almacenadas y generadas cubren límites pequeños y la entrada máxima.

## Soluciones optimizadas

Java calcula la misma descomposición con miembros en base 10^9 y multiplicadores calculados al ejecutar de hasta 3^18, sin BigInteger. Cada intermedio long es menor que 10^9·3^18<2^63; los miembros inferiores se imprimen con nueve cifras. Rust también usa nueve cifras por miembro u32, multiplicando repetidamente por el entero pequeño tres: 3·(10^9−1)+2<2^32. Emite grupos rellenados sin un String decimal completo. Ambos conservan O(N²) trabajo conservador y O(N) almacenamiento del resultado. C++ sustituye el vector decimal creciente por 1000 cifras globales fijas. Son cambios de almacenamiento y constantes de la misma descomposición demostrada.

Las parejas de las tablas muestran igual tiempo y menos memoria en C++, menor tiempo y memoria en Java, e igual tiempo con menos memoria en Rust. El duplicado PyPy de potencia/salida directa, más lento, se preserva en privado con comentarios. Las tablas actuales verificadas por fuente son la referencia; ninguna revisión antigua o recibo pendiente se presenta como actual.

## Notas por lenguaje

La auditoría numérica admite ambos C++, Go y CPython básicos, Java compacto y ambos Rust. Java legible permanece aunque su recibo básico no alcanza la memoria objetivo. Se aplican los [criterios compartidos](../../RATING_CRITERIA.md), solo tiempo para memoria del candidato estrictamente menor que 1024 KB. Cada recibo verifica su fuente actual exacta; se conservan bases útiles y comentarios.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1222_math.cpp](1222_math.cpp) | G++ 13.2 x64 | math | O(N²) | AC | 0.015 s | 176 KB | 11331135 |
| [1222_math.go](1222_math.go) | Go 1.14 x64 | math | O(N²) | AC | 0.015 s | 1216 KB | 11331004 |
| [1222_math.java](1222_math.java) | Java 1.8 | math | O(N²) | AC | 0.109 s | 1688 KB | 11331043 |
| [1222_math.py](1222_math.py) | Python 3.12 x64 | math | O(N²) | AC | 0.093 s | 420 KB | 11331062 |
| [1222_math.rs](1222_math.rs) | Rust 1.75 x64 | math | O(N²) | AC | 0.015 s | 204 KB | 11331100 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1222_math_optimized.cpp](1222_math_optimized.cpp) | G++ 13.2 x64 | math | O(N²) | AC | 0.015 s | 112 KB | 11331136 |
| [1222_math_optimized.java](1222_math_optimized.java) | Java 1.8 | math | O(N²) time; O(N) space | AC | 0.093 s | 348 KB | 11327402 |
| [1222_math_optimized.rs](1222_math_optimized.rs) | Rust 1.75 x64 | math | O(n²) limb work; O(n) digits | AC | 0.015 s | 64 KB | 11325523 |

