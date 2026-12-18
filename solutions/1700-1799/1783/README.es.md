# 1783. Carrera nuclear

[Timus 1783](https://acm.timus.ru/problem.aspx?space=1&num=1783) · dificultad 473 · simulation

Problema original de Pavel Atnashev, del XV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un país planea tener exactamente aᵢ cabezas nucleares al final del mes
i. Su rival empieza sin ninguna y, al comienzo del mes i, conociendo
los planes aᵢ, …, aᵢ₊ₘ₋₁, elige el menor cambio entero xᵢ tal que
cambiar sus existencias en xᵢ cada uno de los m meses siguientes las
mantendría al nivel del plan o por encima al final de cada uno. Solo se
hace el cambio de ese mes; al mes siguiente se vuelve a elegir.
Imprimir x₁, …, xₙ.

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

n y m (1 ≤ n ≤ 10000, 1 ≤ m ≤ 50) y luego a₁, …, aₙ₊ₘ₋₁
(0 ≤ aᵢ ≤ 10⁵).

## Salida

Imprimir exactamente n órdenes enteras con signo x₁..xₙ en orden mensual, separadas por espacios. Negativos significan eliminación; solo se ejecuta mes actual.

## Evaluación

Comparación exacta de tokens: secuencia única de n órdenes enteras mínimas, no cualquier plan factible. Espacios irrelevantes; negativos canónicos permitidos, ceros iniciales, plus explícito, fracciones, valores incorrectos y tokens extra/ausentes fallan si difieren del esperado. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 3
4 0 9 0 0 1 0
```

Salida:

```
4 3 2 -2 -2
```

## Solución

Con stock real s en mes i, orden hipotética constante x debe cumplir s+t·x≥aᵢ₊ₜ₋₁ para todo t = 1..m. Cada restricción exige x≥ceil((aᵢ₊ₜ₋₁−s)/t); su máximo es factible y único mínimo. Aplicar SOLO s←s+x, replanificando al siguiente mes, no m copias de orden hipotética anterior.

Delta no negativo usa(delta+t−1)/t; negativo truncado hacia cero en C++/Go ya es techo, no aplicar fórmula positiva ciegamente. Java −floorDiv(s−target, t), Python −((s−target)//t), Rust −(s−target).div_euclid(t), t positivo, sin redondeo float.

El stock real permanece 0..100000 por inducción: x≥aᵢ−s da s+x≥0; cada techo≤100000−s, una cota factible no negativa, da s+x≤100000. Órdenes y deltas en −100000..100000. Cota de stock mensual real, no de todos los futuros hipotéticos. Tiempo O(nm), ≤500000 evaluaciones. Las bases C++/Go guardan n+m−1 planes y emiten en flujo: O(n+m)planes más búferes fijos. Java/Python/Rust añaden salidaO(n), texto/tokens completos añadenO(I)físico. Python también listas de tokens/enteros, Rust cadenas/unión, Java StringBuilder entrada/salida; ninguna base soloO(m).

Ejemplo propio órdenes 4, 3, 2, −2, −2 y stocks 4, 7, 9, 7, 5, con techos negativos correctos. Búsqueda monótona independiente encuentra mínimo x factible y rechaza x−1, sin reutilizar fórmula techo. Casos de máximos n/m, m=1, mitades negativas, última previsión, ceros/mesetas/picos y anchura máxima con signo.

## Soluciones optimizadas

Tres compactos conservan solo ventana m. Leer m objetivos; tras mes i sustituir más antiguo y avanzar cabeza solo si queda otro mes de salida: exactamente m+n−1 objetivos. C++/Go recorren índice circular, Rust plan[first..] seguido de plan[..first] en orden temporal. O(nm)tiempo, O(m)planes más I/O acotada, sin conservar toda la entrada ni toda la respuesta.

C++ inicia best con t=1 y solo divide t≥2 si delta>best·t, equivalente a ceil(delta/t)>best para best entero, incluso negativos. |best|≤100000, t≤50 implica |best·t|≤5000000 cabe signed 32-bit integers, numerador positivo≤100049. Go calcula todos los techos. C++ entrada/salida 16 KiB cada uno, Go 8192 cada uno y reserva 8 bytes antes de número con signo/separador. Magnitud≤100000 requiere 6 cifras, más menos opcional/separador: ≤8 bytes. Rust entrada 4096/salida 8192/temporal 20 dígitos, escrituras parciales nativas y modo binario Windows. Salida en flujo≤8 nbytes.

Revisiones base Accepted solo de formato Java#11327472, C++#11327473, Python#11327474, Rust#11327475 mantienen sus pares sin atribuir aceleración. C++ compacto#11326998 es 0.015 s/104 KB; anterior#11315303 0.031 s/88 KB, par histórico distinto con menos memoria. C++ didáctico actual#11327473 0.031 s/264 KB. Go compacto#11315305 0.031 s/300 KB frente base 0.031 s/1384 KB. Rust compacto#11329204 0.015 s/72 KB frente base#11327475 0.031 s/828 KB. Todas bases legibles conservadas.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md):top10 O top15%,solo tiempo bajo1024KB,referencia escasa para1–10pares EXACTOS,mayor límite relativo/de un tick,excluir tiempos ajenos menores0.015s. Sin objetivo separado primer puesto o30%mejora.

Caché: C++42: base 264 KB tiempo 25/43 falla, compacto 104 KB solo tiempo 1/43 pasa; base didáctica no cobertura rápida. Java 15: base 2388 KB tiempo 7/16 memoria 4/16 ambas pasan. CPython DOS exactos, segundo#11125404(0.203 s/2516 KB) da 0.23345 s/2893.40 KB: base 0.187 s/2584 KB pasa AMBAS, no simple top 10 familiar. Rust un exacto#11251266(0.015 s/928 KB), límite 0.031 s por tick: base 828 KB 0.031 s y compacto 72 KB 0.015 s pasan solo tiempo.

Go sin rivales ni ampliando al lenguaje. Compacto intacto revisado individualmente contra C++ compacto Accepted exacto: techos con signo, anillo, trabajo/stock/escrituras acotados. Admisión cualitativa, no puesto ni fracaso numérico inventado. Revisión antigua de modelo conservada literal bajo nueva individual; quitar estrella y nota obsoletas. Base Go permanece con Accepted propio/O(n+m)planes.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1783_simulation.cpp](1783_simulation.cpp) | G++ 13.2 x64 | simulation | O(n m) | AC | 0.031 s | 264 KB | 11327473 |
| [1783_simulation.go](1783_simulation.go) | Go 1.14 x64 | simulation | O(n m) | AC | 0.031 s | 1384 KB | 11289783 |
| [1783_simulation.java](1783_simulation.java) | Java 1.8 | simulation | O(n m) | AC | 0.14 s | 2388 KB | 11327472 |
| [1783_simulation.py](1783_simulation.py) | Python 3.12 x64 | simulation | O(n m) | AC | 0.187 s | 2584 KB | 11327474 |
| [1783_simulation.rs](1783_simulation.rs) | Rust 1.75 x64 | simulation | O(n m) | AC | 0.031 s | 828 KB | 11327475 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1783_simulation_optimized.cpp](1783_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n·m) | AC | 0.015 s | 104 KB | 11326998 |
| [1783_simulation_optimized.go](1783_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n·m) | AC | 0.031 s | 300 KB | 11315305 |
| [1783_implementation_parsing_optimized.rs](1783_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(nm) time; O(m) space + bounded I/O buffers | AC | 0.015 s | 72 KB | 11329204 |
