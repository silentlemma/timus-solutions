# 1658. Suma de cifras

[Timus 1658](https://acm.timus.ru/problem.aspx?space=1&num=1658) · dificultad 203 · dp

Problema original de Vladimir Yakovlev (idea de Stanislav Vasilyev), del cuarto de final de la subregión oriental del NEERC 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Para cada una de t consultas, dada la suma s₁ de las cifras de un entero
positivo y la suma s₂ de sus cuadrados, hay que imprimir el menor entero
así, o `No solution` si no hay ninguno de a lo sumo 100 cifras.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea da t consultas, a lo sumo 10000. Cada una de las t líneas siguientes contiene enteros s₁ y s₂, 1≤s₁,s₂≤10000. Se busca entero positivo de hasta K=100 cifras decimales.

## Salida

El menor número de cada consulta, o `No solution`.

## Evaluación

El repositorio usa `judging: tokens`: menor número decimal exacto o dos tokens `No solution` con caja exacta, por consulta en orden. Ignora blancos/filas; rechaza ceros iniciales, otra respuesta válida pero no mínima, caja errónea, tokens extra/ausentes. Minimiza primero longitud y luego lexicografía. La muestra publicada queda en 09; la nueva distingue 144 de 225 de igual longitud. El oráculo pequeño enumera multiplicidades no nulas y minimiza (longitud,cadena ordenada), sin reutilizar DP. gen 4 usa realmente modo 2; reproducirlo da sumas de una cifra y números originales largos: la antigua nota concreta es cierta, sin exigir mezcla forzada.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
9 33
4 8
2 3
3 5
8 16
```

Salida:

```
144
22
No solution
12
2222
```

## Solución

El menor número tiene la menor cantidad de cifras y, entre esos, es la
menor cadena. Nunca contiene un cero: un cero añade una cifra sin cambiar
ninguna suma, así que no sería el más corto. Con a lo sumo 100 cifras las
sumas no pasan de 900 y 8100, así que las consultas mayores no tienen
respuesta.

Salvo en Python, una tabla con la menor cantidad de cifras no nulas para cada par
(s₁, s₂) hasta 900 × 8100 se llena en una pasada: cada casilla es una más
que la mejor casilla a la que se llega quitando una cifra d y d². La
respuesta se construye de forma voraz: la primera cifra es la menor d
tras la cual al resto le falta exactamente una cifra menos, y así
sucesivamente. Las cifras salen ordenadas, así que cada búsqueda puede
empezar en la cifra anterior. `O(S₁ · S₂ · 9)` para la tabla y `O(100)`
por consulta.

Detalles a tener en cuenta:

- la tabla tiene 7,3 millones de casillas, así que se guarda en bytes;
- una suma de cuadrados menor que la de cifras, o mayor que nueve veces
  ella, es imposible; la tabla lo recoge sin casos especiales;
- s₁ = 900 con s₂ = 8100 son cien nueves, una cifra más ya es demasiado
  larga (prueba 02).

La validación local enumera directamente multiplicidades para sumas pequeñas y usa cotas demostradas de cifras iguales/longitud; compara programas completos con mínimos exactos. Es evidencia de corrección, no nuevo rendimiento del juez.

Python didáctico `1658_dp.py` usa bitsets de alcance por longitud exacta, no rectángulo de mínimos en bytes. Bit s₂ de reach[k][s₁] indica exactamente k cifras 1..9; inicial reach[0][0]=1. Para última cifra d desplaza reach[k−1][s₁−d] por d² y OR al destino. Capa previa completa prueba invariante. Busca primer k de 1..K alcanzable y reconstruye con menor cifra que deja residual alcanzable con una posición menos. Reordenar no cambia sumas: mínimo no decreciente, sin retroceder búsqueda de cifra.

Sean D=9,S₁=9 K,S₂=81 K,T consultas,I bytes entrada,B salida. R₀=Σ(k=0..K)(9 k+1) bitsets didácticos, W₀ máximo de bloques internos de entero grande de ancho fijo. Desplazar/OR o consultar por desplazamiento no cuesta O(1), sino O(W₀) peor caso. Preproceso O(DR₀W₀), consultas O(T(K+D)W₀), más O(I+B). Retiene O(R₀W₀) bloques más registros/cadenas de entrada/consulta/salida. Aquí R₀=45551 y bits≤8101: no tabla explícita de bytes K·S₁·S₂. Didácticos compilados usan rectángulo byte: O(D·S₁·S₂+TK) tiempo,O(S₁·S₂) bytes de tabla más E/S.

## Soluciones optimizadas

Las alternativas byte C++/Go/Java/Rust comprimen por b=(s₂−s₁)/2; paridad necesaria pues d²≡d mod 2. Equilibrar K posiciones (permitiendo relleno cero para cotas) minimiza cuadrados; llenar nueves y resto maximiza. Guardan intervalo entero entre cotas, con huecos interiores imposibles en centinela K+1=101. Es franja acotada, no lista solo de alcanzables. Predecesor tiene menor s₁, e intersecar intervalos trasladados conserva todo cambio válido; quitar ceros vuelve al problema no nulo. C casillas byte: O(DC+TK), más almacenamiento de cotas/offsets/E/S.

`1658_bitmask_dp.py` indexa longitud exacta k y extra=s₁−k, con b y bitset normalizado. Mínimo b de fila se alcanza equilibrando incrementos y se guarda en lower[k][extra]; se resta de posiciones. Desplazamiento previous_lower+d(d−1)/2−current_lower no negativo: mínimo equilibrado actual no supera cualquier predecesor válido más cifra. No pierde bits factibles. Busca desde cotas enteras exactas ceil(s₁/9),ceil(s₁²/s₂), luego reconstruye voraz por prueba desplazada. Reutiliza caché en consultas repetidas.

R=Σ(k=0..K)(8 k+1)=40501 bitsets, W máxima longitud en bloques internos de entero grande de desplazamientos/OR/pruebas. Peor preproceso O(DRW), consultas O(T(K+D)W), más O(I+B). Espacio O(RW+R+TK+I+B) incluye cotas, caché/cadenas y entrada/salida retenida. O(9 C+TK) de casillas byte no describe este Python: exactitud no hace constantes los desplazamientos anchos. No hay tabla precalculada de respuestas. Con D=9, bits normalizados≤8K+1=801: incrementos x∈[0,8] de media μ tienen diferencia entre máximos/mínimos de Σx²≤k·μ·(8−μ)≤16k, y b=(Σx²+extra)/2. Se alcanza con k=100, extra=400. Para bloque interno de w bits, W≤ceil(801/w), frente a W₀≤ceil(8101/w) didáctico.

- `1658_dp_optimized.cpp`: 0.046 s / 3292 KB; base `1658_dp.cpp`: 0.125 s / 9572 KB; cambio respecto a la base: tiempo -63.2%, memoria -65.6%.
- `1658_dp_optimized.go`: 0.062 s / 4488 KB; base `1658_dp.go`: 0.203 s / 12960 KB; cambio respecto a la base: tiempo -69.5%, memoria -65.4%.
- `1658_dp_optimized.java`: 0.156 s / 9148 KB; base `1658_dp.java`: 0.265 s / 14280 KB; cambio respecto a la base: tiempo -41.1%, memoria -35.9%.
- `1658_bitmask_dp.py`: 1.031 s / 12680 KB; base `1658_dp.py`: 1.578 s / 23432 KB; cambio respecto a la base: tiempo -34.7%, memoria -45.9%.
- `1658_dp_optimized.rs`: 0.031 s / 2800 KB; base `1658_dp.rs`: 0.156 s / 9532 KB; cambio respecto a la base: tiempo -80.1%, memoria -70.6%.

## Notas por lenguaje

Todas las familias usan [criterios comunes](../../RATING_CRITERIA.md), sin primer puesto separado ni mejora 30%. Cada ejecución listada≥1024 KB, por eso aquí cuentan ambas métricas. C++ cubre con alternativa comprimida; otras familias tienen bases y alternativas admitidas. C++ didáctico se conserva por claridad/corrección pese al fallo numérico. Go tiene referencia exacta única #10214999 a 0,281 s / 23468 KB, límites 0,32315 s / 26988,20 KB; pasan ambos pares. Rust escoge segundo de dos rivales exactos #10810491 a 0,218 s / 14912 KB, límites 0,25070 s / 17148,80 KB; ambos pasan. No se admite por muestra vacía. El informe antiguo de abajo conserva mediciones y mapas históricos, no política actual.

Didácticos compilados usan un byte por celda; Java interpreta 255 sin signo antes de sumar, comprimido usa 101 positivo. Python didáctico guarda bitsets por longitud, normalizado añade cotas inferiores y caché. Python/Rust retienen entrada o tokens; varias versiones acumulan salida completa, además de celdas/bloques DP. Bases útiles, diez fuentes, comentarios y pares Accepted/compilador/tiempo/memoria intactos.

### Muestra histórica: 1–2 de noviembre de 2026

Informe antiguo usaba diez primeros/15% en ambas para C++ y primer puesto para otras familias, llamando cobertura formal a muestras vacías. Reglas obsoletas: se conservan mediciones y fuentes entonces indicadas solo como historia.

- C++: base didáctica preferida `1658_dp.cpp`; versión que cubre `1658_dp_optimized.cpp`; puestos tiempo/memoria 5/3, registros de otros autores 87/87.

- Go: base didáctica preferida `1658_dp.go`; versión que cubre `1658_dp.go`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

- Java: base didáctica preferida `1658_dp.java`; versión que cubre `1658_dp.java`; puestos tiempo/memoria 1/1, registros de otros autores 2/2.

- Python/PyPy: base didáctica preferida `1658_dp.py`; versión que cubre `1658_bitmask_dp.py`; puestos tiempo/memoria 2/1, registros de otros autores 2/2.

- Rust: base didáctica preferida `1658_dp.rs`; versión que cubre `1658_dp_optimized.rs`; puestos tiempo/memoria 1/1, registros de otros autores 2/2.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1658_dp.cpp](1658_dp.cpp) | G++ 13.2 x64 | dp | O(S₁ · S₂ · 9) | AC | 0.125 s | 9572 KB | 11308834 |
| [1658_dp.go](1658_dp.go) | Go 1.14 x64 | dp | O(S₁ · S₂ · 9) | AC | 0.203 s | 12960 KB | 11288594 |
| [1658_dp.java](1658_dp.java) | Java 1.8 | dp | O(S₁ · S₂ · 9) | AC | 0.265 s | 14280 KB | 11308836 |
| [1658_dp.py](1658_dp.py) | Python 3.12 x64 | dp | O(9 R0 W0 + T(K+9)W0 + I+B) limb ops; O(R0 W0+TK+I+B) space | AC | 1.578 s | 23432 KB | 11288595 |
| [1658_dp.rs](1658_dp.rs) | Rust 1.75 x64 | dp | O(S₁ · S₂ · 9) | AC | 0.156 s | 9532 KB | 11308837 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1658_dp_optimized.cpp](1658_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(9C+TK) | AC | 0.046 s | 3292 KB | 11308098 |
| [1658_dp_optimized.go](1658_dp_optimized.go) | Go 1.14 x64 | dp | O(9C+TK) | AC | 0.062 s | 4488 KB | 11308100 |
| [1658_dp_optimized.java](1658_dp_optimized.java) | Java 1.8 | dp | O(9C+TK) | AC | 0.156 s | 9148 KB | 11308105 |
| [1658_bitmask_dp.py](1658_bitmask_dp.py) | Python 3.12 x64 | bitmask, dp | O(9 R W + T(K+9)W + I+B) limb ops; O(RW+R+TK+I+B) space | AC | 1.031 s | 12680 KB | 11308153 |
| [1658_dp_optimized.rs](1658_dp_optimized.rs) | Rust 1.75 x64 | dp | O(9C+TK) | AC | 0.031 s | 2800 KB | 11308108 |
