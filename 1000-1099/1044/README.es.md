# 1044. Sumas de dígitos iguales en dos mitades

[Timus 1044](https://acm.timus.ru/problem.aspx?space=1&num=1044) · dificultad 123 · bruteforce

Problema original de Stanislav Vasiliev, del V Campeonato por Equipos de Programación de la Universidad Estatal de los Urales, octubre de 2000.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un número de billete tiene `N` cifras (`N` es par, `2 ≤ N ≤ 8`; se
permiten ceros a la izquierda). Está equilibrado cuando la primera mitad
de las cifras y la segunda suman lo mismo. Cuenta los billetes
equilibrados.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

`N`.

## Salida

El número de billetes equilibrados.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
```

Salida:

```
670
```

### Ejemplo 2

Entrada:

```
2
```

Salida:

```
10
```

## Solución

Las mitades son independientes. Para cada suma `s`, se cuenta cuántos
números menores que `10^(N/2)` tienen suma de cifras `s`: hay que mirar
como mucho 10000 números. Un billete equilibrado es un par de mitades con
la misma suma, así que la respuesta es la suma de `ways[s]^2` sobre todos
los `s`. `O(10^(N/2) · N)`.

La enumeración guarda un contador por suma de mitad, `0..9N/2`:
`O(N)` contadores, sin guardar todas las mitades enumeradas. La cadena
decimal temporal de Python también mide `O(N)`. C++ optimizado reserva
el máximo fijo de 37 contadores; las DP mantienen dos distribuciones
`O(N)`. Bajo `N ≤ 8` las cotas cuentan palabras de máquina.

Para `N = 8` la respuesta es 4816030, que cabe en 32 bits, pero fuera de
Python los cuadrados se suman igualmente en enteros de 64 bits.

Detalles a tener en cuenta:

- los ceros a la izquierda cuentan: `0000` es un billete;
- cada mitad tiene `N / 2` cifras, no `N`.

El [problema 1036](../1036/README.es.md) pregunta lo mismo para hasta
100 cifras y una suma total fija; allí los recuentos salen de una DP y
necesitan enteros grandes.

## Soluciones optimizadas

La solución optimizada en C++ guarda los recuentos en un arreglo fijo de
37 elementos en la pila en lugar de un `std::vector`: como `N ≤ 8`, una
mitad tiene como mucho cuatro cifras y su suma de cifras no pasa de 36.
Así el programa no necesita ninguna biblioteca de contenedores.

La solución optimizada en Java lee `N` byte a byte de `System.in` en
lugar de crear un `Scanner`, cuyas expresiones regulares y datos de
configuración regional cuestan más que el propio recuento; el recuento
es el mismo.

La versión rápida de Go usa programación dinámica sobre la suma de los dígitos en vez de enumerar las mitades. Añadir un dígito convoluciona los conteos con diez unos; una suma deslizante calcula cada nuevo conteo en tiempo constante. Tras `N/2` pasos, se suman sus cuadrados. Tiempo `O(N²)` y memoria auxiliar `O(N)`. La enumeración se conserva como versión básica.

### Mejora medida

La admisión actual sigue los [criterios compartidos](../../RATING_CRITERIA.md).
Todas las mediciones optimizadas aquí son inferiores a 1 MiB: solo tiempo.
Go y Rust usan referencias pequeñas del compilador exacto; C++, Java y
Python, puestos de tiempo de la auditoría actual en caché. Los porcentajes
siguientes describen mediciones pareadas, no reglas de admisión adicionales.

- versión optimizada en C++: tiempo registrado 0.015 s → 0.001 s;
  reducción de memoria +36.73%; base: versión básica en C++.

Para comparar puestos ambos tiempos C++ se elevan a 0.015 s. Los valores
registrados siguen distintos; el reloj grueso no prueba una aceleración
estable del cálculo aislado.

- versión optimizada en Go: reducción de tiempo +32.61%; reducción de memoria
  +25.56%; base: versión básica en Go.

- versión optimizada en Java: reducción de tiempo +16.13%;
  reducción de memoria +79.64%; base: versión básica en Java.

## Notas por lenguaje

La instantánea de 2026-10-31 de abajo es histórica. La auditoría actual
en caché confirma la base Rust mediante referencia pequeña del compilador
exacto, solo por tiempo con 216 KB. No hace falta duplicar el archivo.

- versión básica en Rust.

- Las bases enumeran medios billetes; Python básico suma las cifras de `str(x)`. Python y Go optimizados construyen la distribución con DP de ventana deslizante en lugar de enumerarla.

Se construye la distribución de sumas dígito a dígito. Una suma deslizante reúne los diez estados previos posibles para cada entrada nueva. Esta alternativa de programación dinámica cambia el método de conteo, no la definición de billete afortunado; sus mediciones Accepted quedan en su fila de la tabla.

Los Accepted emparejados de Python registran menor tiempo y mayor memoria para la DP. Es un intercambio medido, no una garantía de aceleración estable por una sola ejecución; se conserva la enumeración legible.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1044_bruteforce.cpp](1044_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.015 s | 196 KB | 11278614 |
| [1044_bruteforce.go](1044_bruteforce.go) | Go 1.14 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.046 s | 1080 KB | 11278618 |
| [1044_bruteforce.java](1044_bruteforce.java) | Java 1.8 | bruteforce | O(10^(N/2) · N) | AC | 0.093 s | 1552 KB | 11278622 |
| [1044_bruteforce.py](1044_bruteforce.py) | Python 3.12 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.078 s | 288 KB | 11278621 |
| [1044_bruteforce.rs](1044_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.015 s | 216 KB | 11278623 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1044_bruteforce_optimized.cpp](1044_bruteforce_optimized.cpp) | G++ 13.2 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.001 s | 124 KB | 11304375 |
| [1044_dp_optimized.go](1044_dp_optimized.go) | Go 1.14 x64 | dp | O(N²) | AC | 0.031 s | 804 KB | 11328261 |
| [1044_bruteforce_optimized.java](1044_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(10^(N/2) · N) | AC | 0.078 s | 316 KB | 11304376 |
| [1044_dp_optimized.py](1044_dp_optimized.py) | Python 3.12 x64 | dp | O(N²) | AC | 0.046 s | 380 KB | 11340279 |
