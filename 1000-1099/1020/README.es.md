# 1020. La longitud de un hilo alrededor de clavos redondos

[Timus 1020](https://acm.timus.ru/problem.aspx?space=1&num=1020) · dificultad 100 · geometry

Problema original de la Segunda Competición por Equipos de Programación para Escolares de la Región de Sverdlovsk, 7 de octubre de 2000. Autores originales: Alexander Petrov y Nikita Shamgunov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N` cabezas redondas de clavos (`1 ≤ N ≤ 16`) del mismo radio `R` están en
los vértices de un polígono convexo, dadas en orden alrededor de él (en
sentido horario o antihorario); las cabezas no se solapan y las coordenadas
no superan 100 en valor absoluto. Un hilo se tensa alrededor de todas las
cabezas. Halla su longitud redondeada a dos decimales.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y el número real `R`, y luego `N` líneas con las coordenadas reales de
los centros, en orden alrededor del polígono.

## Salida

La longitud del hilo con dos decimales.

## Evaluación

Los casos locales finitos exigen un número no negativo con exactamente dos decimales. Los casos ordinarios requieren igualdad exacta. La regresión del límite de redondeo admite las salidas conocidas 14.28 o 14.29; la del radio enorme permite ocho ULP de binary64 a la magnitud esperada. Estos dos márgenes específicos ejercitan las limitaciones aceptadas; no demuestran precisión de céntimos en todo el dominio ni describen el juez original.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 1
0 0
3 0
0 4
```

Salida:

```
18.28
```

### Ejemplo 2

Entrada:

```
1 2.5
1.5 -2.0
```

Salida:

```
15.71
```

## Limitación numérica aceptada para este archivo

El enunciado original no fija un máximo para R. Con un solo clavo, la
condición de no solapamiento tampoco lo limita. Estas implementaciones
conservan binary64: con un radio enorme, como R = 10^15, no garantizan
centésimas correctas aunque impriman dos decimales. La circunferencia exacta
se redondea a 6283185307179586.48; binary64 no representa las centésimas a
esa escala. El formato decimal no recupera la precisión ya perdida.
Radios aún mayores también pueden desbordar binary64; la limitación aceptada
para radios enormes abarca su precisión y su rango de representación.

El propietario del archivo aceptó explícitamente esta limitación en vez de
añadir aritmética de precisión arbitraria a todas las versiones sencillas y
optimizadas. Es una excepción del archivo, no una cota del enunciado ni una
garantía decimal para todo su dominio. El comprobador local con margen ULP no
demuestra el redondeo correcto de centésimas para radios enormes.

## Error de redondeo en el límite aceptado para este archivo

Coordenadas finitas ordinarias también pueden quedar muy cerca de un límite
de redondeo. Con N=2, R=1 y centros (87,0), (91.000907346410207,0), la longitud
exacta es 14.2850000000000004769... y se redondea a 14.29. La conversión y
aritmética binary64 hacen que estas implementaciones impriman 14.28. Es
error ordinario de coma flotante con la misma fórmula geométrica.

El propietario acepta explícitamente esta limitación en la última centésima
y conserva double en todos los lenguajes. No se garantiza el redondeo decimal
estrictamente correcto para toda entrada real. El comprobador local, más
tolerante, tampoco demuestra exactitud hasta la centésima. Los demás requisitos
del algoritmo y del dominio de entrada siguen vigentes.

## Solución

El hilo está formado por segmentos rectos y arcos. Cada segmento recto es
tangente por fuera a dos cabezas vecinas, así que es el lado entre sus
centros desplazado hacia fuera `R`: su longitud es la del lado del polígono.
En cada clavo el hilo gira de la dirección de un lado a la del siguiente por
un arco de radio `R`, tanto como el ángulo exterior del polígono en ese
vértice. Los ángulos exteriores de un polígono convexo suman una vuelta
completa, `2π`, así que todos los arcos juntos forman una circunferencia de
radio `R`.

Respuesta: el perímetro del polígono más `2πR`, `O(N)`.

La cota `O(N)` cuenta operaciones geométricas sobre coordenadas flotantes.
Las bases guardan `O(N)` coordenadas; C++ y Java optimizados solo conservan
el primer punto y el anterior, con estado geométrico `O(1)`. Python y Rust
guardan toda la entrada, añadiendo `O(I)` bytes para prepararla, donde `I`
es su longitud. Java optimizado también tiene un búfer creciente del token
actual `O(T)`, con `T` igual al token más largo, más búferes fijos. Leer
procesa `O(I)` bytes; convertir tokens numéricos tiene un coste adicional
según su longitud. Aquí `N <= 16`.

Detalles a tener en cuenta:

- `N = 1`: el hilo es solo la circunferencia `2πR`; `N = 2`: el «perímetro»
  es la distancia de ida y vuelta;
- el polígono puede venir en sentido horario; a la fórmula le da igual;
- imprime exactamente dos decimales.

## Soluciones optimizadas

C++ recorre el polígono al leer las coordenadas, guardando solo el primer punto y el anterior. Java conserva el perímetro incremental y reutiliza una matriz de caracteres ampliable para el número actual. Double.parseDouble sigue recibiendo una String nueva; no es un lector propio de coma flotante. El búfer fijo tiene1 KB y la salida usa BigDecimal.valueOf(length), escala dos, HALF_UP y toPlainString. El formato no recupera precisión perdida en binary64. Las limitaciones numéricas aceptadas arriba se aplican a todas las versiones.

Se conservan las bases legibles y se usan los recibos de código exacto de las tablas según los [criterios compartidos](../../RATING_CRITERIA.md).

## Notas por lenguaje

La misma fórmula en todos los lenguajes. La solución simple en Java lee
e imprime con `Locale.US`, para que el separador decimal sea un punto.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1020_geometry.cpp](1020_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 224 KB | 11278243 |
| [1020_geometry.go](1020_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 1084 KB | 11278244 |
| [1020_geometry.java](1020_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 2096 KB | 11278246 |
| [1020_geometry.py](1020_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.062 s | 392 KB | 11278245 |
| [1020_geometry.rs](1020_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 264 KB | 11278249 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1020_geometry_optimized.cpp](1020_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 156 KB | 11303701 |
| [1020_geometry_optimized.java](1020_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.093 s | 796 KB | 11326599 |
