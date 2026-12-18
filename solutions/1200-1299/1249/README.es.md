# 1249. ¿Son rectángulos todas las zonas oscuras?

[Timus 1249](https://acm.timus.ru/problem.aspx?space=1&num=1249) · dificultad 221 · implementation

Problema original de Nikita Shamgunov y Leonid Volkov, del Concurso Abierto por Equipos de la Universidad Estatal de los Urales, 15 de marzo de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se da una imagen binaria `N × M` de como máximo 3000 filas y 3000 columnas. Decide si cada componente de unos conectados por lados es un rectángulo lleno paralelo a los ejes. Tocar solo una esquina no conecta celdas. Tiempo: 2,5 segundos. Memoria: 4 MB.

## Entrada

La primera línea contiene los enteros N y M. Cada una de las N líneas siguientes contiene M ceros o unos separados por espacios.

## Salida

Imprime `Yes` si cada componente es un rectángulo lleno; en otro caso, `No`.

## Evaluación

Comparación por tokens: `Yes` o `No` con las mayúsculas indicadas. Los espacios de formato no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 3
1 1 1
1 0 1
```

Salida:

```
No
```

### Ejemplo 2

Entrada:

```
3 4
1 1 0 1
1 1 0 1
0 0 0 1
```

Salida:

```
Yes
```

## Solución

Una ventana 2 × 2 con exactamente tres celdas oscuras pertenece a una
misma componente que no puede ser un rectángulo lleno. Recíprocamente,
el borde de una componente conectada por lados que no llena un rectángulo
tiene una esquina entrante, también alrededor de un hueco. Esa esquina
produce una ventana con tres celdas oscuras. Basta prohibir esas ventanas.

Se guardan filas adyacentes y se comprueba cada ventana 2×2 al llegar su última celda. Nativos sencillos examinan celdas, Python representa filas por enteros bitset. Lectura O(NM), estado de fila O(M) entradas o bits Python más línea actual. Una imagen máxima 3000×3000 de un byte/píxel ocupa 9000000 bytes y supera 4 MiB; imágenes pequeñas caben, e incluso la máxima empaquetada en bits puede caber. No toda imagen completa es imposible de guardar: el flujo evita el peor almacenamiento no comprimido. Contacto solo en esquina no conecta componentes.

Otra prueba usa los tramos oscuros maximales de filas vecinas. Si se solapan deben tener los mismos extremos. En otro caso una columna del borde común junto a otra con una sola celda oscura forma una ventana prohibida. Toda cadena conexa de tramos solapados apila así intervalos idénticos y llena su rectángulo.

La versión básica de Python alinea las cuatro celdas desplazando una copia de cada fila un bit a la derecha. El XOR de las cuatro máscaras selecciona cantidades impares, una o tres. Otra máscara exige dos celdas oscuras en una fila o al menos una en cada fila. Su intersección deja exactamente tres. La prueba por columnas de la sección siguiente usa menos operaciones de bits para la misma condición.

## Soluciones optimizadas

B marca las columnas con dos celdas oscuras (AND) y S las que tienen una sola (XOR). Una ventana prohibida contiene una columna de cada tipo. La máscara (B & (S >> 1)) | (S & (B >> 1)) comprueba ambos órdenes. Python quita los espacios y usa un entero por fila. C++ procesa 64 columnas a la vez y conserva dos indicadores entre palabras. Go lee bloques en filas de bytes y examina celdas vecinas.

## Notas por lenguaje

La lectura aún cuesta O(NM). C++ utiliza O(⌈M/64⌉) palabras, Python O(M) bits y la línea actual, y Go O(M) bytes más un búfer fijo. Con tiempos iguales, la variante de Go con lectura por bloques usó menos memoria.

Tanto C++ como Python usaron menos tiempo y memoria que sus versiones básicas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1249_implementation.cpp](1249_implementation.cpp) | G++ 13.2 x64 | implementation | O(N M) | AC | 0.562 s | 188 KB | 11331141 |
| [1249_implementation.go](1249_implementation.go) | Go 1.14 x64 | implementation | O(N M) | AC | 0.062 s | 1052 KB | 11331015 |
| [1249_implementation.java](1249_implementation.java) | Java 1.8 | implementation | O(N M) | AC | 0.125 s | 476 KB | 11331046 |
| [1249_implementation.py](1249_implementation.py) | Python 3.12 x64 | implementation | O(N M) | AC | 0.218 s | 1532 KB | 11283970 |
| [1249_implementation.rs](1249_implementation.rs) | Rust 1.75 x64 | implementation | O(N M) | AC | 0.046 s | 216 KB | 11331109 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1249_implementation_optimized.cpp](1249_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N M) | AC | 0.078 s | 132 KB | 11341743 |
| [1249_implementation_optimized.py](1249_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N M) | AC | 0.203 s | 1496 KB | 11341737 |
| [1249_implementation_parsing_optimized.go](1249_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(N M) time; O(M) row state + bounded input buffer | AC | 0.062 s | 816 KB | 11331016 |
