# 1701. Ostap y sus socios

[Timus 1701](https://acm.timus.ru/problem.aspx?space=1&num=1701) · dificultad 639 · dsu

Problema original de Dmitry Ivankov, del XIII Campeonato de los Urales de Programación Competitiva, 4 de abril de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un cuaderno contiene afirmaciones «el empleado i gana d más que el
empleado j». El empleado 0, Vasili, gana 0, y nadie más gana más de
10⁹ (ni menos de 0). Hallar salarios que cumplan todas las
afirmaciones, o el número de la primera afirmación que no puede
cumplirse junto con las anteriores.

Límite de tiempo: 2 segundos. Memoria: 64 MB.

## Entrada

n y m (1 ≤ n, m ≤ 50000), y luego m afirmaciones i j d
(0 ≤ i, j < n; |d| ≤ 20000).

## Salida

Si las m afirmaciones son factibles, Possible en la primera línea y n salarios enteros, uno por línea en orden 0..n−1. Todos en[0,10^9], empleado 0 recibe 0; cualquier asignación válida sirve. Si no, solo Impossible after i statements, con i desde 1 como primer prefijo inviable; las i−1 anteriores aún deben ser viables.

## Evaluación

El manifiesto usa `judging: checker`. Para Possible exige n enteros, empleado 0 igual 0, límites y todas las igualdades. Puede variar el blanco entre salarios aunque el enunciado pide uno por línea. Para Impossible confía en la primera línea esperada para el primer índice inviable, la compara tras quitar blancos externos y ahora rechaza toda línea adicional no vacía; blancos finales son inocuos. No resuelve prefijos independientemente ni ejecuta un Accepted. `python tests/checker.py --self-test` cubre ambas ramas y el antiguo hueco de salida extra. Tres ejemplos propios; anteriores conservados 13–15.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 3
1 2 4
2 0 7
3 1 -2
```

Salida:

```
Possible
0
11
7
9
```

### Ejemplo 2

Entrada:

```
2 3
1 0 6
0 1 -6
1 0 5
```

Salida:

```
Impossible after 3 statements
```

### Ejemplo 3

Entrada:

```
3 2
1 2 7
1 0 6
```

Salida:

```
Impossible after 2 statements
```

## Solución

Se procesan las afirmaciones en orden con una unión-búsqueda con pesos.
Cada empleado guarda la diferencia entre su salario y el de su padre,
así que salary(x) = salary(root) + offset(x) tras comprimir el camino.
Cada conjunto guarda además el rango de valores que puede tomar el
salario de su raíz para que todos sus salarios queden en 0 … 10⁹. El
conjunto de Vasili empieza con el único valor 0.

Una afirmación salary(i) − salary(j) = d dentro de un conjunto debe
concordar con los desplazamientos. Entre dos conjuntos fija
salary(rⱼ) = salary(rᵢ) + shift. El rango de la raíz unida es el rango
antiguo intersecado con el de la otra raíz desplazado en −shift, y un
rango vacío significa que la afirmación lo rompe todo. Al final cada
raíz toma el menor valor de su rango y todos los salarios salen de los
desplazamientos. `O((n + m) α(n))`.

Espacio auxiliar: DSU didáctica guarda cinco arreglos n(parent,size,offset,low,high). C++ dos int/tres long long; Go x64 actual dos int nativos/tres int64; Java dos int/tres long:32 n/40 n/32 n bytes de contenido, antes de contenedores/búferes. C++/Go/Rust didácticos guardan camino temporal O(log(n+1)) por unión por tamaño; Java hace pasadas escalares y Python lista temporal. C++/Java acumulan B caracteres, Go escribe con búfer.

Python didáctico lee 3 m+2 tokens bytes y guarda cinco listas, valores boxed y salida: O(I+m+n+B). Rust didáctico retiene entrada y 3 m+2 i64, cinco arreglos n y salida completa, O(I+m+n+B). DSU O(n) no implica memoria total O(n).

C++/Go/Rust optimizados usan cuatro campos 32 bits por empleado, Java cuatro arrays int:16 n bytes, más I/O y find recursivo de profundidad logarítmica. C++ parser 8192, Go búferes/10 dígitos, Rust línea reutilizada/`BufWriter`, Java flujos/10 dígitos. Python optimizado lee en streaming con cuatro listas y path halving escalar; join consume su generador y materializa O(n) cadenas y B caracteres. Contar línea actual/búferes. Salarios≤10 dígitos dan B≤9+11 n, salida O(n) aquí. Sin matriz n×n.

Trampas:

- una afirmación puede contradecir solo los límites, no las demás
  afirmaciones: en el tercer ejemplo la segunda deja un salario
  negativo;
- una afirmación puede comparar a un empleado consigo mismo, y entonces
  d debe ser 0 (test 05);
- el límite superior nunca actúa aquí, pues |d| ≤ 20000 y a lo sumo
  49999 enlaces mantienen toda diferencia por debajo de 10⁹, pero el
  inferior sí;
- las búsquedas comprimen caminos sin recursión; la unión por tamaño
  mantiene poca profundidad.

Pruebas independientes reconstruyen el grafo de igualdades, asignan potenciales por recorrido e intersecan límites por componente, localizando primer prefijo inviable sin DSU ponderada. El checker depende del índice Impossible esperado.

## Soluciones optimizadas

La versión en C++ guarda un registro por empleado. En la raíz, el campo del padre contiene el tamaño negativo del componente. En los demás nodos contiene el índice del padre. La compresión de caminos acumula la diferencia salarial hasta la raíz y la unión por tamaño limita la profundidad de la recursión. Un búfer de bytes lee las comparaciones sin crear cadenas para los números. El tiempo es O((n + m) α(n)) y el espacio es O(n). Las métricas corresponden al envío 11316975.

La versión en Python lee las afirmaciones línea por línea y acorta los caminos a la mitad en la estructura de conjuntos disjuntos con pesos. Conserva los datos de los componentes y los sueldos para la salida. Usa O(n) de espacio. Las métricas corresponden al envío 11317043.

Rust lee una comparación por vez y reutiliza el búfer de línea. Cada registro de la estructura de conjuntos disjuntos guarda el padre o el tamaño negativo, el desplazamiento al padre y el intervalo salarial factible de una raíz. El envío 11317269 tardó 0,046 s y usó 992 KB frente a 0,031 s y 5152 KB en la base.

Go analiza las comparaciones byte a byte desde un búfer. La estructura de conjuntos disjuntos con pesos guarda cuatro enteros de 32 bits por empleado y reutiliza un búfer de dígitos al escribir los salarios. El envío 11317271 tardó 0,015 s y usó 1712 KB frente a 0,109 s y 5968 KB en la base.

Java analiza las comparaciones desde un búfer de bytes y guarda los datos de los conjuntos disjuntos en cuatro arreglos de enteros. Reutiliza un búfer de dígitos para los salarios. El envío 11317272 tardó 0,125 s y usó 1320 KB frente a 0,14 s y 6400 KB en la base.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11318326 · Java 1.8 №11318331 · Python 3.12 x64 №11318337 · Rust 1.75 x64 №11318346.

## Notas por lenguaje

Se usan [criterios comunes](../../RATING_CRITERIA.md). Solo C++928 KB/Rust 992 KB optimizados comparan tiempo; otras ocho filas ambas. C++ cubre con registros(tiempo 1/36), didáctico 17/36/12/36 falla. Java cinco rivales exactos, tercero #7639002(0.280 s /5068 KB), límites 0.3220 s /5828.20 KB: optimizado 0.125 s /1320 KB cumple ambos, didáctico 0.140 s /6400 KB falla memoria.

CPython siete exactos, tercero #11125593(0.312 s /15584 KB), límites 0.35880 s /17921.60 KB: optimizado 0.234 s /7652 KB cumple ambos, didáctico 0.343 s /18168 KB falla memoria. Top diez ordinario no sustituye muestras pequeñas. Rust sin rival actual pero uno antiguo Rust 1.45 tras ampliar versiones: ambas fuentes cumplen puestos ordinarios. Go sin rival elegible ni ampliando versiones: numérico desconocido. Aprobación cualitativa de Go optimizado exacto frente a C++ Accepted revalidada privadamente; conservar marca y explicación desconocida. No se afirma fallo medido para optimizados Python/Rust/Java. Pares Accepted y sencillos conservados.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1701_dsu.cpp](1701_dsu.cpp) | G++ 13.2 x64 | dsu | O((n + m) α(n)) | AC | 0.109 s | 2768 KB | 11318326 |
| [1701_dsu.go](1701_dsu.go) | Go 1.14 x64 | dsu | O((n + m) α(n)) | AC | 0.109 s | 5968 KB | 11322029 |
| [1701_dsu.java](1701_dsu.java) | Java 1.8 | dsu | O((n + m) α(n)) | AC | 0.14 s | 6400 KB | 11318331 |
| [1701_dsu.py](1701_dsu.py) | Python 3.12 x64 | dsu | O((n + m) α(n)) | AC | 0.343 s | 18168 KB | 11318337 |
| [1701_dsu.rs](1701_dsu.rs) | Rust 1.75 x64 | dsu | O((n + m) α(n)) | AC | 0.031 s | 5152 KB | 11318346 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1701_dsu_optimized.cpp](1701_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((n + m) α(n)) | AC | 0.015 s | 928 KB | 11316975 |
| [1701_dsu_optimized.go](1701_dsu_optimized.go) \* | Go 1.14 x64 | dsu | O((n + m) α(n)) | AC | 0.015 s | 1712 KB | 11317271 |
| [1701_dsu_optimized.java](1701_dsu_optimized.java) | Java 1.8 | dsu | O((n + m) α(n)) | AC | 0.125 s | 1320 KB | 11317272 |
| [1701_dsu_optimized.py](1701_dsu_optimized.py) | Python 3.12 x64 | dsu | O((n + m) α(n)) | AC | 0.234 s | 7652 KB | 11317043 |
| [1701_dsu_optimized.rs](1701_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O((n + m) α(n)) | AC | 0.046 s | 992 KB | 11317269 |

\* Accepted. Go no tiene rival elegible: clasificación numérica desconocida. Aprobación cualitativa privada ligada al código; conservar marca no afirma fallo medido.
