# 1645. Carrera de esquí

[Timus 1645](https://acm.timus.ru/problem.aspx?space=1&num=1645) · dificultad 200 · fenwick

Problema original de Eugene Kurpilyansky y Alexey Samsonov, del USU Junior Contest, octubre de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los esquiadores 1 a n salen uno tras otro con 30 segundos de diferencia,
y la clasificación final los ordena por su propio tiempo. Solo se conoce
el orden de llegada. Para cada esquiador hay que hallar el mejor y el
peor puesto que puede ocupar.

Límite de tiempo: 1,5 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero n, 1≤n≤2000. Los esquiadores se numeran 1..n por orden de salida. La segunda es una permutación de 1..n con el orden de llegada.

## Salida

Imprime n líneas por número de salida. La i contiene el menor y mayor puesto posibles del esquiador i, separados por espacio. Cada cota se considera aparte; no se exige que todos alcancen sus extremos en una misma carrera.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
2 4 1 3
```

Salida:

```
3 4
1 3
2 4
1 2
```

## Solución

Los números indican el orden de salida, con intervalos de 30 segundos.
Respecto de `i`, quien sale después pero llega antes es necesariamente más
rápido; quien sale antes pero llega después es necesariamente más lento.
Los otros órdenes permiten ambas comparaciones. El mejor puesto es
`1 + forzosamente_más_rápidos`; el peor, `n − forzosamente_más_lentos`.

Ambas cotas son alcanzables simultáneamente para todos los rivales
indeterminados del esquiador elegido. Para su mejor puesto, agrupa todas
las llegadas anteriores justo antes de la suya en menos de 30 segundos,
y aleja las posteriores más de `30n` segundos. Quienes salieron y llegaron
antes tardarán más; quienes salieron y llegaron después también. Para su
peor puesto, adelanta las llegadas anteriores más de `30n` segundos y agrupa
las posteriores justo después, en menos de 30 segundos. Todos los rivales
indeterminados serán más rápidos. Conserva el orden estricto de cada grupo
y suma una constante grande a todas las llegadas para obtener duraciones
positivas, que se pueden elegir distintas. Se construye por separado para
cada esquiador y cota; no se exige que todos alcancen extremos en una misma carrera.

Sean `p=place[i]` y `e` quienes salieron y llegaron antes. Hay `p−1−e`
forzosamente más rápidos e `i−1−e` más lentos; las respuestas son `p−e`
y `n−i+e+1`.

Procesa por orden de salida. Un árbol Fenwick contiene exactamente las
posiciones de llegada de los que salieron antes. Su prefijo hasta `p−1`
da `e`; imprime ambas cotas e inserta `p` después. El invariante y la
inducción prueban cuentas y respuestas. Tiempo `O(n log n)`, espacio `O(n)`;
con `n≤2000` los contadores e índices caben en enteros de máquina. Llegar
en orden de salida permite todos los puestos; el orden inverso los fija.

## Evaluación

El repositorio usa `judging: tokens`: exactamente `2n` tokens enteros, cada par mejor/peor por orden de salida. Ignora blancos, sin imponer las n líneas indicadas. Debe coincidir la escritura entera; rechaza tokens extra/ausentes, cotas/filas intercambiadas, ceros iniciales y punto decimal. Sigue la validación histórica del anterior formateo: sus 13 entradas no son el tamaño de la batería actual ampliada.

Se comparan dos tokens enteros por esquiador en orden de salida.
Las fórmulas se validaron con 10078 construcciones exactas de tiempos:
ambas cotas de cada objetivo en todas las permutaciones hasta seis personas,
con duraciones positivas distintas y el orden de llegada correcto. Se
comprueba alcanzabilidad, no solo condiciones necesarias por parejas.
Por separado, los programas C++/Rust reales reformateados pasaron cada uno
996 entradas extra contra cuentas directas: las 873 permutaciones hasta
seis personas, 120 carreras aleatorias y tres máximas. Cada uno pasó además
13 entradas del repositorio en Docker y tiene Accepted de sus bytes exactos.
Las construcciones son comprobaciones matemáticas, no 10078 ejecuciones
de cada programa nativo.

## Soluciones optimizadas

`1645_fenwick_optimized.rs`. Conserva Fenwick de posiciones finales y fórmulas de límites de puesto. Lee permutación directamente a posiciones u32, cuenta en u32 y emite cada par. Elimina vector de tokens y salida completa. O(N log N) tiempo, O(N) espacio, contadores≤N.

Frente a `1645_fenwick.rs`: tiempo 0.046 s → 0.046 s; memoria 268 KB → 76 KB.

## Notas por lenguaje

Las cinco familias usan el mismo invariante Fenwick. C++/Go guardan posición/árbol y emiten en flujo mediante stdio/bufio; Java tiene dos arreglos int y StringBuilder de salida. Python guarda tokens, listas de objetos y líneas de respuesta; Rust didáctico retiene String de entrada, vector usize, dos arreglos y String de salida. Espacio O(n) palabras más O(I) entrada y salida B retenida. Rust alternativo lee con C getchar directamente a dos vectores u32, `8(n+1)` bytes de elementos; emite pares con C putchar y veinte bytes de dígitos. Contadores/posiciones≤2000 caben en u32, sin vector analizado ni String de salida entero, aunque persisten búferes C. Trabajo total O(I+n·log(n+1)+B), incluido n=1.

La revisión anterior de formato C++/Rust tiene sus propios Accepted; formatear no se llama optimización algorítmica. La muestra del 2 de noviembre de 2026 y los candidatos sencillos por parejas discutidos entonces son históricos, sin probar primeros puestos actuales ni envíos pendientes activos. La caché actual admite las bases de las cinco familias y el Rust optimizado distinto. No hace falta duplicar fuentes rápidas. Rigen los [criterios comunes](../../RATING_CRITERIA.md): solo tiempo estrictamente bajo 1024 KB y reglas de muestra pequeña/referencia/tick. Ni primer puesto en todas las métricas ni muestra vacía dan otra admisión. Las seis fuentes, comentarios útiles y pares Accepted/compilador/tiempo/memoria siguen intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1645_fenwick.cpp](1645_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n log n) | AC | 0.015 s | 184 KB | 11308415 |
| [1645_fenwick.go](1645_fenwick.go) | Go 1.14 x64 | fenwick | O(n log n) | AC | 0.031 s | 1176 KB | 11288492 |
| [1645_fenwick.java](1645_fenwick.java) | Java 1.8 | fenwick | O(n log n) | AC | 0.093 s | 652 KB | 11288494 |
| [1645_fenwick.py](1645_fenwick.py) | Python 3.12 x64 | fenwick | O(n log n) | AC | 0.093 s | 852 KB | 11288493 |
| [1645_fenwick.rs](1645_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n log n) | AC | 0.046 s | 268 KB | 11308416 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1645_fenwick_optimized.rs](1645_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(N log N) time; O(N) space | AC | 0.046 s | 76 KB | 11325530 |
