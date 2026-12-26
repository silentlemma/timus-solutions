# 1489. Puntos en un paralelepípedo

[Timus 1489](https://acm.timus.ru/problem.aspx?space=1&num=1489) · dificultad 384 · geometry

Problema original de Vladislav Isenbaev y Alexander Toropov, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una caja A × B × C (1 ≤ A, B, C ≤ 1000) se recorta como un desarrollo en
cruz: una columna de anchura A, con x entre C y C + A, que tiene de
abajo arriba caras de alturas B, C, B y C, y dos solapas C × B a los
lados de la tercera cara. En el desarrollo se marcan dos puntos
distintos con dos decimales. Hay que hallar la distancia entre ellos
una vez montada la caja, con error de 10⁻⁶.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene los enteros A, B y C. La segunda y la tercera contienen los dos puntos distintos como x y, con exactamente dos cifras tras cada punto decimal. Ambos están en el desarrollo descrito.

## Salida

La distancia.

## Evaluación

Las pruebas del repositorio comparan tokens numéricos con |resultado-referencia| <= 0.000001·max(1,|referencia|), rechazan valores no finitos y comparan exactamente los tokens no numéricos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 4 2
3.00 8.00
3.00 2.00
```

Salida:

```
2.0000000000000000
```

## Solución

Se pone en el suelo la tercera cara de la columna: su esquina (C, B + C)
va al origen, y un punto (x, y) de ella a (x − C, y − B − C, 0). Las
cuatro caras laterales se levantan desde ella por aristas comunes, así que la
distancia de un punto a esa arista pasa a ser su altura:

- la solapa izquierda da (0, y − B − C, C − x), la derecha
  (A, y − B − C, x − C − A);
- la cara bajo el suelo da (x − C, 0, B + C − y), la de encima
  (x − C, B, y − 2B − C);
- la cara inferior de la columna se pliega a través de la cara bajo el
  suelo y se convierte en la tapa:
  (x − C, B − y, C).

Los puntos de una arista común reciben la misma posición desde
cualquiera de las dos caras. La respuesta es la distancia en línea
recta entre las dos posiciones. Leer las coordenadas en centésimas
hace exactas las caras. `O(1)`.

Detalles a tener en cuenta:

- la distancia es en línea recta a través de la caja, no por su
  superficie (pruebas 01, 03);
- dos puntos distintos del desarrollo pueden pegarse en un mismo punto
  de la caja, y entonces la respuesta es 0 (pruebas 02, 05);
- los extremos de la columna y de las solapas se convierten en aristas
  de la tapa o de las caras laterales (pruebas 04, 05).

## Soluciones optimizadas

Java interpreta coordenadas con signo directamente como centésimas enteras, completa cero o una cifra fraccionaria y aplica las mismas seis fórmulas de plegado. La selección de cara, coordenadas escaladas y distancia cuadrada son enteras exactas; el cuadrado cabe en long. La raíz, división por escala de coordenadas y multiplicación por escala de salida usan double. Math.round produce unidades enteras para formatear directamente doce decimales. Go también mantiene exactas las caras y el cuadrado en centésimas, y usa coma flotante para raíz, escala de salida y redondeo antes de formatear ocho decimales. Sus lecturas y escrituras directas reintentan interrupciones y completan operaciones parciales. Python conserva la geometría y vacía ambos flujos antes de os._exit, evitando el cierre del intérprete tras escribir la respuesta completa. Todos usan espacio constante en el dominio fijo. Los envíos optimizados indicados mejoran tiempo, o empatan con menor memoria, frente a sus bases; una ejecución no demuestra ganancias reproducibles.

## Notas por lenguaje

C++ y Rust básicos ya aportan cobertura admisible. Python tiene una optimización admisible distinta y conserva su base legible. Java básico sigue como docente y su optimizado aporta la cobertura admisible. Go no tiene rivales numéricos elegibles y usa una aprobación explícita del algoritmo de su fuente optimizada exacta frente a la referencia C++ Accepted. El puesto numérico sigue desconocido y no se inventa. La tabla conserva juntos tiempo y memoria de cada fuente. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md), incluidas muestras pequeñas, tick y excepción de memoria estrictamente por debajo de 1024 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1489_geometry.cpp](1489_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 208 KB | 11287173 |
| [1489_geometry.go](1489_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.046 s | 1120 KB | 11287175 |
| [1489_geometry.java](1489_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 1892 KB | 11287179 |
| [1489_geometry.py](1489_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.093 s | 572 KB | 11287178 |
| [1489_geometry.rs](1489_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 256 KB | 11287180 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1489_geometry_optimized.go](1489_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.046 s | 284 KB | 11311209 |
| [1489_geometry_optimized.java](1489_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 384 KB | 11327529 |
| [1489_geometry_optimized.py](1489_geometry_optimized.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 896 KB | 11328558 |
