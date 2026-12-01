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

Primera línea:entero n,1≤n≤100. Cada una de las siguientes n líneas contiene entero kᵢ,1≤kᵢ≤100, y exactamente kᵢ tamaños enteros 1≤aᵢⱼ≤10000 en orden interno fijo. No se abren, reordenan internamente ni invierten las cajas.

## Salida

YES o NO.

## Evaluación

La evaluación exacta local compara cadenas COMPLETAS tras rstrip(). Solo ignora espacio en blanco al final de toda la salida; espacios iniciales/internos, mayúsculas, tokens extra o puntuación importan. Imprimir YES o NO, sin tolerancia numérica ni flotante.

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

Bases C++/Go/Java leen en flujo por caja, retienen O(n) extremos/índices y espacio de ordenación. Python sencillo conserva tokens completos, una lista de caja y cortes, n pares:pico O(I+n+K) en el dominio de anchura fija. Rust básico conserva toda String, Vec temporal de K tamaños, n pares y espacio de ordenación estable:O(I+n+K). Python optimizado retiene la LÍNEA ACTUAL dividida y marco generador hasta del tokens, n claves y espacio de ordenación:O(W+n), no O(n) independiente de entrada; kᵢ≤100 canónico limita W. Java y Rust C-stdio optimizados almacenan O(n) claves/pares más lectura acotada; pila/auxiliares de ordenación incluidos. Ocho fuentes Accepted, comentarios y cinco versiones sencillas conservados.

## Soluciones optimizadas

Solo Java/Python optimizados empaquetan extremos:campos 14 bits,key=(f<<14)|l;1..10000<16384, orden numérico igual a lexicográfico(f,l),key≤163850000 cabe en 32 bits con signo. Java StreamTokenizer convierte exactamente tokens acotados antes de operar int. Ambos retornan inmediatamente al descenso interno. Python lee por líneas, reteniendo la actual dividida como se cuenta arriba. Rust optimizado guarda PARES ordinarios, pone okay=false si baja, sigue leyendo, usa sort_unstable y comprueba vecinos; no empaqueta ni retorna de inmediato. getchar/putchar C y entrada no_main preservan algoritmo; rama negativa no se usa con valores legales positivos.

- `2144_sorting_optimized.java`: 0.109 s / 2064 KB; base `2144_sorting.java`: 0.187 s / 6916 KB; cambio respecto a la base: tiempo -41.7%, memoria -70.2%.
- `2144_sorting_optimized.py`: 0.078 s / 420 KB; base `2144_sorting.py`: 0.093 s / 1040 KB; cambio respecto a la base: tiempo -16.1%, memoria -59.6%.

`2144_sorting_optimized.rs`. Lee cada caja una vez, comprobando tamaños consecutivos y reteniendo solo el primero y último. Ordena in situ los n pares de extremos de forma lexicográfica no estable y verifica cajas vecinas. Frente a la base, no crea un vector de todos los tamaños de cada caja ni conserva la entrada decodificada. La prueba del orden no cambia. Tiempo O(Σk+n log n), espacio O(n). La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `2144_sorting.rs`: tiempo 0.015 s → 0.015 s; memoria 320 KB → 76 KB.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md):top 10 O top 15% ordinario para toda familia, empates compartidos y porcentajes redondeados arriba. Con 1–10 envíos ajenos del compilador EXACTO, referencia 1/2/3 más 15% y al menos un tick mostrado SUSTITUYE puestos. Memoria NUESTRA<1024 KB omite memoria; si no, AMBAS. Excluir nuestro autor y tiempos ajenos menores de 0.015 s ANTES de elegir cohorte; suelo solo a nuestros tiempos menores. Sin regla aparte de primer puesto,30% de mejora,ID/fecha o muestra sin rivales.18 de noviembre es evidencia histórica; parejas arriba son observaciones.

C++ base 168 KB cumple tiempo 1/101. Go 1328 KB exige AMBAS:CINCO rivales exactos 1.14, TERCERO#10229980,0.078 s/1676 KB, límites 0.093 s/1927.40 KB; nuestro 0.031 s/1328 KB cumple. Java base tiempo 10/16 cumple top 10 pero memoria 14/16 falla; optimizado 2064 KB cumple AMBAS tiempo 1/16 y memoria 5/16. Python base 1040 KB tiempo 55/105 y memoria 70/105 falla AMBAS; optimizado 420 KB solo tiempo 7/105 cumple. Las sencillas quedan didácticas.

Rust no tiene rivales actuales 1.75, pero TRES antiguos 1.45/1.58 sobreviven al filtro ajeno 0.015 s. El fallback explícito a todas las versiones del lenguaje usa puestos ORDINARIOS, no excepción exacta escasa ni cualitativa:base 320 KB y optimizado 76 KB cumplen tiempo 1/4, memoria omitida. Cobertura numérica, no admisión por ahorro de memoria. Las bases C++/Go/Rust ya cubren conjuntos rápidos sin duplicados; Java/Python tienen optimizados distintos que cumplen. IDs/compiladores/pares temporales y memoria permanecen; no cambian marcas.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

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
| [2144_sorting_optimized.py](2144_sorting_optimized.py) | Python 3.12 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.078 s | 420 KB | 11308442 |
| [2144_sorting_optimized.rs](2144_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 76 KB | 11325121 |
