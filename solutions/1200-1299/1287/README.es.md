# 1287. Canales en Marte

[Timus 1287](https://acm.timus.ru/problem.aspx?space=1&num=1287) · dificultad 383 · dp

Problema original de Alexander Mironenko (preparado por Igor Goldberg), del Concurso Individual de la Universidad Estatal de los Urales 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un campo de N × N (1 ≤ N ≤ 1400) está sembrado con dos clases de grano,
`s` y `S`, una por celda. Hay que hallar la racha recta más larga de
celdas iguales por fila, columna o cualquiera de las diagonales. Se
imprime la letra cuya racha más larga es mayor, o `?` si son iguales, y
luego esa longitud.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y luego N líneas de N letras.

## Salida

La letra ganadora o `?`, y luego la racha más larga.

## Comprobación

Como en `tests.json`, se comparan tokens: el ganador `s`, `S` o `?`,
respetando mayúsculas, y la longitud máxima decimal. Las dos líneas
pueden separarse por otros blancos; mayúsculas incorrectas, tokens
adicionales u otra escritura del número no coinciden.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
sSsS
ssss
SsSs
SSss
```

Salida:

```
s
4
```

### Ejemplo 2

Entrada:

```
4
ssSS
ssSS
SSss
SSss
```

Salida:

```
?
4
```

## Solución

Se recorre el campo fila a fila. Para cada celda se guarda la longitud
de la racha que termina en ella en cada una de las cuatro direcciones:
desde la izquierda, desde arriba, desde arriba a la izquierda y desde
arriba a la derecha. Cada una es la racha del vecino más uno si el
vecino tiene la misma letra, y 1 si no. Solo hace falta la fila
anterior, y la racha más larga de cada letra se guarda por el camino.
La programación dinámica requiere `O(N²)` de tiempo y `O(N)` de
memoria para los estados; la memoria total depende de cómo se guarda
la entrada (véase abajo).

Detalles a tener en cuenta:

- la diagonal desde arriba a la derecha es fácil de olvidar (prueba 06);
- con rachas más largas iguales se imprime `?` (prueba 02);
- el campo tiene casi dos millones de celdas, así que la lectura debe
  ser rápida.

Un oráculo independiente recorre líneas geométricas completas y cuenta
rachas iguales, sin DP ni búsqueda binaria, certificando todos los casos.
En los 530 campos posibles de lados 1–3 y 1200 campos aleatorios de
hasta lado 12 con semilla fija, se coteja también con extender rachas
desde cada celda y con las funciones Python reales.

## Soluciones optimizadas

La revisión C++ conserva las actualizaciones SSE2 de ocho elementos y
tiempo `O(N²)`. Un lector fijo de 16 KB sustituye `scanf` para las filas.
Los arrays de colores y longitudes se dimensionan para `W = 1400`: el
espacio real es `O(W+B)` incluso con `N` pequeño, siendo `B` los búferes
fijos de E/S. No guarda el tablero completo ni cambia la recurrencia.

Accepted del fuente exacto (G++ 13.2 x64, #11326650: 0.015 s / 116 KB); base didáctica `1287_dp.cpp`: 0.093 s / 232 KB. La medición optimizada anterior era 0.062 s / 124 KB. En la comparación guardada del 20 de noviembre de 2026, el puesto de tiempo es 1/44 y de memoria 1/44; por debajo de 1 MiB la regla evalúa solo el puesto de tiempo.

C++ actualiza ocho columnas verticales/diagonales mediante SSE2. Las
máscaras conservan rachas anteriores solo donde coinciden las letras;
las horizontales se recorren aparte. Go empaqueta longitud y letra en
16 bits, actualiza tres arrays en el sitio y guarda el antiguo valor
superior izquierdo para la columna siguiente. Su máximo codificado,
`2·1400+1 = 2801`, cabe en `uint16`. Ambos toman tiempo `O(N²)`;
Go usa espacio `O(N+B)` y un búfer de scanner de 4096 bytes, mientras
C++ usa los arrays de capacidad fija descritos arriba.

Los fuentes base [1287_dp.java](1287_dp.java), [1287_dp.py](1287_dp.py)
y [1287_dp.rs](1287_dp.rs) ya cubren sus posiciones rápidas sin
duplicarlos. Java (`0.171 s / 4624 KB`) y Python (`0.406 s / 25392 KB`)
cumplen ranking ordinario en ambas métricas necesarias. Rust
(`0.046 s / 3160 KB`) cumple la comparación obligatoria con el único
rival del mismo compilador en ambas métricas, que sustituye al ranking
ordinario. C++ optimizado (`0.015 s / 116 KB`) cumple ranking ordinario
de tiempo; Go optimizado (`0.046 s / 916 KB`) cumple la referencia
del grupo pequeño por tiempo. Por debajo de 1024 KB los
[criterios compartidos](../../RATING_CRITERIA.md) exigen solo tiempo.
Se conservan C++ y Go sencillos significativos; las versiones didácticas
no llevan asteriscos de meta de optimización. Cada hash actual sigue
coincidiendo con su propio Accepted exacto.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas. El fichero Python
mantiene su etiqueta histórica `dp` en nombre y tabla según la regla
del archivo; su algoritmo real es búsqueda binaria sobre bytes.

- C++, Go, Java y Rust guardan tres arreglos de rachas para cada una
  de dos filas y un contador para la racha horizontal. C++, Go y Java
  usan `O(N)` de memoria total; Rust conserva toda la entrada y usa `O(N²)`.
- Python sería demasiado lento celda a celda. Construye las filas, las
  columnas y las dos diagonales como cadenas de bytes: las diagonales
  son las columnas de las filas desplazadas un paso cada una, y `zip`
  hace la trasposición. Después una búsqueda binaria sobre k pregunta si
  aparecen k copias seguidas de una letra en el texto, con `bytes.find`.
  Los separadores y el relleno con puntos impiden que las rachas crucen
  entre líneas o salgan del campo. Construir el texto requiere `O(N²)`
  de tiempo y memoria; las búsquedas binarias requieren `O(N² log(N+1))`
  de tiempo en el peor caso y la memoria total es `O(N²)`.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1287_dp.cpp](1287_dp.cpp) | G++ 13.2 x64 | dp | O(N²) | AC | 0.093 s | 232 KB | 11284526 |
| [1287_dp.go](1287_dp.go) | Go 1.14 x64 | dp | O(N²) | AC | 0.109 s | 6276 KB | 11284528 |
| [1287_dp.java](1287_dp.java) | Java 1.8 | dp | O(N²) | AC | 0.171 s | 4624 KB | 11284535 |
| [1287_dp.py](1287_dp.py) | Python 3.12 x64 | dp | O(N² log(N+1)) | AC | 0.406 s | 25392 KB | 11284533 |
| [1287_dp.rs](1287_dp.rs) | Rust 1.75 x64 | dp | O(N²) | AC | 0.046 s | 3160 KB | 11284536 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1287_dp_optimized.cpp](1287_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N²) | AC | 0.015 s | 116 KB | 11326650 |
| [1287_dp_optimized.go](1287_dp_optimized.go) | Go 1.14 x64 | dp | O(N²) | AC | 0.046 s | 916 KB | 11310411 |
