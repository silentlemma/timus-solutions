# 2046. Ajuste por palabras en un horario fijo

[Timus 2046](https://acm.timus.ru/problem.aspx?space=1&num=2046) · difficulty 507 · implementation

Problema original de Oleg Dolgorukov, del Campeonato de Programación Deportiva de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dibujar cuatro filas de clases y tres columnas de días en el orden
Tuesday, Thursday, Saturday.
Cada celda tiene diez caracteres de contenido por línea. Conservar las
palabras y su orden, con un espacio entre palabras de la misma línea.
Colocar la siguiente palabra en la línea actual si cabe junto con ese
espacio; si no, comenzar otra línea. No dividir palabras. Alinear arriba
y a la izquierda, rellenar cada línea hasta diez caracteres y completar
las líneas ausentes con espacios. La altura de una fila es la máxima de
sus celdas, o uno si todas están vacías. Usar `+` en intersecciones, `-`
horizontalmente y `|` verticalmente, sin encabezados adicionales.

## Entrada

Leer `1≤n≤12` cursos, cada uno en dos líneas: su nombre y luego día y
número de clase. El nombre tiene de una a cinco palabras, separadas por
un solo espacio y sin espacios exteriores. Cada palabra tiene de una a
diez letras latinas mayúsculas o minúsculas. Los nombres son distintos.
El día es `Tuesday`, `Thursday` o `Saturday` y la clase está en `1..4`.
No hay cursos en el mismo hueco. Límites: 1 segundo y 64 MB.

## Salida

Imprimir únicamente la tabla. Se comprueba el texto exacto, incluidos
espacios internos, saltos y bordes. Terminar con salto de línea. Un
borde es `+----------+----------+----------+` y cada línea tiene 34
caracteres. Si `H` suma las cuatro alturas de contenido, habrá `H+5`
líneas, como máximo 25.

## Evaluación

El modo exact local ignora todos los caracteres de espacio en blanco al final de la salida completa y compara exactamente los demás. El relleno interno, los saltos y los bordes siguen siendo significativos; no es comparación por tokens. Los programas emiten la tabla canónica con salto final.

## Ejemplos

```
6
Stone Music
Thursday 1
Copper Garden
Tuesday 4
Orbit
Saturday 1
Linear Art
Tuesday 1
Quiet Maps
Saturday 3
Ink
Thursday 4
```

```
+----------+----------+----------+
|Linear Art|Stone     |Orbit     |
|          |Music     |          |
+----------+----------+----------+
|          |          |          |
+----------+----------+----------+
|          |          |Quiet Maps|
+----------+----------+----------+
|Copper    |Ink       |          |
|Garden    |          |          |
+----------+----------+----------+
```

En la primera clase, Linear Art ocupa exactamente diez caracteres, Stone Music necesita dos líneas y Orbit una. La segunda clase, completamente vacía, conserva una línea de contenido. Quiet Maps cabe en el sábado de la tercera clase. Copper Garden se ajusta en la cuarta junto a Ink; las celdas vecinas más cortas o ausentes se rellenan hasta la misma altura.

## Solución

Ajustar cada nombre por separado. Mantener una línea actual: si está
vacía, colocar la palabra; en otro caso, añadir espacio y palabra si el
total no supera diez, o terminar la línea y comenzar otra con esa
palabra. Guardar las líneas en la celda indicada por clase menos uno e
índice fijo del día.

Después de cada palabra, todas las líneas terminadas contienen el
prefijo consecutivo más largo que cabe desde su inicio, y la actual
contiene las restantes palabras procesadas en orden. Añadir una palabra
que cabe mantiene el invariante. Si no cabe, la línea anterior más esa
palabra superaría diez, por lo que comenzar otra es exactamente la regla
exigida. Cada palabra cabe individualmente: no se pierde, divide ni
desborda ninguna.

Para cada clase tomar el máximo de uno y las tres alturas. Imprimir ese
número de líneas. En el nivel `r` cada celda aporta su línea `r`, o una
vacía, y se completa con espacios hasta diez caracteres. Se conserva el
ajuste independiente y la alineación superior izquierda. La altura basta
para todas las celdas y mantiene una línea en una fila completamente
vacía. Un borde antes de la tabla y otro después de cada clase sitúan
los cinco bordes horizontales. Los huecos únicos impiden sobrescribir
cursos.

Sean `L` la suma de longitudes de nombres, `C=3`, `W=10` y `H≤20` la
suma de alturas. El tiempo y espacio son `O(L+WCH)` incluyendo la salida
almacenada; los puertos con salida progresiva usan menos almacenamiento.
Aquí `L≤648` y la salida tiene como máximo 875 bytes.

## Soluciones optimizadas

C++ y Go conservan el ajuste voraz, dibujando en celdas fijas: cuatro clases, tres días, cinco líneas como máximo y ancho diez requieren 600 caracteres. Alturas desde uno, cada palabra copiada una vez a su lugar final; se reutilizan línea y borde de 35 bytes. Las palabras y el relleno comparten el arreglo de celdas. Leer nombres enteros y conservar mayúsculas, filas vacías y espacios finales. Con L bytes de entrada y B de salida, el tiempo es O(L+B). La cuadrícula y el búfer de línea tienen tamaño fijo. C++ lee un nombre y escribe una línea cada vez. Go lee del manejador estándar en un búfer de 1024 bytes y reúne hasta 875 bytes de salida antes de escribirlos. Java, Python y Rust reutilizan sus bases admitidas.

Las bases Java, Python y Rust ya cubren sus posiciones rápidas sin copias. Las tres usan menos de 1024 KB y solo requieren tiempo. Java #11328370 (0.093 s / 524 KB) tiene tiempo 4/35. Python #11293472 (0.078 s / 536 KB) tiene ocho rivales exactos CPython 3.12: el tercero #11073117 (0.078 s / 732 KB) fija el límite obligatorio 0.093 s. Rust #11293480 (0.015 s / 232 KB) tiene un rival exacto Rust 1.75 #11025015 (0.031 s / 136 KB), límite 0.046 s. Ambos cumplen las comparaciones prescritas de referencia/tick; los puestos de familia no las sustituyen. Se eliminan sus asteriscos obsoletos. C++ base/optimizado tienen tiempo 1/30, memorias 436/112 KB exentas. Go carece de rivales actuales y recurre explícitamente a dos envíos Go 1.3: base (0.031 s / 1112 KB), tiempo 3/3 y memoria 1/3, cumple ambas comprobaciones ordinarias de diez primeros; optimizado (0.015 s / 276 KB), tiempo 1/3, tiene memoria exenta. Los rivales antiguos no crean referencia exacta Go 1.14. Las siete filas Accepted cumplen los [criterios compartidos](../../RATING_CRITERIA.md).

## Notas por lenguaje

Go original usa scanner; C++/Go nuevos leen nombres completos y celdas fijas. Contar espacios al envolver, conservar orden Tuesday/Thursday/Saturday, filas vacías, caja y relleno derecho. Java usa listas tipadas y builder pequeño; Rust, cadenas propias; Python, listas independientes bajo CPython3.12.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2046_implementation.cpp](2046_implementation.cpp) | G++ 13.2 x64 | implementation | O(L+WCH) | AC | 0.015 s | 436 KB | 11293468 |
| [2046_implementation.go](2046_implementation.go) | Go 1.14 x64 | implementation | O(L+WCH) | AC | 0.031 s | 1112 KB | 11293471 |
| [2046_implementation.java](2046_implementation.java) | Java 1.8 | implementation | O(L+WCH) | AC | 0.093 s | 524 KB | 11328370 |
| [2046_implementation.py](2046_implementation.py) | Python 3.12 x64 | implementation | O(L+WCH) | AC | 0.078 s | 536 KB | 11293472 |
| [2046_implementation.rs](2046_implementation.rs) | Rust 1.75 x64 | implementation | O(L+WCH) | AC | 0.015 s | 232 KB | 11293480 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2046_implementation_optimized.cpp](2046_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(L+B) | AC | 0.015 s | 112 KB | 11315447 |
| [2046_implementation_optimized.go](2046_implementation_optimized.go) | Go 1.14 x64 | implementation | O(L+B) | AC | 0.015 s | 276 KB | 11315843 |
