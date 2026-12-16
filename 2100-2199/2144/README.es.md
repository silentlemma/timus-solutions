# 2144. Ordenar cajas cerradas en una sola fila ordenada

[Timus 2144](https://acm.timus.ru/problem.aspx?space=1&num=2144) · dificultad 221 · sorting

Problema original de Ivan Smirnov, del Concurso por Equipos de Programación de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay n cajas, cada una con una fila fija de tamaños de figuras que no se
puede reordenar ni invertir. Decidir si las cajas se pueden poner en
algún orden de modo que todos los tamaños juntos formen una fila no
decreciente. Los límites son 0.5 segundos y 256 MB.

## Entrada

La primera línea indica el número de cajas n (1 ≤ n ≤ 100). Cada una de las n líneas siguientes contiene el número de figuras kᵢ (1 ≤ kᵢ ≤ 100) seguido de kᵢ tamaños enteros aᵢⱼ de izquierda a derecha (1 ≤ aᵢⱼ ≤ 10⁴ = 10000). No se pueden abrir ni invertir las cajas, por lo que el orden dentro de cada una es fijo.

## Salida

YES o NO.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
2 4 5
1 2
2 5 8
```

Salida:

```
YES
```

### Ejemplo 2

Entrada:

```
2
2 2 6
2 4 5
```

Salida:

```
NO
```

## Solución

Cada caja debe ser no decreciente dentro antes de sustituirla por extremos(f,l). Vecinos requieren l≤siguiente f. En todo orden válido los primeros no decrecen, pues f≤l≤siguiente f. Entre cajas con mismo f, todas salvo quizá la última tienen l=f. Ordenar por AMBOS(f,l) coloca primero las constantes y encuentra un orden válido si existe; comprobar vecinos es necesario y suficiente, admitiendo igualdad.

Ejemplo propio 1:(4,5),(2,2),(5,8); orden(2,2),(4,5),(5,8) válido, con igualdad de frontera 5. Ejemplo 2:anidados(2,6),(4,5), ningún orden sirve. Cualquier descenso interno obliga a NO independientemente de extremos.

M=Σkᵢ,K=max kᵢ,I=bytes de entrada,W=línea más larga. Siete implementaciones de ordenación por comparación tienen tiempo completo peor O(I+M+n*log(n+1)). Java optimizado llama Java 8 Arrays.sort(int[]) con claves primitivas; su recursión dual-pivot en JDK fijado no tiene fallback heap/depth. Indicamos cota CONSERVADORA O(I+M+n²), sin afirmar que los casos actuales n≤100 alcancen trabajo cuadrático. Base Java long[][] usa ordenación OBJETO/comparador, otra sobrecarga. Variables de tablas definidas aquí.

Bases C++/Go/Java leen en flujo por caja, retienen O(n) extremos/índices y espacio de ordenación. Python sencillo conserva tokens completos, una lista de caja y cortes, n pares:pico O(I+n+K) en el dominio de anchura fija. Rust básico conserva toda String, Vec temporal de K tamaños, n pares y espacio de ordenación estable:O(I+n+K). Python optimizado retiene la LÍNEA ACTUAL dividida y marco generador hasta del tokens, n claves y espacio de ordenación:O(W+n), no O(n) independiente de entrada; kᵢ≤100 canónico limita W. Java y Rust C-stdio optimizados almacenan O(n) claves/pares más lectura acotada; pila/auxiliares de ordenación incluidos.

## Soluciones optimizadas

Java y Python codifican los extremos como (first << 14) + last. Cada tamaño es menor que 2¹⁴. La clave máxima es 163850000 y cabe en un entero de 32 bits con signo. Ordenarla equivale a comparar primero el inicio y después el final. Rust mantiene pares, lee con stdio de C y ordena en el mismo vector. Los tres verifican el orden interno durante la lectura.

## Notas por lenguaje

Java y Python redujeron tiempo y memoria. Rust redujo memoria a igual tiempo. Los extremos pueden coincidir, por lo que solo se rechaza un final estrictamente mayor que el inicio siguiente.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2144_sorting.cpp](2144_sorting.cpp) | G++ 13.2 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 168 KB | 11309245 |
| [2144_sorting.go](2144_sorting.go) | Go 1.14 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.031 s | 1328 KB | 11294957 |
| [2144_sorting.java](2144_sorting.java) | Java 1.8 | sorting | O(I+M+n*log(n+1)) | AC | 0.187 s | 6916 KB | 11309246 |
| [2144_sorting.py](2144_sorting.py) | Python 3.12 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.093 s | 1040 KB | 11309247 |
| [2144_sorting.rs](2144_sorting.rs) | Rust 1.75 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 320 KB | 11309248 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2144_sorting_optimized.java](2144_sorting_optimized.java) | Java 1.8 | sorting | O(I+M+n²) | AC | 0.109 s | 2064 KB | 11308445 |
| [2144_sorting_optimized.py](2144_sorting_optimized.py) | Python 3.12 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.078 s | 484 KB | 11341880 |
| [2144_sorting_optimized.rs](2144_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 76 KB | 11325121 |
