# 1803. Los fusiles de los checos

[Timus 1803](https://acm.timus.ru/problem.aspx?space=1&num=1803) · dificultad 716 · math

Problema original de Viktor Kamashev, de la subregión oriental del NEERC 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

El fusil i cuesta el i-ésimo número de Fibonacci en rublos (1, 1, 2,
3, …). Los billetes valen potencias de k, y cada fusil se paga con el
menor número de billetes. Ordenar los fusiles por el número de
billetes pagados, desempatando por el número de fusil.

Tiempo límite: 3.0 segundos. Memoria límite: 64 MB.

## Entrada

k y n (2 ≤ k ≤ 10, 3 ≤ n ≤ 50000).

## Salida

Los números de los fusiles en el orden pedido.

## Evaluación

Se comparan tokens separados por espacios literalmente. Emitir exactamente la permutación1..n ordenada por(mínimo número de billetes,índice), sin cabecera de cantidad. Orden y escritura importan, espacios/saltos pueden variar; empates con índices crecientes.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 8
```

Salida:

```
1 2 4 3 5 7 8 6
```

## Solución

Cambiar k billetes k^j por uno k^(j+1) mantiene precio y reduce cantidad en k−1. Repetir hasta multiplicidades menores que k da la única representación base k, cuya suma de cifras es alcanzable y mínima. Calcularla para F1=F2=1,Fi=F(i−1)+F(i−2) y ordenar por(suma,índice).

Las cuatro bases compiladas guardan dos Fibonacci en bloques B=k^m≤1000000 y precalculan sum[v]=sum[v/k]+v%k. La suma con acarreo acumula pesos de bloques; ceros altos no cambian resultado. C++/Rust ordenan índices establemente, Go usa SliceStable y Java YA usa counting sort estable en su base, no solo en la compacta.

Python base usa Fibonacci enteros grandes y bit_count para k=2. Otros dígitos ocupan4bits, un sumando guarda cifra+bias,bias=16−k; el desborde coincide con acarreo base k. XOR de sumandos y resultado identifica campos con acarreo, sumar bias restaura invariante y cero sesgado alto evita perder acarreo. Cuatro planos de bits ponderados dan suma sin sesgo, todo exacto sin convertir precios grandes a texto.

Ejemplo propio k=3,n=8: precios1,1,2,3,5,8,13,21 tienen sumas ternarias1,1,2,1,3,4,3,3, orden1,2,4,3,5,7,8,6; comprueba acarreo inicial y empates5,7,8.

Sean L=O(n/log B) máximo bloques, T entradas de tabla asignadas, S máximo coste. Recurrencia O(nL), inicialización O(T), dos arreglos O(L), costes/índices O(n), frecuencias counting sort O(S). Fi<2^i≤k^i implica S≤(k−1)n≤9n. Java O(T+nL+n+S) tiempo/O(T+n+S) palabras; comparación O(T+nL+n log n)/O(T+n). Stable de Go1.14 permite O(n log²n) intercambios, incluidos en fila base. Java base reserva dos arreglos n; compacta ceil(n/floor(log2 B)), seguro por Fn<2^n.

Python no opera enteros arbitrarios en tiempo constante. Ancho de bloque máquina W, suma/máscaras/popcount sobre O(n)bits cuestan O(ceil(n/W)); n pasos O(n²/W) más ordenación. O(n²) de tabla es cota gruesa con W fijo. Viven solo constantes enteros Fibonacci/máscaras O(n)bits, más O(n) objetos acotados de costes/índices y cadenas, no n Fibonacci completos. Ambas Python y dos Rust read_to_string retienen entrada física O(I); caracteres salida D=O(n) con índices de cinco cifras. Rust nueva no retiene entrada completa. Espacio de tabla cuenta palabras/bits estructurales, añadir entrada/salida física retenida.

Oráculo independiente calcula los50000 costes de cada base con una cifra base k por byte, sin bloques grandes/tablas/planos/atajo por conteo de acarreos. Python int con divmod repetido verifica prefijos pequeños; se verifican todas las salidas completas con costes independientes.

## Soluciones optimizadas

Go compacto sustituye fmt por ScanWords y salida con búfer.2/4/8 usan bloques60bits y popcount ponderado; otros B≤1000000 con caché byte. Codifica(coste,índice) como cost*n+i, sort.Ints, recupera key%n+1, en vez de otro arreglo estable de índices. cost≤9n implica claves<9n²+n≤22500050000, caben int Go x64, no asumir signed32. Salida transmitida sin todas las cadenas y Join.

Java compacto usa BufferedInputStream y parser decimal directo sin Scanner. AMBOS ya usan counting sort estable; compacto reduce bloques long a ceil(n/floor(log2 B)), usa caché byte ordinaria y popcount60bits ponderado2/4/8, mantiene StringBuilder. Caché máxima54, byte Java con signo no negativo; suma60bits<2^61 cabe long. Registro0.89s/3796KB es más ligero pero MÁS LENTO que base0.562s/9876KB.

C++ compacto especializa base al compilar; divide bloque B≤1000000 en dos, tabla T≤4096bytes y block²≥B validan índices.2/4/8 usan60bits/planos, POPCNT tras comprobar CPU o alternativa software. Normalización por bit alto de préstamo sin signo exacta con B bajo media gama y suma<2B. Orden rompe empates por índice, búfer8192bytes transmite salida.

Rust compacto anterior usa60bits para potencias dos/caché byte ordinaria hasta1000000, conserva String de entrada y ordena pares explícitos(cost,index) antes de BufWriter. Nueva1803_math_implementation_optimized.rs baja solo límite ordinario a200000, más bloques por caché menor; lector nativo4096bytes recargable, dos tokens caben32bytes inline, flush antes de retorno entrada C. Mismos costes/empates, alternativa anterior distinta conservada.

Python compacto trata TODOS2/4/8 con Fibonacci enteros y popcount ponderado. Otros conservan suma4bits pero actualizan s(a+b)=s(a)+s(b)−(k−1)·número_de_acarreos en vez de cuatro planos completos. Claves únicas cost*n+i conservan desempate. Par real1.062s/29780KB frente1.687s/26824KB: tiempo baja, memoria sube.

Once fuentes/bases/comentarios intactos. Pares C++#11326993,0.171s/620KB frente#11321959,0.375s/4728KB (anterior#11320151,0.14s/1380KB separado); Go#11322008,0.312s/2564KB frente#11322289,0.609s/12108KB; Java#11322348,0.89s/3796KB frente#11321967,0.562s/9876KB; Python#11320239,1.062s/29780KB frente#11322290,1.687s/26824KB; Rust anterior#11320179,0.187s/1420KB y nuevo#11328979,0.125s/732KB frente base#11321960,0.359s/6884KB. No mezclar ejecuciones.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md): primeros10 O15%, solo tiempo bajo1024KB;1–10 rivales exactos usan referencia prescrita y mayor margen relativo/de un tick. Excluir tiempos ajenos bajo0.015s; caché, sin admisión solo por mejora o puesto vacío inventado.

C++44actuales: compacto tiempo10/45 pasa620KB, base17/45 y memoria31/45 no. Go DOS exactos, segundo#10979556,2.859s/19848KB da límites3.28785s/22825.20KB, ambos pasan AMBAS. Java SEIS exactos, tercero#6770360,1.528s/7544KB da1.75720s/8675.60KB; base9876KB falla memoria, compacto0.89s/3796KB pasa ambas aunque más lento.

Python cinco actuales, TODOS PyPy, cero CPython exactos: puestos de familia ordinarios, no referencia escasa exacta. Base tiempo3/6,memoria4/6 y compacto3/6,5/6 pasan primeros10; evidencia numérica familiar, no cohorte vacía. Rust SIETE exactos, tercero#10862616,0.187s/1064KB limita0.21505s/1223.60KB. Base0.359s/6884KB falla; compacto antiguo0.187s/1420KB falla MEMORIA y conserva estrella, nuevo0.125s/732KB pasa solo tiempo bajo1024KB y cubre Rust rápido. Bases solo requieren corrección, todas conservadas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1803_math.cpp](1803_math.cpp) | G++ 13.2 x64 | math | O(B+n²/log B+n log n) time; O(B+n) space | AC | 0.375 s | 4728 KB | 11321959 |
| [1803_math.go](1803_math.go) | Go 1.14 x64 | math | O(B+n²/log B+n log² n) time; O(B+n) space | AC | 0.609 s | 12108 KB | 11322289 |
| [1803_math.java](1803_math.java) | Java 1.8 | math | O(B+n²/log B+n+S) time; O(B+n+S) space | AC | 0.562 s | 9876 KB | 11321967 |
| [1803_math.py](1803_math.py) | Python 3.12 x64 | math | O(n^2) | AC | 1.687 s | 26824 KB | 11322290 |
| [1803_math.rs](1803_math.rs) | Rust 1.75 x64 | math | O(B+n²/log B+n log n) time; O(B+n) space | AC | 0.359 s | 6884 KB | 11321960 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1803_math_optimized.cpp](1803_math_optimized.cpp) | G++ 13.2 x64 | math | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.171 s | 620 KB | 11326993 |
| [1803_math_optimized.rs](1803_math_optimized.rs) \* | Rust 1.75 x64 | math | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.187 s | 1420 KB | 11320179 |
| [1803_math_optimized.py](1803_math_optimized.py) | Python 3.12 x64 | math | O(n^2) | AC | 1.062 s | 29780 KB | 11320239 |
| [1803_math_optimized.go](1803_math_optimized.go) | Go 1.14 x64 | math | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.312 s | 2564 KB | 11322008 |
| [1803_math_optimized.java](1803_math_optimized.java) | Java 1.8 | math | O(T+n²/log B+n+S) time; O(T+n+S) space | AC | 0.89 s | 3796 KB | 11322348 |
| [1803_math_implementation_optimized.rs](1803_math_implementation_optimized.rs) | Rust 1.75 x64 | math, implementation | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.125 s | 732 KB | 11328979 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
