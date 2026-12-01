# 2142. Pagar maná rojo, azul y de cualquier color con tierras dobles

[Timus 2142](https://acm.timus.ru/problem.aspx?space=1&num=2142) · dificultad 127 · greedy

Problema original de Valentin Zuev, del Concurso por Equipos de Programación de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay A tierras rojas, B azules y C dobles; cada una da un maná, y una
doble da rojo o azul a elegir. Un hechizo necesita X maná rojo, Y azul y
Z más de cualquier color. Decidir si las tierras bastan. Los límites son
1 segundo y 256 MB.

## Entrada

Primera línea:tres ENTEROS A,B,C; segunda:tres ENTEROS X,Y,Z. Cada valor está en 0..10⁹ inclusive. Cada tierra suministra como máximo un maná; distintas tierras dobles pueden elegir distintos colores.

## Salida

"It is a kind of magic" si el hechizo se puede pagar, y si no "There are
no miracles in life".

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 1 3
3 2 1
```

Salida:

```
It is a kind of magic
```

### Ejemplo 2

Entrada:

```
2 1 2
3 1 2
```

Salida:

```
There are no miracles in life
```

## Solución

Las tierras rojas deben pagar primero el maná rojo y las azules el azul,
porque la parte de cualquier color la puede pagar cualquier tierra. Lo
que dejan sin pagar, max(0, X − A) + max(0, Y − B), tiene que salir de
las tierras dobles. Después cada tierra restante de cualquier clase puede
pagar el maná Z de cualquier color, así que la segunda condición es
A + B + C ≥ X + Y + Z. Las dos juntas son necesarias y suficientes. Las
sumas llegan a 3 · 10⁹, más allá de los enteros con signo de 32 bits.

En el ejemplo propio 1, dos tierras dobles cubren un déficit rojo y otro azul; la restante paga Z=1, exactamente seis manás en total. En el 2, una doble cubre el rojo, pero 5 tierras no pagan coste total 6. Cubrir ambos colores no basta.

Seis valores acotados por 10⁹ requieren O(1) tiempo y palabras aritméticas. Con I bytes de entrada, el programa completo cuesta O(I+1), como las tablas; la entrada canónica de dos líneas tiene hasta 66 bytes. C++/Go/Java leen con búferes acotados bajo anchuras legales fijas; Go optimizado tiene DOS matrices de 4096 bytes. Python sencillo conserva temporalmente cada línea, pico O(W) para longitud máxima W. Ambos Rust retienen toda la String:O(I) bytes; Python optimizado lee y divide toda la entrada, pico O(I). Son O(1) con los campos canónicos legales. Las sumas 3·10⁹ exceden 32 bits CON SIGNO; long long/int64/long/i64 y enteros exactos Python son seguros.

## Soluciones optimizadas

Los nueve fuentes Accepted permanecen idénticos byte a byte, con cinco versiones sencillas conservadas. Go optimizado usa los reales os.Stdin.Read/os.Stdout.Write portables, dos matrices de 4096 bytes y conversión decimal directa; reintenta escrituras parciales antes de reiniciar el búfer. Pareja Go:0.031 s/1088 KB →0.031 s/840 KB.

El [fuente Java](2142_greedy_optimized.java) optimizado lee seis no negativos directamente de System.in en vez de Scanner, manteniendo long. Pareja:0.125 s/1560 KB →0.109 s/364 KB (reducciones 12.80% tiempo y 76.67% memoria). Son observaciones, no otra regla de mejora de recursos ni garantía para toda ejecución.

Python optimizado lee todo, imprime, vacía solo STDOUT y llama os._exit(0). Su Accepted#11324931 usa PyPy 3.10:0.125 s/208 KB; la base CPython 3.12,0.078 s/416 KB. Comparar intérpretes distintos no demuestra que la salida acelere el programa. La base es más rápida en estos envíos y ya cubre Python. Rust optimizado convierte directamente tokens decimales a i64; existe la rama genérica negativa, pero la entrada legal es no negativa. Ambos retienen toda la entrada. Pareja Rust:#11304056 a 0.046 s/228 KB →#11328634 a 0.015 s/196 KB. Se conservan variantes distintas y la estrella PyPy fuera del objetivo.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md):top 10 O top 15% ordinario para todas las familias, empates compartidos y porcentajes redondeados arriba. Con 1–10 envíos ajenos del compilador EXACTO, referencia 1/2/3 más 15% y al menos un tick mostrado SUSTITUYE los puestos. Memoria NUESTRA<1024 KB omite memoria; si no, AMBAS métricas. Excluir nuestro autor y tiempos ajenos inferiores a 0.015 s ANTES de elegir cohorte; suelo solo para nuestros tiempos menores. La instantánea del 18 de noviembre es histórica, sin regla aparte de primer puesto, mejora 30% o corte ID/fecha.

C++ base 124 KB cumple tiempo 1/160. Go tiene ONCE rivales exactos 1.14, por tanto puestos ordinarios:optimizado 840 KB tiempo 5/12 cumple; base 1088 KB tiempo 5/12 y memoria 11/12 no cumple ambas. Java optimizado 364 KB tiempo 3/69 cumple; base 1560 KB tiempo 13/69 y memoria 15/69 queda didáctica. Python base 416 KB cumple tiempo 5/79; PyPy 208 KB con estrella falla tiempo 66/79 pese a memoria 1/79:la memoria sola no admite. Rust tiene DOS rivales exactos 1.75:SEGUNDO#11187932,0.015 s/476 KB, límite temporal 0.031 s. Ambas memorias nuestras son<1024 KB; optimizado 0.015 cumple, base 0.046 no. Las bases C++/Python ya cubren conjuntos rápidos sin duplicados; Go/Java/Rust tienen optimizados distintos que cumplen. No se requiere excepción sin rivales ni nueva revisión manual.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2142_greedy.cpp](2142_greedy.cpp) | G++ 13.2 x64 | greedy | O(I+1) | AC | 0.015 s | 124 KB | 11294928 |
| [2142_greedy.go](2142_greedy.go) | Go 1.14 x64 | greedy | O(I+1) | AC | 0.031 s | 1088 KB | 11294929 |
| [2142_greedy.java](2142_greedy.java) | Java 1.8 | greedy | O(I+1) | AC | 0.125 s | 1560 KB | 11304055 |
| [2142_greedy.py](2142_greedy.py) | Python 3.12 x64 | greedy | O(I+1) | AC | 0.078 s | 416 KB | 11294930 |
| [2142_greedy.rs](2142_greedy.rs) | Rust 1.75 x64 | greedy | O(I+1) | AC | 0.046 s | 228 KB | 11304056 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2142_greedy_optimized.java](2142_greedy_optimized.java) | Java 1.8 | greedy | O(I+1) | AC | 0.109 s | 364 KB | 11304424 |
| [2142_greedy_optimized.go](2142_greedy_optimized.go) | Go 1.14 x64 | greedy | O(I+1) | AC | 0.031 s | 840 KB | 11328343 |
| [2142_greedy_optimized.py](2142_greedy_optimized.py) \* | PyPy 3.10 x64 | greedy | O(I+1) | AC | 0.125 s | 208 KB | 11324931 |
| [2142_greedy_optimized.rs](2142_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(I+1) | AC | 0.015 s | 196 KB | 11328634 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
