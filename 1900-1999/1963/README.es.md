# 1963. Puntos del borde en ejes de reflexión

[Timus 1963](https://acm.timus.ru/problem.aspx?space=1&num=1963) · difficulty 496 · geometry

Original problem from Open Ural FU Personal Contest 2013 | by Alexander Ipatov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dado un cuadrilátero simple en orden de borde, contar sus puntos de borde
distintos situados en algún eje de reflexión de la figura completa.
Puede ser cóncavo. Ninguna terna de vértices consecutivos es colineal y
los lados opuestos no se cortan. Límites: 1 segundo, 64 MB.

## Entrada

Cuatro líneas con coordenadas enteras x,y de los vértices en orden
cíclico. El valor absoluto de cada coordenada es como máximo 1000.

## Salida

Un entero: cantidad de puntos distintos del borde sobre ejes de simetría.
La reflexión respecto del eje debe conservar toda la figura.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
0 0
1 2
2 2
2 1
```

```
2
```

```
0 0
2 1
2 2
0 2
```

```
0
```

## Solución

En el primer ejemplo, reflejar en y=x fija (0,0) y (2,2), e intercambia
(1,2) con (2,1). Los dos vértices fijos del único eje dan 2. En el segundo
ejemplo ninguna de las cuatro reflexiones posibles de vértices conserva
el polígono, por lo que se obtiene 0.

Numerar los vértices p_i de 0 a 3. Una reflexión envía esquinas a esquinas
e invierte el orden del borde. Su permutación tiene la forma
i→(s−i) mod 4 para s=0,…,3: solo hay cuatro candidatos.

Si s es par, dos vértices opuestos quedan fijos y definen el eje. Si es
impar, se intercambian dos pares de vértices adyacentes y el eje pasa
por los puntos medios de esos lados opuestos. Guardar sus puntos A,B en
coordenadas dobles: un vértice es 2p y un punto medio es p+q. Así las
posiciones semienteras siguen siendo exactas. Omitir D=B−A si es cero.

Para cada par p,q de la permutación propuesta, comprobar

(p+q−A)×D=0 y (p−q)·D=0.

El producto vectorial indica que el punto medio está sobre el eje y el
escalar que el segmento es perpendicular. Juntos expresan exactamente
que p se refleja en q, también si p=q. Aceptar el candidato únicamente
si pasan los cuatro pares, usando enteros.

Toda simetría real satisface estos requisitos. A la inversa, la
permutación de orden cíclico invertido envía cada arista a su arista
correspondiente: conserva borde y región encerrada. La prueba también
vale para cuadriláteros cóncavos.

Un eje válido corta el borde precisamente en sus dos puntos definitorios:
vértices opuestos para s par o puntos medios para s impar. Otro cruce
obligaría a una arista a cortar una arista reflejada distinta fuera de
un vértice común, imposible en un polígono simple. Tampoco puede quedar
un lado entero sobre el eje, porque estas permutaciones no fijan dos
vértices consecutivos.

Insertar ambos puntos dobles de cada eje válido en un conjunto y devolver
el tamaño de la unión. Se cuentan puntos distintos sin suponer que las
intersecciones de ejes diferentes son distintas.

Tiempo `O(1)` y espacio `O(1)`: cuatro candidatos, cuatro pares por cada
uno y como máximo ocho puntos almacenados.

No asumir convexidad ni usar solo longitudes de lados o diagonales.
También importan los ejes por puntos medios de lados opuestos; sus
coordenadas pueden ser semienteras. Mantener el orden del borde: deben
preservarse las aristas, además del conjunto de vértices. No hacen falta
flotantes ni epsilon; las cuatro permutaciones inversas completan la lista.

## Soluciones optimizadas

Rust conserva las cuatro permutaciones de reflexión y pruebas enteras exactas. Hay como máximo ocho puntos de borde: un arreglo fijo y una búsqueda lineal corta sustituyen BTreeSet. Los extremos de la arista complementaria se indexan sin asignar Vec. Los puntos medios siguen duplicados como enteros; se conservan concavidades, direcciones nulas y puntos repetidos. Tiempo y espacio O(1), sin colecciones geométricas dinámicas. Una entrada C y getchar/putchar sustituyen también el String completo y la salida formateada. Se conservan las versiones sencillas; las otras cuatro familias reutilizan las admitidas.

Las bases aceptadas [1963_geometry.cpp](1963_geometry.cpp), [1963_geometry.go](1963_geometry.go), [1963_geometry.java](1963_geometry.java), [1963_geometry.py](1963_geometry.py) también cubren el conjunto rápido sin duplicar archivos. Sus bases de admisión guardadas según los [criterios comunes](../../RATING_CRITERIA.md) son diferentes:

- C++ usa 396 KB, por lo que solo se exige su puesto temporal compartido 1/25, dentro de los diez primeros habituales.
- Go sencillo usa 1100 KB y exige ambas métricas. Dos envíos ajenos en Go 1.14 x64 exacto seleccionan la segunda referencia, #10728445 (0,015 s, 968 KB). Sus límites son 0,031 s, incluido el margen mínimo de un tick, y 1113,20 KB. Nuestro par de 0,031 s y 1100 KB cumple ambos, incluida la igualdad en el límite temporal. El Go optimizado distinto usa 804 KB y solo exige tiempo.
- Java usa 1612 KB: tiempo 10/13 y memoria 9/13 cumplen ambos la regla habitual de los diez primeros.
- Python usa 652 KB y solo exige tiempo. Entre cuatro envíos ajenos en Python 3.12 x64 exacto, la tercera referencia #11183089 tarda 0,093 s; el límite efectivo con el margen mínimo de un tick es 0,109 s. Nuestro tiempo de 0,078 s cumple. Los 1024 KB de la referencia no cambian la exención determinada por nuestra memoria.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1963_parsing_optimized.go`. Se usa conversión directa por tipos con un búfer recargable de 256 bytes y salida compacta con escrituras completas. Los negativos se acumulan con signo, incluido el mínimo entero, sin reflexión de entrada ni despacho genérico de salida. Se eliminan duplicados entre como máximo ocho puntos de frontera en un arreglo fijo, conservando todas las pruebas de reflexión. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

Accepted #11329115 (Go 1.14 x64): **0.015 s / 804 KB**. Comparación archivada: `1963_geometry.go` (Go 1.14 x64) — 0.031 s / 1100 KB (#11292198).

## Notas por lenguaje

C++, Go, Java y Rust calculan productos cruzados y escalares con 64 bits. Python usa enteros exactos. C++, Go, Python y Rust originales eliminan duplicados con conjuntos. Java recorre una lista breve y Rust optimizado un arreglo fijo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1963_geometry.cpp](1963_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 396 KB | 11292196 |
| [1963_geometry.go](1963_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1100 KB | 11292198 |
| [1963_geometry.java](1963_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 1612 KB | 11328326 |
| [1963_geometry.py](1963_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 652 KB | 11328327 |
| [1963_geometry.rs](1963_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.031 s | 232 KB | 11292202 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1963_geometry_optimized.rs](1963_geometry_optimized.rs) \* | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 44 KB | 11315825 |
| [1963_parsing_optimized.go](1963_parsing_optimized.go) | Go 1.14 x64 | parsing | O(1) | AC | 0.015 s | 804 KB | 11329115 |

\* Rust está aceptado, pero su clasificación numérica es desconocida porque no hay envíos ajenos en Rust, tampoco con compiladores antiguos. La aprobación cualitativa existente, vinculada al fuente Rust optimizado, cubre la posición del lenguaje según los [criterios comunes](../../RATING_CRITERIA.md). El asterisco conservado indica la comparación numérica ausente, no un incumplimiento numérico medido.
