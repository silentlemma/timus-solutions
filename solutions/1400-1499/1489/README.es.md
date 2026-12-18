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

`1489_geometry_optimized.java`. Java mantiene el plegado entero de las seis caras de la red a coordenadas tridimensionales. Analiza coordenadas con signo directamente en centésimas, completando cero o una cifra fraccionaria hasta dos, sin cadenas, UTF-8 ni Long.parseLong. Dimensiones y coordenadas se escalan por 100; la distancia al cuadrado no supera 3*10^10 y es exacta en long. Solo la raíz final y división por 100 usan double; después emite doce decimales directamente, sin formato general. El error añadido queda muy por debajo de 1e-6. Entrada de 1024 bytes y salida de 64: tiempo y espacio auxiliar O(1). Conserva la geometría didáctica y los casos de plegado.

Accepted del código Java exacto #11327529 (Java 1.8): 0.109 s / 384 KB. La comparación guardada del grupo de compiladores del 2026-11-20 dio tiempo 4/22 y memoria 1/22; son puestos de una instantánea histórica. La política común actual solo compara tiempo por debajo de 1024 KB y esta versión Java optimizada cumple; no hay otra meta lingüística de primer puesto ni asterisco Java. El envío optimizado anterior #11324809 dio 0.125 s / 1068 KB, un par histórico separado, no las mediciones actuales de este código. Se conserva Java sencillo para enseñanza.

- `1489_geometry_optimized.java`: 0.109 s / 384 KB; base didáctica conservada `1489_geometry.java`: 0.125 s / 1892 KB.

La versión Go lee las coordenadas directamente como centésimas enteras y aplica las mismas fórmulas de las caras. La elección de la cara y la distancia al cuadrado son exactas. Solo la raíz cuadrada usa coma flotante. Se redondea el resultado a ocho decimales en un búfer fijo. syscall.Read y syscall.Write usan los descriptores estándar, repiten llamadas interrumpidas y completan escrituras parciales.

## Notas por lenguaje

La auditoría actual del código exacto confirma que las versiones sencillas C++, Python y Rust ya cubren sus posiciones rápidas sin duplicar archivos. Java sencillo no cumple el umbral actual; Java optimizado aporta esa cobertura y se conserva la versión docente. Go no tiene comparación con rivales elegibles, así que no se afirma un puesto numérico ni admisión ordinaria por ranking: su código optimizado exacto tiene aprobación cualitativa separada frente a C++ en el registro privado. Sus casos de plegado y aritmética en centésimas no han cambiado y coinciden con la referencia; el asterisco indica comparación numérica desconocida. La admisión y las marcas siguen los [criterios comunes](../../RATING_CRITERIA.md), incluida la comparación solo de tiempo por debajo de 1024 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1489_geometry_optimized.py`. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328558 (Python 3.12 x64): **0.078 s / 896 KB**. Comparación archivada: `1489_geometry.py` (Python 3.12 x64) — 0.093 s / 572 KB (#11287178).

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
| [1489_geometry_optimized.go](1489_geometry_optimized.go) \* | Go 1.14 x64 | geometry | O(1) | AC | 0.046 s | 284 KB | 11311209 |
| [1489_geometry_optimized.java](1489_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 384 KB | 11327529 |
| [1489_geometry_optimized.py](1489_geometry_optimized.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 896 KB | 11328558 |

\* Accepted; Go no tiene comparación numérica con rivales elegibles. Su aprobación cualitativa específica se explica arriba; la marca no afirma un fallo de rendimiento medido.
