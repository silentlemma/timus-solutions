# 1125. Deshacer cambios de color a distancias enteras en una cuadrícula

[Timus 1125](https://acm.timus.ru/problem.aspx?space=1&num=1125) · dificultad 236 · bitmask

Problema original de Dmitry Filimonenkov, del sexto concurso universitario de programación de la Universidad Estatal de los Urales, 21 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un campo de `M × N` celdas unitarias (`0 ≤ M, N ≤ 50`) está pintado de
negro (`B`) y blanco (`W`). Cada vez que se visita una celda, cambian de
color todas las celdas cuyo centro está a distancia entera de su centro,
incluida la propia celda visitada (distancia 0). Dados los colores
finales y cuántas veces se visitó cada celda (hasta `2·10^9`), imprime los
colores iniciales.

Límite de tiempo: 0,25 segundos. Límite de memoria: 64 MB.

## Entrada

`M N`, luego `M` líneas con los colores finales y luego `M` líneas de `N`
números de visitas.

## Salida

`M` líneas con los colores iniciales.

## Evaluación

El verificador local compara las M filas tras quitar los espacios de los extremos. Para M > 0 y N = 0 exige exactamente M líneas vacías tras normalizar los saltos de línea. Para M = 0 acepta la salida vacía o con solo espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 5
BWWBW
WBBWB
BBWWW
WBWBW
1999999999 2 0 8 2000000000
0 4 6 0 2
2 0 0 4 0
0 0 2 8 0
```

Salida:

```
WBBWB
BBBWB
WBWWW
BBWBB
```

## Solución

La base didáctica preferida simula los cambios directamente. Un cambio
es XOR con uno: dos se anulan y el orden no importa, por lo que basta
la paridad de cada visita. Se generan todos los desplazamientos con signo
`(dr,dc)` posibles cuya longitud al cuadrado es un cuadrado perfecto,
incluido `(0,0)`. Por cada origen con visitas impares, se cambia cada
destino válido en esos desplazamientos.

Cada pareja a distancia entera tiene exactamente uno de ellos y aporta
una vez. Aplicar los mismos cambios a los colores finales recupera los
iniciales, pues cambiar color es su propia inversa. Con lados hasta 50,
`K≤405`: generación `O((M+N)²)` pruebas elementales, simulación `O(MNK)`
y espacio `O(1+M+MN+K)`. Los cinco programas nuevos usan celdas y coordenadas,
sin desplazar máscaras de filas, y cada uno tiene su propio Accepted.

## Soluciones optimizadas

Cambiar color es XOR con uno: dos cambios se anulan y el orden no
importa. Conservamos solo la paridad de visitas. Sea `R[r]` la máscara de
visitas impares de la fila `r`. Para cada desplazamiento `(dr,dc)` con
`dr²+dc²` cuadrado perfecto, desplazamos la fila fuente y hacemos XOR.
Recortamos a los `N` bits inferiores. Cada pareja fuente-destino aparece
una vez, y deshacer un cambio es el mismo cambio: aplicar esa paridad
a los colores finales recupera los iniciales.

Con K desplazamientos con signo, desplazar filas cuesta O(1+M+N+MN+MK) operaciones de máscara. C++ y Python agrupan los ejes. A las paridades de columnas se aplica XOR con la máscara completa si la fila es impar y después con la propia fila para contar el origen una vez. Para cada par positivo se desplaza a ambos lados el XOR de las dos filas fuente, con ceros fuera del tablero. Para P pares son O(1+M+N+MN+MP) operaciones y O(MN+M+N+P) espacio más tablas fijas. Los desplazamientos de Python pueden abarcar varias palabras.

Las cotas incluyen la preparación y los separadores de filas. Si N = 0, incluso un tablero vacío requiere M saltos de línea. Si M = 0, no hay filas que imprimir.

## Notas por lenguaje

Cada lenguaje incluye simulación y máscaras básicas. Las últimas ocupan O(MN+M+K). Rust optimizado recorre pares de filas y consulta una tabla de cuadrados para probar desplazamientos horizontales. Con capacidad fija por lado S = 50, usa O(M²N+S²) tiempo y O(S²) espacio. Hace más comprobaciones de distancia para evitar la lista de desplazamientos. Cada fila cabe en un u64. Rust consumió menos memoria que ambas bases. Agrupar signos en C++ y Python también ahorró memoria frente a las máscaras básicas. Las dos versiones de máscaras en Python empataron en tiempo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1125_simulation.cpp](1125_simulation.cpp) | G++ 13.2 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.001 s | 136 KB | 11308651 |
| [1125_simulation.go](1125_simulation.go) | Go 1.14 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.015 s | 1144 KB | 11308665 |
| [1125_simulation.java](1125_simulation.java) | Java 1.8 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.093 s | 536 KB | 11308659 |
| [1125_simulation.py](1125_simulation.py) | Python 3.12 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.093 s | 564 KB | 11308679 |
| [1125_simulation.rs](1125_simulation.rs) | Rust 1.75 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.015 s | 200 KB | 11308669 |
| [1125_bitmask.cpp](1125_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.001 s | 456 KB | 11279311 |
| [1125_bitmask.go](1125_bitmask.go) | Go 1.14 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.031 s | 1092 KB | 11279315 |
| [1125_bitmask.java](1125_bitmask.java) | Java 1.8 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.078 s | 968 KB | 11279320 |
| [1125_bitmask.rs](1125_bitmask.rs) | Rust 1.75 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.015 s | 240 KB | 11279322 |
| [1125_bitmask.py](1125_bitmask.py) | Python 3.12 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.046 s | 900 KB | 11279316 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1125_bitmask_optimized.py](1125_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(1+M+N+MN+MP), P ≤ 52 | AC | 0.046 s | 580 KB | 11308647 |
| [1125_bitmask_optimized.cpp](1125_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(1+M+N+MN+MP), P ≤ 52 | AC | 0.001 s | 132 KB | 11308644 |
| [1125_bitmask_optimized.rs](1125_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O(M²N+S²) time; O(S²) space | AC | 0.001 s | 52 KB | 11325540 |
