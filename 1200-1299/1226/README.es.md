# 1226. Cada palabra escrita al revés

[Timus 1226](https://acm.timus.ru/problem.aspx?space=1&num=1226) · dificultad 114 · strings

Problema original del cuarto de final de la región central de Rusia del ACM ICPC 2002–2003, Rybinsk, octubre de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

El enunciado deja que el lector adivine la transformación por el
ejemplo: un texto de hasta 1000 líneas de hasta 255 caracteres
imprimibles debe reproducirse con las letras de cada palabra en orden
inverso. Una palabra es una secuencia máxima de letras latinas,
mayúsculas o minúsculas; cualquier otro carácter se queda donde está.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El texto.

## Salida

El texto con cada palabra al revés.

## Ejemplos

### Ejemplo 1

Entrada:

```
Signal 42: Keep LETTERS,  reverse words!  

Data_links stay-separated.
```

Salida:

```
langiS 42: peeK SRETTEL,  esrever sdrow!  

ataD_sknil yats-detarapes.
```

## Solución

Se recorre el texto: cada vez que empieza una secuencia de letras, se
busca dónde acaba y se invierte. Las cifras, la puntuación, los espacios
y los saltos de línea no se tocan, así que el texto conserva su
disposición exacta. `O(L)` para `L` caracteres.

Sean L los bytes de entrada, W la palabra más larga (≤255), H la línea máxima con terminador y B los búferes. C++/Go/Rust sencillos guardan y modifican todo el texto, O(L) espacio. Python sencillo retiene bytes inmutables y crea nuevos bytes de sustitución, más palabras temporales: O(L+W) vivo más regex/runtime; no modifica in situ. Java sencillo procesa Latin-1 en flujo, palabra y búferes, O(W+B). C++ optimizado tiene búfer fijo de 255 bytes; Python optimizado guarda línea, bytearray y cortes, O(H+B). Java optimizado retiene ByteArrayOutputStream y copia byte[] más lectura de 64 KiB, O(L+B), no solo palabras. Todos hacen O(L) trabajo; una palabra no cruza línea.

Detalles a tener en cuenta:

- las líneas pueden acabar en espacios, y deben quedarse, así que el
  texto no se parte en palabras para volver a unirlas;
- una palabra acaba en cualquier carácter que no sea letra, incluidas las
  cifras y el guion bajo: `abc123` se convierte en `cba123`;
- la última línea puede no tener salto de línea, y no hay que añadirlo.

La comparación del repositorio usa exact como arriba. Verificación adicional byte a byte comprueba longitud completa, separadores en posiciones originales y reversión de cada palabra ASCII máxima, incluido el terminador final. No elimina blancos finales.

## Soluciones optimizadas

La solución optimizada en C++ lee el texto con `getchar` y guarda solo
la palabra actual en un búfer de 255 bytes, que basta porque una palabra
no cruza de una línea a otra y una línea tiene como mucho 255
caracteres; imprime la palabra al revés en cuanto la termina algo que no
es letra, en lugar de reunir todo el texto en un `std::string`:
{1226_strings_optimized.cpp}.

La solución optimizada en Java lee toda la entrada como bytes en bloques
de 64 KB e invierte las secuencias de letras en su sitio dentro de ese
arreglo de bytes, en lugar de decodificar caracteres con un reader y un
writer y crear una cadena por palabra: {1226_strings_optimized.java}.

La solución optimizada en Python procesa una línea cada vez en un
`bytearray` e invierte las secuencias de letras con rebanadas, en lugar
de importar el módulo de expresiones regulares y sustituir sobre todo el
texto; una palabra no cruza de una línea a otra, así que es seguro.
Ahorra memoria, pero el bucle sobre cada carácter corre en Python y
cuesta tiempo: {1226_strings_optimized.py}.

### Mejora medida

Son diferencias históricas de Accepted emparejados, no admisión separada por mejora del 30%. Se conservan bases y alternativas significativas. Reducción negativa indica aumento; diferencias de memoria entre ejecuciones no demuestran por sí solas ganancia causal.

- `1226_strings_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +46.15%; base: `1226_strings.cpp`.

- `1226_strings_optimized.java`: reducción de tiempo +0.00%; reducción
  de memoria +35.00%; base: `1226_strings.java`.

- `1226_strings_optimized.py`: reducción de tiempo +0.00%; reducción de
  memoria +33.10%; base: `1226_strings.py`.

## Notas por lenguaje

En la clasificación del 2026-10-31, las siguientes implementaciones
básicas ya alcanzan los objetivos de tiempo y memoria. Se conservan sus
archivos en el conjunto básico; estos lenguajes no necesitan otra
implementación para alcanzar el objetivo.

- [1226_strings.rs](1226_strings.rs).

- Python invierte cada coincidencia de una expresión regular sobre los
  bytes en bruto; C++, Go y Rust leen toda la entrada e invierten las
  secuencias de letras en su sitio; Java lee el texto carácter a
  carácter en Latin-1, que conserva cada byte tal cual, e imprime cada
  palabra invertida cuando la termina algo que no es letra.

La caché exacta confirma los ocho comprobantes históricos según los [criterios compartidos](../../RATING_CRITERIA.md). Todas las filas están bajo 1024 KB y solo comparan tiempo; Go/Rust usan referencias exactas aplicables. Se conservan bases significativas sin estrellas ni copias. No hay primer puesto separado ni admisión solo por mejora.

Solo se corrige el comentario falso de modificación in situ en `1226_strings.py`: la sustitución regex devuelve nuevos bytes. Invertir esa línea restaura exactamente el fuente anterior; texto ejecutable y demás comentarios se conservan. La fila #11283717 de 0.078 s / 568 KB y su admisión son de bytes históricos exactos. El hash nuevo espera Accepted propio en el lote posterior; Python optimizado sin cambios mantiene cobertura rápida exacta.

## Evaluación

`tests/tests.json` usa `exact`: compara todo el texto tras quitar blancos finales del conjunto de la salida. Importan espacios internos, líneas vacías, puntuación y mayúsculas; el extremo final no se compara estrictamente carácter por carácter. La transformación sí exige conservar cada byte no letra, incluidos espacios/saltos finales o falta de salto final; verificación adicional estricta de bytes comprueba eso en todos los casos reales. Los espacios del ejemplo dentro de los bloques sin etiqueta se conservan.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1226_strings.cpp](1226_strings.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.015 s | 156 KB | 11283715 |
| [1226_strings.go](1226_strings.go) | Go 1.14 x64 | strings | O(L) | AC | 0.031 s | 916 KB | 11283716 |
| [1226_strings.java](1226_strings.java) | Java 1.8 | strings | O(L) | AC | 0.093 s | 720 KB | 11304343 |
| [1226_strings.py](1226_strings.py) | Python 3.12 x64 | strings | O(L) | AC | 0.093 s | 512 KB | 11331061 |
| [1226_strings.rs](1226_strings.rs) | Rust 1.75 x64 | strings | O(L) | AC | 0.015 s | 224 KB | 11283719 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1226_strings_optimized.cpp](1226_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.015 s | 84 KB | 11304344 |
| [1226_strings_optimized.java](1226_strings_optimized.java) | Java 1.8 | strings | O(L) | AC | 0.093 s | 468 KB | 11304346 |
| [1226_strings_optimized.py](1226_strings_optimized.py) | Python 3.12 x64 | strings | O(L) | AC | 0.078 s | 380 KB | 11304345 |
