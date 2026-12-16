# 1878. Alinear cuatro capas con el mínimo de giros de un cuarto de vuelta

[Timus 1878](https://acm.timus.ru/problem.aspx?space=1&num=1878) · dificultad 219 · implementation

Problema original de Denis Mukhametianov, del Concurso Regional por Equipos de Programación de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un rompecabezas consta de cuatro capas transparentes de 4 × 4 en un
eje común. Cada capa tiene cuatro cuadritos de color, uno de cada uno
de cuatro colores, colocados de modo que un cuarto de vuelta de la capa
lleva cada uno al cuadrante siguiente. Los cuatro cuadritos de cada capa
forman una órbita de ese giro. Todas las capas comparten el mismo orden
cíclico de colores en sentido horario, salvo rotación, como en el
[diagrama original de las capas](https://acm.timus.ru/image/get.aspx/a394d0eb-f9d5-4bc2-846a-74ef972e9e4b).
Vistas desde arriba, las capas
llenan la cuadrícula 4 × 4. Está resuelto cuando cada cuadrante de
2 × 2 es de un solo color. Un movimiento gira una capa 90° en cualquier
sentido. Dada la vista desde arriba, hay que hallar el menor número de
movimientos que lo resuelve.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Cuatro líneas con cuatro enteros 1..4 cada una: vista superior del puzzle físico. Distintos números representan distintos colores sin asociar un número con un color nombrado. Las órbitas y el orden cíclico compartido provienen del dibujo de capas; arrays arbitrarios de 16 etiquetas no son estados válidos adicionales.

## Salida

El menor número de movimientos.

## Evaluación

El manifiesto indica una comparación por tokens. La salida debe contener un único token idéntico al entero esperado. Los espacios pueden variar. Los tokens adicionales o los ceros iniciales cambian la respuesta.

Una prueba unitaria independiente inicia una búsqueda en anchura desde todos los tableros resueltos. Cada arista gira una capa de cuatro casillas 90° en cualquiera de los dos sentidos. La prueba comprueba las respuestas guardadas, verifica que cada tablero generado sea alcanzable y contrasta las dos soluciones en Python con las distancias mínimas en los 1536 tableros. El ejecutor principal usa la referencia de C++ para las entradas generadas.

## Ejemplos

### Ejemplo 1

Entrada:

```
1 1 1 2
3 4 3 2
3 2 1 2
3 4 4 4
```

Salida:

```
3
```

## Solución

Todas las capas comparten el mismo orden cíclico de colores, por lo que
alinear sus cuadritos de color 1 también alinea los demás colores.
Cada capa tiene exactamente un cuadrito de color 1, y su cuadrante
indica la orientación de la capa. Se numeran los cuadrantes en el orden
en que un cuarto de vuelta lleva un cuadrito por ellos (arriba a la
izquierda, arriba a la derecha, abajo a la derecha, abajo a la
izquierda). Está resuelto cuando los cuatro cuadritos de color 1 están
en el mismo cuadrante t. Una capa cuyo cuadrito está en el cuadrante p
necesita min(d, 4 − d) movimientos, con d = (p − t) mod 4. Se prueban
los cuatro t y se toma el más barato. `O(1)`.

Nuestro ejemplo tiene conteos de color 1 por cuadrantes por filas a,b,c,d=(2,1,0,1). Tanto destino superior izquierdo como derecho cuesta 3 movimientos, los dos inferiores 5. El mínimo es 3, con empate entre dos orientaciones resueltas.

Trampas:

- alinear solo el color 1 depende del orden cíclico común de los colores
  (como en la prueba 01); tener cada color una vez por capa no basta;
- en el estado resuelto el color 1 puede estar en cualquier cuadrante:
  el cubo puede quedar girado entero;
- una capa a media vuelta cuesta dos movimientos gire hacia donde gire;
- los cuadrantes deben numerarse en círculo, no por filas, para que las
  distancias salgan bien.

La solución en Python coincide con una búsqueda en anchura independiente
mediante giros de las capas físicas en los 1536 estados resolubles,
incluidas todas las correspondencias entre números y colores.

La segunda solución Python cuenta el color 1 por cuadrantes en orden de filas a, b, c, d. El coste para a es b+c+2d = 4−a+d y para el opuesto es 4−d+a. Elegir el mejor extremo de cada diagonal da 4−max(|a−d|, |b−c|). La fórmula en PyPy usó menos memoria pero más tiempo que la enumeración en CPython.

## Soluciones optimizadas

Java usa la fórmula de las diagonales y E/S por bytes. Go y Rust mantienen la enumeración de cuatro objetivos y leen y escriben bytes directamente.

En Java, cada etiqueta válida aporta un solo dígito distinto de cero. Omitir los ceros iniciales y los separadores conserva el índice de la celda incluso entre bloques de entrada. Bastan cuatro movimientos como máximo, así que la respuesta cabe en un dígito.

## Notas por lenguaje

Con I bytes de entrada el trabajo es O(I) y el tablero ocupa espacio fijo. Las tres variantes redujeron tanto tiempo como memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1878_implementation.cpp](1878_implementation.cpp) | G++ 13.2 x64 | implementation | O(I), fixed 16-cell work | AC | 0.015 s | 108 KB | 11309211 |
| [1878_implementation.go](1878_implementation.go) | Go 1.14 x64 | implementation | O(I), fixed 16-cell work | AC | 0.031 s | 1084 KB | 11291010 |
| [1878_implementation.java](1878_implementation.java) | Java 1.8 | implementation | O(I), fixed 16-cell work | AC | 0.140 s | 1668 KB | 11291012 |
| [1878_implementation.py](1878_implementation.py) | Python 3.12 x64 | implementation | O(I), fixed 16-cell work | AC | 0.093 s | 448 KB | 11341778 |
| [1878_implementation.rs](1878_implementation.rs) | Rust 1.75 x64 | implementation | O(I), fixed 16-cell work | AC | 0.046 s | 208 KB | 11309213 |
| [1878_math.py](1878_math.py) | PyPy 3.10 x64 | math | O(I), fixed 16-cell work | AC | 0.125 s | 292 KB | 11333970 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1878_math_optimized.java](1878_math_optimized.java) | Java 1.8 | math | O(I), fixed 16-cell work | AC | 0.093 s | 424 KB | 11341901 |
| [1878_implementation_optimized.rs](1878_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I), fixed 16-cell work | AC | 0.031 s | 52 KB | 11341859 |
| [1878_implementation_optimized.go](1878_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I), fixed 16-cell work | AC | 0.015 s | 292 KB | 11325658 |
