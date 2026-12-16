# 1874. Área máxima de un cuadrilátero sobre ejes perpendiculares

[Timus 1874](https://acm.timus.ru/problem.aspx?space=1&num=1874) · dificultad 199 · geometry

Problema original de Fedor Fominykh, del Concurso Regional de Programación por Equipos de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos lados adyacentes de un cuadrilátero están sobre los semiejes positivos y se encuentran en el origen. Los otros dos miden a y b. Halla el área máxima. El segmento vertical disponible mide más que a+b. Los límites son 0,5 s y 64 MB.

## Entrada

Una línea contiene dos enteros a y b con 1 ≤ a,b ≤ 10000.

## Salida

La mayor área, con al menos seis cifras tras el punto decimal.

## Evaluación

El comprobador local float:1e-6 espera un número finito a distancia máxima de 10⁻⁶·max(1, |referencia|). Se siguen exigiendo al menos seis cifras decimales.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 4
```

Salida:

```
14.735281374
```

## Solución

Sea c la diagonal entre los vértices de los ejes distintos del origen y t el ángulo entre a y b. Por el teorema del coseno, c² = a²+b²−2ab cos t. El triángulo rectángulo en el origen tiene área máxima c²/4 cuando sus catetos son iguales. Sumar el área del otro triángulo da una cota superior incluso en el caso cóncavo.

La cota es (a²+b²+2ab(sin t−cos t))/4. Como sin t−cos t ≤ √2 con igualdad a 135°, la respuesta es (a²+b²+2√2·ab)/4. Se toman catetos c/√2, dentro de la altura disponible porque c ≤ a+b. Se sitúa el otro triángulo al otro lado de c respecto del origen. Sus ángulos en la base son agudos, así que el pie de la altura cae dentro de c y al avanzar hacia fuera aumentan ambas coordenadas. La cota es alcanzable. Con 3 y 4 resulta 25/4+6√2.

## Soluciones optimizadas

Go utiliza llamadas al sistema con búferes fijos y redondea el área a millonésimas. Java reutiliza el búfer de 32 bytes para la salida. Multiplica exactamente la suma de cuadrados por 250000 en long y solo redondea ab·10⁶/√2. La suma cabe en int (≤ 2·10⁸) y el área escalada es menor que 1,21·10¹⁴. Ambas imprimen seis decimales. El código adicional de lectura y formato reduce la memoria medida en ambos lenguajes y el tiempo registrado en Java. Go empata en tiempo con su versión básica.

## Notas por lenguaje

La fórmula usa O(1) tiempo y espacio. Leer I bytes cuesta O(I) tiempo. Las versiones básicas imprimen nueve decimales y pueden almacenar toda la entrada, como en Rust.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1874_geometry.cpp](1874_geometry.cpp) | G++ 13.2 x64 | geometry | O(I) | AC | 0.015 s | 132 KB | 11309209 |
| [1874_geometry.go](1874_geometry.go) | Go 1.14 x64 | geometry | O(I) | AC | 0.031 s | 1136 KB | 11290968 |
| [1874_geometry.java](1874_geometry.java) | Java 1.8 | geometry | O(I) | AC | 0.140 s | 1832 KB | 11290975 |
| [1874_geometry.py](1874_geometry.py) | Python 3.12 x64 | geometry | O(I) | AC | 0.078 s | 452 KB | 11290970 |
| [1874_geometry.rs](1874_geometry.rs) | Rust 1.75 x64 | geometry | O(I) | AC | 0.031 s | 236 KB | 11309210 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1874_geometry_optimized.go](1874_geometry_optimized.go) | Go 1.14 x64 | geometry | O(I) | AC | 0.031 s | 304 KB | 11309758 |
| [1874_geometry_optimized.java](1874_geometry_optimized.java) | Java 1.8 | geometry | O(I) | AC | 0.093 s | 344 KB | 11328166 |
