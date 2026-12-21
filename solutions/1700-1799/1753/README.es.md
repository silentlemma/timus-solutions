# 1753. ¿Cuánto puede sobresalir el centro de un libro?

[Timus 1753](https://acm.timus.ru/problem.aspx?space=1&num=1753) · dificultad 335 · geometry

Problema original de Dmitry Ivankov, del XI Concurso Individual Abierto de la Universidad Estatal de los Urales, 13 de marzo de 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una estantería de longitud L tiene bordes de altura h en ambos
extremos. Un libro de altura H está de pie junto al borde izquierdo. Su
canto inferior se arrastra hacia la derecha por la estantería mientras
su lado sigue apoyado en lo alto del borde izquierdo, hasta que el
libro queda tumbado. Todo tiene grosor cero. Hallar cuánto se aleja a
la izquierda del borde izquierdo el centro del libro.

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

Una línea contiene los enteros h, H y L (1 ≤ h < H < L ≤ 1000).

## Salida

El mayor desplazamiento del centro del libro a la izquierda del borde,
con un error de a lo sumo 10⁻⁵.

## Evaluación

Las pruebas del repositorio comparan tokens numéricos con |resultado-referencia| <= 1e-5·max(1,|referencia|), rechazan valores no finitos y comparan exactamente los tokens no numéricos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 64 100
```

Salida:

```
20.784610
```

## Solución

Se pone lo alto del borde izquierdo en (0, h) y el pie del libro en
(x, 0). El libro sigue la recta del pie a lo alto del borde, un tramo
de longitud r = √(x² + h²), así que su centro, a distancia H/2 del pie,
está en la posición horizontal x(1 − H / 2r). El desplazamiento a la
izquierda es f(x) = x(H / 2r − 1).

Su derivada es H·h² / 2r³ − 1, así que f crece mientras r³ < H·h²/2 y
decrece después, y el mejor momento es r = ∛(H·h²/2). Ese r nunca pasa
de H, así que el libro aún se apoya en el borde. Si ese r no supera h,
lo que ocurre justo cuando H ≤ 2h, el centro nunca pasa el borde y la
respuesta es 0; si no, x = √(r² − h²) y la respuesta es f(x). L no
influye, pues el libro siempre cabe en la estantería. `O(1)`.

En nuestro ejemplo H/(2h)=8, por lo que q=2, r=8 y x=4√3. El desplazamiento es 12√3≈20.78460969, o 20.784610 con seis decimales.

Trampas:

- un libro de a lo sumo el doble del borde da 0, no un desplazamiento
  negativo;
- el borde está a la izquierda, así que mover el pie a la derecha
  empuja el centro a la izquierda solo mientras el libro está empinado.

Las comprobaciones locales contrastan ambas formas algebraicas con alta precisión y maximizan numéricamente la función original de desplazamiento por separado. Las pruebas cubren cero, el límite cercano a 2h, un óptimo interior exacto e independencia de L. Todos los fuentes pasan la batería completa; corrección local y tiempo Accepted se distinguen.

## Soluciones optimizadas

Go y Rust reescriben el mismo óptimo con la razón q = cbrt(H/(2h)). Si H ≤ 2h, el desplazamiento es cero. En otro caso toman f = (q−1)(q+1) y calculan h·f·sqrt(f). El factor compartido se calcula una vez y se evita restar cuadrados de longitudes grandes. El resultado se imprime directamente con seis decimales. Ambas versiones usan búferes fijos de bytes y redondean a millonésimas antes de escribir las cifras decimales. Go usa directamente los descriptores estándar. Rust arranca mediante C main y transfiere los búferes con la biblioteca de C.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — mismo tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Con dimensiones enteras acotadas, todas las versiones realizan un número constante de operaciones, cbrt y sqrt, con estado matemático O(1); H≤999 implica resultado menor que H/2<500. Go/Rust compactos usan entrada rellenable de 64 bytes, salida de 32 y temporales de 20 cifras. Redondear a millonésimas queda bajo 500000000 y cabe en u64; la salida legal ocupa hasta 11 bytes. Rust exporta C main y llama CRT/POSIX read/write con slices vivos acotados; no cambia la geometría. Java compacto usa reader de 1024 bytes y Double.toString; la base conserva Scanner y Locale.US. Python retiene la línea de entrada y Rust el String completo, añadiendo I bytes físicos: máximo O(I), no O(1) con entrada ilimitada. Búferes fijos/runtime/asignador se cuentan aparte. Se ignora L porque el pie óptimo queda por debajo de H<L. Se conservan todas las bases.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1753_geometry.cpp](1753_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 132 KB | 11344247 |
| [1753_geometry.go](1753_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 1076 KB | 11344236 |
| [1753_geometry.java](1753_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 1784 KB | 11344230 |
| [1753_geometry.py](1753_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 472 KB | 11344249 |
| [1753_geometry.rs](1753_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 228 KB | 11344243 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1753_geometry_optimized.go](1753_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 280 KB | 11344125 |
| [1753_geometry_optimized.rs](1753_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 48 KB | 11344127 |
| [1753_geometry_optimized.java](1753_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.078 s | 612 KB | 11344234 |
