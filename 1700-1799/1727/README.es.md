# 1727. Los números mágicos de Znaika

[Timus 1727](https://acm.timus.ru/problem.aspx?space=1&num=1727) · dificultad 202 · greedy

Problema original de Ivan Burmistrov, del Concurso Regional de Programación por Equipos de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

Hallar un conjunto de enteros positivos distintos menores que 10⁵ cuyas
cifras sumen n en total, o imprimir −1 si no lo hay.

## Entrada

n (0 < n < 10⁵).

## Salida

El tamaño del conjunto y luego sus números, o −1. Se acepta cualquier
conjunto válido.

## Evaluación

Manifiesto usa comprobador constructivo: cantidad positiva y exactamente esos enteros, cada uno1..99999, distintos, con suma decimal de cifras exactamente n. Ignora salida esperada y verifica factibilidad directamente: cualquier orden/tamaño válido sirve. Tokens por blancos, escrituras enteras de Python int permitidas, valores extra/ausentes fallan, sin tolerancia flotante. La prueba garantiza conjunto para todo n legal, por eso−1 siempre se rechaza. Ejemplo propio89 y6 suma8+9+6=23;9,8,6 también válido.

## Ejemplos

### Ejemplo 1

Entrada:

```
23
```

Salida:

```
2
89 6
```

## Solución

Sea `s(x)` la suma decimal de cifras y `L=100000`. Las bases voraces
calculan `s(i)=s(i//10)+i%10` para todo `i<L`, recorren desde `L−1` hacia
abajo y eligen un número cuando su suma cabe en el objetivo restante.
Cada valor se visita una vez: los elegidos son distintos y válidos.
Tiempo y tabla auxiliar `O(L)`; los `q` valores de salida ocupan `O(q)`.

¿Por qué termina? Cada número de `[90000,99999]` suma como máximo 45;
el bloque completo suma `9·10000+4·45·1000=270000`. Si el resto aún fuera
al menos 45 al acabar el bloque, todos sus números habrían cabido. Pero
restar 270000 del `n<100000` inicial no puede dejar un resto no negativo.
Así, el resto baja de 45 dentro del bloque y después nunca aumenta.
Al llegar a las cifras todavía libres `9,8,…,1`, representan vorazmente
cualquier resto de 0 a 45. Antes de `d`, mantener
`remainder≤d(d+1)/2`; elegir `d` si cabe conserva la cota para `d−1`.
El resto final es cero, por lo que nunca hace falta −1.

Se mantienen los cinco algoritmos sencillos. Solo C++ recibe el formato
exacto del repositorio, con Accepted y medidas propios; las otras cuatro
fuentes conservan sus bytes y se respalda el C++ original.

## Soluciones optimizadas

La nueva construcción evita la tabla completa y el recorrido largo.
Mientras el resto supere 45, elegir números consecutivos desde 99999 y
calcular sus sumas de cifras cuando hagan falta. Cada número de cinco
cifras aporta como máximo 45, así que cabe. La cota del bloque de 270000
prueba que esta fase termina antes de 90000, lejos de las cifras pequeñas.
Completar el resto con cifras distintas de 9 a 1. Las fases usan rangos
disjuntos y el invariante del resto demuestra la suma exacta. Se admite
cualquier conjunto válido; no se exige minimizar su tamaño.

Con `D` cifras por número grande y `q` valores de salida, el tiempo es
`O(qD+D)` y el espacio de salida `O(q)`; aquí `D=5`, por tanto `O(q)` tiempo.
No hay tabla previa `O(L)`. Es otra construcción, llamada `constructive`,
sin duplicar el barrido como `_optimized`. Son ahorros históricos medidos, no regla de admisión30%. Python pasa0.093 s/1636KB a0.109 s/932KB: al usar932<1024 cumple por comparación solo temporal, no por ahorro relativo de memoria. Java0.125→0.109 s y Rust0.046→0.031 s difieren un tick, insuficiente por sí solo para demostrar aceleración fiable. C++/Go empatan tiempo mostrado; pares/base didáctica conservados.

Ahorro medido de memoria: C++ 66.4%, Go 43.9%, Java 61.9%, Python 43.0%, Rust 76.6%.

## Notas por lenguaje

Usar [criterios comunes](../../RATING_CRITERIA.md): top10 o15% todas familias, comparación de referencia con1–10 rivales exactos, solo tiempo bajo1024KB. Excluir tiempos ajenos inferiores0.015 s antes de cohorte. Ahorrar memoria no da admisión por sí mismo, muestra vacía no cubre sin revisión explícita vinculada a fuente. Discusiones2noviembre2026 son perfil histórico; medidas de tabla pertenecen a bytes Accepted intactos.

Caché con regla actual: C++596/200KB solo tiempo1/76. Go dos exactos, segundo#9273578(0.046 s/4624KB), límites0.062 s/5317.60KB; ambas0.031 s versiones2268/1272KB cumplen ambas. Java constructivo836KB solo tiempo4/37 cumple top10; base2196KB tiempo11/37/memoria16/37 no cumple pero queda por claridad, constructivo cubre Java. CPython cuatro exactos pese a15 actuales familiares; tercero#10762179(0.171 s/848KB), límites0.19665 s/975.20KB. Base0.093 s/1636KB falla memoria; constructivo0.109 s/932KB solo tiempo cumple, sin regla separada de ahorro.

Rust sin rival actual recurre a tres históricos1.25/1.45/1.58; puestos ordinarios tras fallback: base4/4tiempo2/4memoria cumple top10, constructivo256KB solo tiempo2/4 cumple. No se deduce puesto de muestra vacía. Cinco familias tienen evidencia de fuente apta; sin nuevos archivos/envíos/marcas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1727_greedy.cpp](1727_greedy.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.015 s | 596 KB | 11308491 |
| [1727_greedy.go](1727_greedy.go) | Go 1.14 x64 | greedy | O(L) | AC | 0.031 s | 2268 KB | 11289382 |
| [1727_greedy.java](1727_greedy.java) | Java 1.8 | greedy | O(L) | AC | 0.125 s | 2196 KB | 11289385 |
| [1727_greedy.py](1727_greedy.py) | Python 3.12 x64 | greedy | O(L) | AC | 0.093 s | 1636 KB | 11289384 |
| [1727_greedy.rs](1727_greedy.rs) | Rust 1.75 x64 | greedy | O(L) | AC | 0.046 s | 1096 KB | 11289388 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1727_constructive.cpp](1727_constructive.cpp) | G++ 13.2 x64 | constructive | O(qD + D) | AC | 0.015 s | 200 KB | 11308058 |
| [1727_constructive.go](1727_constructive.go) | Go 1.14 x64 | constructive | O(qD + D) | AC | 0.031 s | 1272 KB | 11308060 |
| [1727_constructive.java](1727_constructive.java) | Java 1.8 | constructive | O(qD + D) | AC | 0.109 s | 836 KB | 11308061 |
| [1727_constructive.py](1727_constructive.py) | Python 3.12 x64 | constructive | O(qD + D) | AC | 0.109 s | 932 KB | 11308057 |
| [1727_constructive.rs](1727_constructive.rs) | Rust 1.75 x64 | constructive | O(qD + D) | AC | 0.031 s | 256 KB | 11308062 |
