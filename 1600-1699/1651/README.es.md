# 1651. Subcadena más corta

[Timus 1651](https://acm.timus.ru/problem.aspx?space=1&num=1651) · dificultad 346 · dp

Problema original de Vladimir Yakovlev (idea de Magaz Asanov), del cuarto de final de la subregión oriental del NEERC 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un camino p en un grafo dirigido se da por su lista de n vértices. Hay que
hallar un camino q con los mismos vértices primero y último cuyas
aristas sean aristas de p tomadas en el mismo orden, con el menor número
de aristas posible.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

n (2 ≤ n ≤ 100000) y luego n números de vértice de 1 a 10000; dos números
vecinos nunca coinciden.

## Salida

Los vértices de q separados por espacios; q puede ser un solo vértice.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
4 6 8 4 8
```

Salida:

```
4 8
```

## Solución

La posición i de la lista significa «en el vértice pᵢ, con las aristas de
p desde la i-ésima disponibles». Desde ahí q puede tomar cualquier arista
posterior que salga de pᵢ, es decir, una arista (pⱼ, pⱼ₊₁) con j ≥ i y
pⱼ = pᵢ, y seguir desde la posición j + 1. Llegar al último vértice en
cualquier sitio termina q, pues seguir solo añadiría aristas.

Así, dp[i] = 0 si pᵢ es el último vértice y, si no,
dp[i] = 1 + min dp[j + 1] sobre j ≥ i con pⱼ = pᵢ. Recorriendo de
derecha a izquierda, una tabla indexada por vértice guarda ese mínimo del
sufijo, así que cada posición cuesta O(1); recordar la j elegida
reconstruye q desde la posición 0. Si el primer y el último vértice
coinciden, q es ese único vértice. `O(n)`.

Entre caminos igual de cortos el programa conserva el salto más tardío de
cada vértice. Así las siete soluciones dan el mismo resultado, pero cualquier
camino óptimo es válido. El comprobador verifica los extremos, el orden de
las aristas y la longitud mínima, calculada de forma independiente al
recorrer las aristas de izquierda a derecha.

Detalles a tener en cuenta:

- un camino cerrado se reduce a su único vértice (prueba 03);
- deben aceptarse distintas listas óptimas de vértices (prueba gen3);
- un q válido puede repetir el destino, pero uno mínimo no: truncarlo
  en la primera llegada quita aristas. No significa dejar de leer p en
  su primer destino: aristas posteriores pueden dar un q menor, como
  muestra el ejemplo;
- el destino del salto es la posición tras la arista elegida, j + 1, no j.

La implementación por sufijos y el checker real se contrastan con enumeración independiente de subconjuntos de apariciones de aristas; casos máximos prueban límite de 9999 aristas e índices mayores de 65535. Son controles locales de corrección, no nuevos tiempos del juez.

Sean U=10000 el universo de etiquetas y V≤U los vértices distintos. Los didácticos con arreglos inicializan dos tablas U+1 y guardan chain, dp y reconstrucción de n: O(n+U) tiempo y registros auxiliares, incluida reconstrucción. Python usa diccionario de hasta V entradas más listas O(n), y retiene entrada dividida de I bytes: tiempo esperado O(n+V+I), espacio O(n+V) registros más bytes de entrada/salida. Rust retiene String bruto y vector analizado. El análisis añade O(I) en todos. Salida≤V vértices: borrar un ciclo entre visitas al mismo vértice conserva orden de apariciones de aristas, por lo que un mínimo es simple. Con U fijo vale abreviar O(n), pero oculta inicialización y espacio de tablas.

## Evaluación

El repositorio usa `judging: checker`, no coincidencia exacta. Acepta cualquier lista mínima válida. Analiza enteros, exige salida no vacía y extremos correctos, calcula óptimo escaneando aristas de izquierda a derecha y empareja cada arista propuesta con la primera aparición restante de esa arista. Las posiciones crecen estrictamente; el primer encaje deja mayor sufijo y basta. Ignora el argumento de salida de referencia: otra solución óptima puede diferir de la muestra. Int admite blancos, ceros iniciales y signo más; rechaza no enteros, extremos erróneos, aristas ausentes/fuera de orden y longitud no mínima. La muestra anterior queda en 07; 08 admite `1 2 4` y `1 3 4`. El oráculo pequeño independiente enumera subconjuntos de apariciones de aristas, sin reutilizar las recurrencias DP.

## Soluciones optimizadas

Ambas compactas sustituyen dp completo por una distancia escalar de sufijo, con igual recurrencia. Etiquetas y best usan uint16: óptimo simple≤V−1≤9999 aristas, bajo centinela 10000. Saltos pueden alcanzar n−1=99999: necesitan 32 bits, no 16. C++ reserva estáticamente chain[100000], jump[100000], best[10001], next_at[10001] y entrada de 4096 bytes: 664102 bytes de elementos, antes de escalares/alineación/stdio, incluso para entrada pequeña o extremos iguales. En el caso cerrado omite llenar jump/best, no su reserva estática. Tiempo O(n+U+I), reserva O(MAX_LENGTH+U).

Go crea chain uint16 de n real y slice jump uint32 solo si difieren extremos. Tablas best/nextAt tienen 10001 elementos uint16/uint32, entrada Scanner, ocho bytes de dígitos y salida con búfer. Un cerrado evita construir jump dinámico, a diferencia de C++ estático. Espacio O(n+U) registros, tiempo O(n+U+I). Ambos conservan salto más tardío en empate; checker acepta cualquier óptimo. Se conservan todas las bases.

## Notas por lenguaje

C++/Java didácticos usan arreglos de 32 bits; Go/Rust didácticos índices/distancias int/usize de plataforma, y Rust retiene entrada analizada y cadenas de salida. Python guarda enteros objeto, tokens de bytes, listas dp/step, diccionario vértice→par y ruta. Igual recurrencia no implica igual memoria retenida. Las reservas fija/dinámica de C++/Go compactos se distinguen arriba.

La caché usa los [criterios compartidos](../../RATING_CRITERIA.md), no admisión general de diez primeros/15% en ambas. C++ compacto bajo 1024 KB compara solo tiempo; Java base pasa ambas en diez primeros. Python tiene seis rivales CPython exactos; tercero #10621143 (0,218 s / 19176 KB), límites 0,25070 s / 22052,40 KB. El par #11288523 de 0,156 s / 16708 KB pasa sin estrella ni copia rápida idéntica. Rust tiene un rival exacto #10811211 (0,062 s / 5816 KB), límites 0,078 s / 6688,40 KB; #11328288 a 0,046 s / 3836 KB pasa. Son comparaciones por referencia pequeña, no admisión por puesto. C++/Go didácticos necesitan corrección, no velocidad optimizada.

Go no tiene rivales elegibles ni tras ampliar compiladores: ranking numérico desconocido. El Go optimizado tiene aprobación cualitativa explícita ligada a fuente frente al C++ compacto Accepted. Su marca se conserva por incertidumbre numérica, no por fallo demostrado. Se revisó individualmente el contrato actual con hashes candidato/referencia intactos; se conserva procedencia anterior asistida por modelo en el registro privado. Las siete fuentes y pares Accepted/compilador/tiempo/memoria no cambian.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1651_dp.cpp](1651_dp.cpp) | G++ 13.2 x64 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.062 s | 1424 KB | 11328287 |
| [1651_dp.go](1651_dp.go) | Go 1.14 x64 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.078 s | 4176 KB | 11288522 |
| [1651_dp.java](1651_dp.java) | Java 1.8 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.125 s | 2188 KB | 11288524 |
| [1651_dp.py](1651_dp.py) | Python 3.12 x64 | dp | Expected O(I+n+V) time; O(n+V) records plus input/output bytes | AC | 0.156 s | 16708 KB | 11288523 |
| [1651_dp.rs](1651_dp.rs) | Rust 1.75 x64 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.046 s | 3836 KB | 11328288 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1651_dp_optimized.cpp](1651_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+n+U) time; O(MAX_LENGTH+U) reserved storage | AC | 0.015 s | 732 KB | 11310342 |
| [1651_dp_optimized.go](1651_dp_optimized.go) \* | Go 1.14 x64 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.015 s | 2072 KB | 11310392 |

\* Accepted; no hay rivales Go elegibles para meta numérica. La marca existente indica incertidumbre; aprobación cualitativa ligada a fuente no equivale a paso ni fallo numérico medido.
