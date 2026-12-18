# 1900. Elección de tramos ferroviarios

[Timus 1900](https://acm.timus.ru/problem.aspx?space=1&num=1900) · difficulty 527 · dp

Problema original de Alex Samsonov, preparado por Alexander Fetisov, del Campeonato de los Urales 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Las estaciones 1,…,n forman una línea. El peso w(i,j) cuenta los pasajeros
que viajan de i a j, con i < j. Elige exactamente k tramos distintos entre
estaciones consecutivas. Cuenta una sola vez a cada pasajero cuyo viaje
cruce algún tramo elegido. Maximiza el total y construye una selección.
Los límites son 1 segundo y 64 MB.

## Entrada

Primero n y k, con 2 ≤ n ≤ 500 y 1 ≤ k < n. Para cada i = 1,…,n−1,
la siguiente línea contiene w(i,i+1),…,w(i,n), entre 0 y 100 cada uno.

## Salida

Primera línea con peso máximo cubierto, segunda con k índices crecientes. Tramo i une i e i+1. Cualquier selección óptima es válida.

## Evaluación

El comprobador convierte tokens a enteros y exige exactamente k+1 valores: objetivo y k tramos distintos, estrictamente crecientes en 1..n−1. Compara el objetivo con el PRIMER token de la referencia y recalcula cobertura. No calcula un óptimo propio: hay que verificar independientemente el objetivo esperado. Admite otras selecciones óptimas, blancos diferentes y representaciones enteras con ceros iniciales. La presentación solicitada sigue siendo dos líneas.

## Ejemplos

```
5 2
2 4 0 3
5 1 6
2 7
4
```

```
30
2 4
```

## Solución

Al cortar la secuencia por los tramos elegidos quedan g = k+1 grupos
contiguos no vacíos. Un pasajero queda sin cubrir exactamente cuando sus
dos extremos están en el mismo grupo. Minimizamos ese peso interno.

C(l,r) suma w(i,j) para l ≤ i < j ≤ r. Se obtiene en `O(n²)`, recorriendo
l en orden descendente: C(l,r)=C(l+1,r)+Σ(j=l+1…r) w(l,j).
La última suma se mantiene al aumentar r.

D(t,r) es el mínimo peso sin cubrir al dividir las primeras r estaciones
en t grupos. D(1,r)=C(1,r), y D(t,r)=min[D(t−1,p)+C(p+1,r)] para
t−1 ≤ p < r. Guarda el p elegido. Basta calcular t ≤ r ≤ n−g+t,
reservando una estación para cada grupo restante.

Los pesos no negativos dan, para a ≤ b ≤ c ≤ d, la desigualdad de Monge:
C(a,c)+C(b,d) ≤ C(a,d)+C(b,c). La diferencia entre ambos lados suma
w(i,j) con a ≤ i < b y c < j ≤ d. Añadir D(t−1,p) a cada fila de
candidatos conserva la desigualdad. Por ello, el óptimo más a la izquierda
no decrece cuando crece r: se pueden eliminar cruces usando la desigualdad,
y elegir el primero resuelve los empates.

Calcula cada capa mediante divide y vencerás. Evalúa el extremo central
con los cortes permitidos. Restringe la mitad izquierda a cortes no mayores
que su óptimo y la derecha a cortes no menores. Conserva el primer corte
en caso de empate. Cada capa cuesta `O(n log n)`. Desde (g,n), sigue los
padres hacia atrás: los cortes son los tramos buscados. Resta el mínimo
peso sin cubrir de C(1,n).

Cada selección corresponde a una partición y viceversa. La recurrencia
considera el último grupo y obtiene el mínimo; la optimización monótona
mantiene un candidato óptimo. Por tanto, la selección reconstruida es óptima.

Tiempo `O(n² + kn log n)`, espacio `O(n² + kn)`=`O(n²)`, pues k < n.
El total no supera 12,475,000; bastan enteros con signo de 32 bits y se
usa 10⁹ como infinito. En el ejemplo propio se eligen 2 y 4. Solo quedan sin cubrir (1,2) y (3,4), de peso 2 cada uno; el total es 34 y la cobertura 34−4=30. Un viaje que cruza ambos tramos sigue contando una sola vez.

Trampas:

- contar una sola vez un viaje que cruza varios tramos elegidos;
- mantener cada grupo no vacío;
- k tramos elegidos producen k+1 grupos.

La versión didáctica en C++ llena directamente la tabla de particiones. Para t grupos hasta la estación r, prueba todos los últimos cortes p entre t−1 y r−1 y suma el coste interno de [p+1,r] al estado anterior. Los cortes guardados permiten reconstruir los tramos desde el final. La matriz de entrada se convierte en costes internos en el mismo espacio, de abajo arriba. Tiempo O(kn²), espacio O(n²). Incluso con k=n−1 hay binom(n+1,3) cortes candidatos, como máximo 20 833 250 si n≤500.

## Soluciones optimizadas

Go y CPython conservan DP Monge con divide y vencerás. Guardar solo intervalos left≤right en triángulo uint32 por extremo derecho, índice right(right+1)/2+left. Primero pesos; luego extremos izquierdos en orden decreciente: suma de pesos originales de esa estación más intervalo ya construido debajo transforma el mismo arreglo en coste no cubierto, sin segunda matriz. Candidatos del mismo final DP son contiguos. Sea D = n − k. Tras reservar estaciones para los bloques restantes, se guardan D finales por capa. La última capa toma el final n. Dos filas de D estados y kD cortes uint16 conservan rangos monótonos, empates y recuperación. Máximo 12 475 000 = 100 · 500 · 499 / 2 cabe en uint32, y los cortes de hasta 499 caben en uint16. Para n = 500, el triángulo de costes ocupa 501 000 bytes y la tabla de cortes ocupa hasta 125 000 bytes. Los números se leen por flujo. Python usa arreglos tipados y Go usa slices tipados. Tiempo O(n² + kD log(D + 1)) y memoria O(n² + kD). Las bases de C++, Java y Rust también cubren las versiones rápidas.

El envío aceptado en Python 3.12 x64 tarda 0.343 s frente a 0.250 s de la base y usa 1 508 KB frente a 10272 KB.

Las bases existentes C++, Java y Rust cubren las versiones rápidas sin copias idénticas, pero sus motivos difieren: C++/Java pasan ranking ordinario top diez/top 15%; Rust usa comparación escasa de compilador exacto explicada abajo. Rust sí pasa, pero no por puesto ordinario. Toda esta memoria supera 1024 KB y se comparan ambas métricas. Se conservan bases significativas junto a variantes más rápidas o ligeras.

## Notas por lenguaje

Las cinco bases Monge comparten recurrencia y comparación estricta para el primer corte empatado. El C++ docente separado enumera cada corte. La recursión por capa tiene profundidad O(log n), sin recorrido de árbol de profundidad n.

Sea L los bytes de entrada. Datos del algoritmo O(n²+kn), pero Go básico retiene ReadAll, Python tokens completos/pesos y Rust todo String: total conservador O(L+n²+kn). Con números de ancho habitual acotado, L=O(n²). C++/Java leen por flujo a las matrices. Python básico usa array i con signo para costes y h para padres; compacto I/H, pero ambas filas DP son listas ordinarias de enteros Python. Go compacto usa uint32 para costes/filas y uint16 para padres. Los 501,000 bytes de coste y hasta 125,000 de padres son cargas útiles de arreglos, no memoria de proceso. Go compacto lee decimal con búfer de 4096 bytes, Python bloques de 16384 preservando acumulador activo en límites/EOF. D=n−k≥1, corte≤499, sumas finitas≤12,475,000 e incluso INF+suma cabe en 32 bits con signo. Dos filas D y kD padres conservan rangos y reconstrucción.

La [política común](../../RATING_CRITERIA.md) usa top diez/top 15% para todas las familias; con 1–10 rivales exactos lo sustituye comparación con referencia. Excluye tiempos ajenos bajo 0.015 s antes del recuento. Memoria propia estrictamente bajo 1024 KB implicaría solo tiempo, pero ninguna fila lo cumple: se comparan ambas. Sin primer puesto separado del lenguaje ni dispensa por mejora del 30%. Empates comparten puesto y tolerancia temporal es la mayor entre 15% y tick mostrado prescrito.

Caché completa C++: 44 actuales, base y docente tiempo 1/45, memoria 2/45, pasan ranking ordinario. Java tiene 11, ambas métricas 1/12 pasan. Rust tiene UN rival exacto Rust 1.75: #11116909 a 0.312 s / 5696 KB permite 0.35880 s / 6550.40 KB; nuestro #11291212 a 0.031 s / 4996 KB pasa ambas. Los 1/2 descriptivos no sustituyen esa regla. Go tiene un exacto #9230557 a 0.171 s / 9192 KB: límites 0.19665 s / 10570.80 KB, base 0.046 s / 10088 KB y compacto 0.046 s / 1580 KB pasan. Python no tiene actuales y pasa explícitamente a cinco antiguos (tres Python 3.8, dos PyPy 3.8); ambas fuentes tienen 1/6 en ambas métricas por ranking familiar ordinario, sin inventar grupo exacto CPython 3.12. Instantáneas y pares de métricas/IDs Accepted guardados no son nuevos envíos ni consulta en vivo. Python compacto muestra más tiempo (0.343 frente a 0.250 s) pero menos memoria; Go empata tiempo. Se conserva ese compromiso real.

La validación independiente maximiza viajes recién cubiertos: tras tramo anterior p, q añade exactamente p<i≤q, j>q. Usa estos beneficios en DP cuadrático de todos los predecesores, sin poda Monge ni costes internos perdidos. Para matrices pequeñas enumera además todos los subconjuntos de k tramos y cuenta cada viaje directamente una vez. Así se comprueban objetivo y selección sin confiar circularmente en el comprobador/referencia.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1900_dp.cpp](1900_dp.cpp) | G++ 13.2 x64 | dp | O(n² + kn log n) | AC | 0.031 s | 3188 KB | 11291199 |
| [1900_dp.go](1900_dp.go) | Go 1.14 x64 | dp | O(n² + kn log n) | AC | 0.046 s | 10088 KB | 11291203 |
| [1900_dp.java](1900_dp.java) | Java 1.8 | dp | O(n² + kn log n) | AC | 0.125 s | 6548 KB | 11291210 |
| [1900_dp.py](1900_dp.py) | Python 3.12 x64 | dp | O(n² + kn log n) | AC | 0.250 s | 10272 KB | 11291207 |
| [1900_dp.rs](1900_dp.rs) | Rust 1.75 x64 | dp | O(n² + kn log n) | AC | 0.031 s | 4996 KB | 11291212 |
| [1900_dp_bruteforce.cpp](1900_dp_bruteforce.cpp) | G++ 13.2 x64 | dp, bruteforce | O(kn²) | AC | 0.046 s | 3156 KB | 11315871 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1900_dp_optimized.go](1900_dp_optimized.go) | Go 1.14 x64 | dp | O(n² + kD log(D + 1)) | AC | 0.046 s | 1580 KB | 11315676 |
| [1900_dp_optimized.py](1900_dp_optimized.py) | Python 3.12 x64 | dp | O(n² + kD log(D + 1)) | AC | 0.343 s | 1508 KB | 11315679 |
