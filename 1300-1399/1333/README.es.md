# 1333. Área cubierta por discos dentro de un cuadrado unitario

[Timus 1333](https://acm.timus.ru/problem.aspx?space=1&num=1333) · dificultad 219 · geometry

Problema original de Den Raskovalov, del Décimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 16 de octubre de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hasta 10 bombas caen sobre el cuadrado unidad 0 ≤ x, y ≤ 1. Cada una
alcanza un disco de centro (x, y) y radio r, todos entre 0 y 1. Hay que
imprimir la parte del cuadrado alcanzada por al menos una bomba, en
porcentaje, con un error de un punto como mucho.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el número N de discos (0 ≤ N ≤ 10). Cada una de las N líneas siguientes da tres números reales x, y y r en [0, 1].

## Salida

El porcentaje del cuadrado alcanzado.

## Comprobación

Se imprime un porcentaje. Interpretamos la precisión solicitada como un punto porcentual. Por separado, el comprobador local float:0.01 compara un valor finito con tolerancia de 0,01·max(1, |referencia|) puntos porcentuales. La cota de integración no garantiza esta tolerancia distinta para todas las entradas.

## Ejemplos

### Ejemplo 1

Entrada:

```
1
0.4 0.6 0.25
```

Salida:

```
19.634954
```

### Ejemplo 2

Entrada:

```
2
0.5 0 0.3
0.5 0.4 0.3
```

Salida:

```
36.216537
```

## Solución

Para x fijo, el disco `(cx,cy,r)` aporta el intervalo vertical
`cy±sqrt(r²−(x−cx)²)` si `|x−cx|<r`, recortado a `[0,1]`. Ordenarlos por
su extremo inferior y añadir solo la parte más allá del mayor extremo
ya cubierto calcula su unión f(x), contando solapes/repeticiones una
vez. Radio cero no aporta área. La respuesta es `100∫₀¹ f(x)dx`.
Las cinco bases usan S=20000 franjas y puntos medios:
`area≈Σ f((k+1/2)/S)/S`. Tiempo `O(SN log N)`, espacio O(N) más entrada
y salida. Se conservan exactamente los bytes de las cinco fuentes.

Hay una cota determinista. El intervalo de un disco crece por inclusión
hasta su centro y luego decrece; su variación de diferencia simétrica
suma como máximo 4r. Recortar no la aumenta. El cambio de una unión
está contenido en la unión de los cambios individuales: variación total
de f como máximo `4Σr`. En una franja de ancho h, el error integral del
punto medio es como máximo h/2 por la variación local, pues cada cambio
izquierdo/derecho afecta como máximo media franja. Sumando,
`|area−midpoint|≤2Σr/S`. Con N≤10,r≤1,S=20000, la cota en aritmética real
es 0,1 puntos porcentuales, dentro del punto permitido.

## Soluciones optimizadas

C++, Go, Java y Python usan S = 4096 franjas. Incluso con diez radios unitarios la cota antes del redondeo es 2000/4096 < 0,489 puntos porcentuales. C++, Go y Java ordenan arreglos pequeños por inserción. Rust también, pero mantiene 20000 franjas. En estas cuatro variantes ordenar cuesta O(N²) por franja. Python usa O(N log(N+1)). Se suma trabajo constante por franja incluso con N = 0 y O(I) para leer I bytes.

## Notas por lenguaje

Las cinco variantes fueron más rápidas. Python usó algo más de memoria y las demás menos. El barrido guarda O(N) intervalos aparte de los búferes de entrada. Sin rivales comparables en Rust, se revisaron el algoritmo y el código frente a C++ sin asignar posición numérica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1333_geometry.cpp](1333_geometry.cpp) | G++ 13.2 x64 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.031 s | 224 KB | 11285016 |
| [1333_geometry.go](1333_geometry.go) | Go 1.14 x64 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.046 s | 5944 KB | 11285017 |
| [1333_geometry.java](1333_geometry.java) | Java 1.8 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.187 s | 6560 KB | 11285019 |
| [1333_geometry.py](1333_geometry.py) | Python 3.12 x64 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.156 s | 504 KB | 11285018 |
| [1333_geometry.rs](1333_geometry.rs) | Rust 1.75 x64 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.046 s | 268 KB | 11285021 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1333_geometry_optimized.cpp](1333_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(S(1+N²)), S=4096 | AC | 0.015 s | 136 KB | 11308499 |
| [1333_geometry_optimized.go](1333_geometry_optimized.go) | Go 1.14 x64 | geometry | O(S(1+N²)), S=4096 | AC | 0.015 s | 1116 KB | 11308504 |
| [1333_geometry_optimized.java](1333_geometry_optimized.java) | Java 1.8 | geometry | O(S(1+N²)), S=4096 | AC | 0.093 s | 600 KB | 11308510 |
| [1333_geometry_optimized.py](1333_geometry_optimized.py) | Python 3.12 x64 | geometry | O(S(1+N log(N+1))), S=4096 | AC | 0.109 s | 564 KB | 11308516 |
| [1333_geometry_optimized.rs](1333_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(S(1+N²)+I), S=20000 | AC | 0.031 s | 132 KB | 11325547 |
