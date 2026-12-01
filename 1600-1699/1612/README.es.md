# 1612. El foro del tranvía

[Timus 1612](https://acm.timus.ru/problem.aspx?space=1&num=1612) · dificultad 152 · strings

Problema original de Alexander Ipatov, preparado por Denis Musin, del XII Campeonato de los Urales de Programación Competitiva, 29 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un mensaje del foro de como mucho 10000 caracteres, con letras latinas
minúsculas, espacios, saltos de línea y los signos `. , - : ! ?`, lo
escribe un conductor de tranvía si la palabra `tram` aparece en él más
veces que `trolleybus`, uno de trolebús si es al revés, y uno de autobús
en otro caso. Las palabras son tramos de letras. ¿Quién lo escribió?

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

El mensaje.

## Salida

`Tram driver`, `Trolleybus driver` o `Bus driver`.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
tram? tramway, tram!
```

Salida:

```
Tram driver
```

### Ejemplo 2

Entrada:

```
trolleybus-tram
trams trolleybus.
```

Salida:

```
Trolleybus driver
```

### Ejemplo 3

Entrada:

```
tram:trolleybus
tramway trolleybuses!
```

Salida:

```
Bus driver
```

## Solución

Se parte el mensaje en palabras en cada carácter que no es letra, se
cuentan las palabras iguales a `tram` y a `trolleybus` y se comparan las
dos cuentas: `O(n)`. Las respuestas se compararon con una implementación
independiente en mensajes generados.

Detalles a tener en cuenta:

- solo cuentan palabras objetivo completas: `trams`, `tramway` y `trolleybuses` son coincidencias parciales no válidas en los ejemplos 2 y 3;
- los signos también separan palabras, así que `tram-tram` tiene dos
  tranvías y `tram,trolleybus` uno de cada (pruebas 06 y 07);
- con cuentas iguales, cero incluido, es un conductor de autobús.

## Soluciones optimizadas

`1612_strings_optimized.go`. Dos estados de palabra en flujo reconocen tram y trolleybus. Solo letras ASCII minúsculas forman palabra; separadores y EOF la cierran. Evita cadena completa y lista FieldsFunc, con misma semántica de palabras enteras. O(I) tiempo para I bytes y espacio constante. Buffers acotados de entrada de 256 bytes y salida de 64 usan syscall.Read/Write de Go 1.14, reintentan EINTR/escrituras parciales y tratan EOF de cero bytes. Elimina inicialización fmt/bufio/os.File. Pruebas Linux y compilación cruzada Windows validan funcionamiento y construcción; las métricas pareadas siguientes vienen de nuestro Accepted exacto en juez Windows. Se conserva fuente didáctica legible.

Frente a `1612_strings.go`: tiempo 0.031 s → 0.015 s; memoria 1124 KB → 296 KB.

La solución optimizada en C++ reúne cada palabra en un arreglo fijo de
`char` de 11 bytes en lugar de un `std::string`: solo pueden coincidir
palabras de como mucho 10 letras, la longitud de `trolleybus`, así que
las letras posteriores a la décima solo se cuentan, sin guardarse.
Comprueba las letras con una comparación de rango en lugar de `islower`:
[1612_strings_optimized.cpp](1612_strings_optimized.cpp).

La solución optimizada en Java lee los bytes desde un búfer de 4 KB en
lugar de reunir todo el mensaje en un `StringBuilder` y partirlo con una
expresión regular. De la palabra actual solo guarda su longitud y si
sigue siendo prefijo de `tram` y de `trolleybus`, así que nunca guarda
ninguna palabra: [1612_strings_optimized.java](1612_strings_optimized.java).

### Mejora medida

Las reducciones de C++ y Java siguientes son observaciones históricas emparejadas frente a sus bases, no una regla universal de admisión. Todos los archivos optimizados actuales tienen Accepted del fuente exacto. Python #11328576 mide 0.078 s / 732 KB frente a la base #11288253 con 0.093 s / 444 KB: el tiempo baja aproximadamente 16.13%, pero la memoria sube 64.86%. No reduce un 30% ninguna métrica. Cumple la política compartida por puesto temporal porque usa menos de 1024 KB. Un porcentaje de reducción o un tick ruidoso no garantiza aceleración portable. Se conservan los fuentes básicos.

- `1612_strings_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +56.41%; base: `1612_strings.cpp`.

- `1612_strings_optimized.java`: reducción de tiempo +14.68%; reducción
  de memoria +51.90%; base: `1612_strings.java`.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1612_strings_optimized.py`. Se separan las palabras ASCII con una tabla de traducción de bytes en lugar de expresiones regulares, manteniendo sus límites. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328576 (Python 3.12 x64): **0.078 s / 732 KB**. Comparación archivada: `1612_strings.py` (Python 3.12 x64) — 0.093 s / 444 KB (#11288253).

## Notas por lenguaje

Sean I los bytes ASCII de entrada (n en las filas O(n)), L la longitud máxima de palabra y W el número de palabras. Todas las variantes tardan O(I), incluido cerrar la última palabra al llegar a EOF. C++ didáctico lee en flujo, pero guarda un std::string creciente: O(L) espacio y capacidad hasta la palabra máxima incluso tras clear(). C++ optimizado guarda hasta diez letras en un array de 11 bytes y cuenta la longitud completa, por lo que usa O(1) espacio incluso para una palabra de 10000 letras sin coincidencia.

Go didáctico conserva toda la entrada, la copia convertida a string y un slice FieldsFunc de W subcadenas: O(I+W) espacio. Java didáctico guarda StringBuilder, String copiado y resultados de split por regex: O(I+W). Python didáctico guarda la lista de palabras findall, O(I+W); su variante con traducción también lee toda la entrada y asigna bytes traducidos y lista split, O(I+W), más la tabla de 256 bytes. La traducción y os._exit alteran constantes y cierre, no esta cota de espacio. Rust retiene el String completo, O(I), pero el iterador split toma prestados los segmentos sin reunir un vector de palabras, con estado de recorrido O(1).

Go optimizado usa 256 bytes de entrada y 64 de salida, dos indicadores de prefijo y un contador de longitud; Java optimizado usa un búfer de 4096 bytes y el mismo estado de reconocimiento. Ambos usan O(1) espacio auxiliar. Solo coinciden palabras ASCII completas; las largas no coinciden, los separadores reinician el estado y EOF termina una palabra sin salto final. Las pruebas nuevas cubren los límites de 256/4096 bytes.

La nota archivada del 2026-10-31 registraba cobertura de las bases Go/Rust. Según la caché actual cumplen las bases C++, Go, Python y Rust; Java usa la variante optimizada en flujo y cumplen todas las filas optimizadas. Se aplican los [criterios compartidos](../../RATING_CRITERIA.md): memoria estrictamente menor que 1024 KB implica solo tiempo; Go didáctico con 1124 KB sigue comparando ambas métricas. No hay admisión separada por mejora del 30%. Se conservan fuentes, comentarios sustanciales y pares de compilador/Accepted/tiempo/memoria.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1612_strings.cpp](1612_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 156 KB | 11288250 |
| [1612_strings.go](1612_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1124 KB | 11288251 |
| [1612_strings.java](1612_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 840 KB | 11288255 |
| [1612_strings.py](1612_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.093 s | 444 KB | 11288253 |
| [1612_strings.rs](1612_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 232 KB | 11288257 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1612_strings_optimized.cpp](1612_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 68 KB | 11305846 |
| [1612_strings_optimized.java](1612_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 404 KB | 11305849 |
| [1612_strings_optimized.go](1612_strings_optimized.go) | Go 1.14 x64 | strings | O(I) time; O(1) space | AC | 0.015 s | 296 KB | 11328278 |
| [1612_strings_optimized.py](1612_strings_optimized.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 732 KB | 11328576 |
