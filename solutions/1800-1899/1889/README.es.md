# 1889. Avisos del aeropuerto

[Timus 1889](https://acm.timus.ru/problem.aspx?space=1&num=1889) · dificultad 308 · bruteforce

Problema original de Denis Dublennykh, de la subregión oriental del NEERC 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una persona oyó n frases de un aviso y conoce el idioma de algunas; las demás
son "unknown". El aviso se leyó en uno o más idiomas, cada uno como mucho
una vez y con el mismo número de frases en cada uno. ¿En cuántos
idiomas pudo leerse? Hay que listar todas las posibilidades en orden
creciente, o escribir "Igor is wrong." si no hay ninguna.

Tiempo límite: 1 segundo. Memoria: 64 MB. Las frases están en orden cronológico; cada idioma ocupa un bloque consecutivo y todos tienen igual longitud positiva.

## Entrada

Primera línea: entero n (2 ≤ n ≤ 1000). Siguen n líneas, cada una con un nombre de idioma de 4–20 letras latinas minúsculas, o el token reservado "unknown". Al menos una frase tiene idioma conocido.

## Salida

Todos los números de idiomas posibles en orden creciente, o
"Igor is wrong.".

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
unknown
unknown
sami
unknown
unknown
unknown
unknown
unknown
```

Salida:

```
1 2 4 8
```

### Ejemplo 2

Entrada:

```
6
sami
unknown
tamil
unknown
sami
unknown
```

Salida:

```
Igor is wrong.
```

### Ejemplo 3

Entrada:

```
4
tamil
unknown
tamil
tamil
```

Salida:

```
1
```

## Solución

El número k debe dividir n; los bloques consecutivos tienen longitud n/k. Cada bloque admite como máximo un idioma conocido, y un idioma conocido no puede aparecer en dos bloques. Es necesario y suficiente: cada bloque enteramente desconocido recibe un idioma nuevo distinto. Hay más de 1000 nombres de cuatro letras posibles. Se prueban los divisores en orden creciente.

En el primer ejemplo propio solo hay una frase conocida: funcionan todos los divisores de 8, es decir 1, 2, 4, 8. En el segundo, un idioma reaparece tras otro conocido, imposible. En el tercero las repeticiones abarcan el aviso, obligando a un solo bloque. Se conserva exactamente la frase de error con su punto.

Sea I los bytes de entrada y d(n) el número de divisores; los nombres tienen longitud máxima 20. Las bases prueban k de 1 a n y recorren las frases solo para divisores. C++ usa conjunto ordenado: O(I + n d(n) log n). Go/Java/Python/Rust usan hash: tiempo esperado O(I + n d(n)), sin garantía constante en el peor caso de hash. Guardan O(n) frases/conjuntos. Python retiene además texto, tokens y cortes; Rust todo String: espacio total O(I+n). Para C++/Go/Java la cota total conservadora con búferes de entrada/tokens es también O(I+n); datos del algoritmo O(n).

La verificación independiente compara parejas conocidas: nombres iguales si y solo si índices de bloque iguales. Para todos los avisos válidos de longitud 2 a 6 sobre dos idiomas conocidos y unknown se enumeran además todas las asignaciones de desconocidos, inspeccionando las rachas máximas de idioma. Cubre nombres de 20 letras, n máximo, repeticiones a través de unknown, colisiones, límites de búfer y ceros decimales iniciales.

## Soluciones optimizadas

Cada idioma conocido recibe un identificador positivo y se reserva el cero para las frases desconocidas. En un bloque todos los identificadores no nulos deben coincidir. Un arreglo de marcas registra los ya usados en bloques anteriores del mismo tamaño candidato. Cambiar la marca evita vaciar un conjunto por divisor. Un bloque desconocido puede usar un idioma nuevo.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Java** — menos tiempo, más memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

Java asigna identificadores con una tabla hash y Rust con un mapa ordenado. Tras la numeración, probar los divisores requiere O(n d(n)) tiempo y O(n) espacio. C++, Go y Python conservan la prueba directa.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce.cpp](1889_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I + n d(n) log n) time; O(I + n) total space | AC | 0.001 s | 512 KB | 11325660 |
| [1889_bruteforce.go](1889_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.015 s | 1228 KB | 11333287 |
| [1889_bruteforce.java](1889_bruteforce.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.125 s | 684 KB | 11291124 |
| [1889_bruteforce.py](1889_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.078 s | 528 KB | 11325663 |
| [1889_bruteforce.rs](1889_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.046 s | 448 KB | 11325666 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce_optimized.java](1889_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(n) space | AC | 0.093 s | 720 KB | 11344009 |
| [1889_trees_parsing_optimized.rs](1889_trees_parsing_optimized.rs) | Rust 1.75 x64 | trees, parsing | O(I + n log n + n d(n)) time; O(I + n) total space | AC | 0.031 s | 128 KB | 11344010 |
