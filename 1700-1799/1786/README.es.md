# 1786. Coste mínimo de una subcadena objetivo

[Timus 1786](https://acm.timus.ru/problem.aspx?space=1&num=1786) · dificultad 110 · strings

Problema original de Olga Soboleva, del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que cambiar un texto de letras latinas para que contenga la palabra
"Sandro". Sustituir una letra por otra del mismo caso cuesta 5 monedas,
y cambiar el caso de una letra también cuesta 5. Hallar el menor coste.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

El texto, de 6 a 200 letras.

## Salida

El menor número de monedas.

## Evaluación

Se exige exactamente un token entero no negativo en escritura canónica. Se ignoran espacios; valores erróneos, otra escritura, fracciones y tokens extra o ausentes fallan. La respuesta es única, múltiplo de 5 entre 0 y 60, sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
xxsAndrqxx
```

Salida:

```
15
```

## Solución

Para cada inicio entre 0 y n−6, convertir sus seis letras independientemente en Sandro. Cada posición cuesta 5 por otra letra ignorando el caso y otros 5 por caso distinto. Cada operación conserva la otra propiedad, por lo que las tarifas son necesarias y suficientes. Las posiciones son independientes: sumar en cada ventana y minimizar entre todas es óptimo. Cada suma es como máximo 60, con hasta 195 ventanas (1170 comparaciones).

Las bases C++/Go/Java/Rust tardan O(n) y conservan O(n) texto. Python básico copia text[start:] en cada ventana: Θ(n²) caracteres copiados en total y O(n) espacio de sufijo vivo además del texto original. Solo sus contadores e iteradores son constantes, igual que el estado de trabajo de las otras bases aparte del texto. La lectura completa en Python/Rust añade O(I) bytes si se contabiliza el relleno por separado.

C++ alternativo usa un arreglo fijo de 201 bytes, O(1) espacio auxiliar bajo el límite de 200 letras. Java alternativo aún retiene StringBuilder, O(n). Python alternativo traduce el texto con seis tablas de 256 bytes en seis flujos alineados de costes: O(n) tiempo y O(n) espacio de texto/flujos más tablas constantes. Rust alternativo retiene solo un anillo de seis bytes y un temporal decimal fijo: O(n) tiempo y O(1) espacio auxiliar más búferes de C. Por tanto, atribuir O(n) espacio a todas las implementaciones resulta impreciso.

En el ejemplo la mejor ventana es sAndrq: s→S y A→a cuestan 5 cada uno y q→o otros 5, total 15. sANDRO cuesta 30 y zZZZZZ cuesta 60. Las respuestas almacenadas cubren esos costes, ventanas iniciales/finales y longitud máxima. Los casos generados se comparan con la referencia C++ legible. Un camino mínimo en el grafo de 52 letras sería otro oráculo independiente posible; esta batería no afirma haberlo ejecutado.

## Soluciones optimizadas

C++ optimizado lee hasta200 caracteres en201 bytes y usa comparaciones y desplazamientos ASCII. Java cobra los mismos cambios independientes de letra y caso leyendo bytes desde System.in y conservando StringBuilder. Las bases permanecen.

Python construye una tabla de256 bytes por posición objetivo. En letras ASCII válidas, el bit32 distingue mayúsculas y OR32 las normaliza; los costes son0,5 o10. Traducción y cortes alinean ventanas y suman los seis costes. Las tablas se calculan desde el objetivo en ejecución, no son respuestas pregeneradas; se usa salida normal del intérprete.

Rust lee con getchar de C y guarda seis letras en un anillo. Tras aumentar el tamaño, (size+offset)%6 señala la más antigua y sus sucesoras. Cada ventana completa realiza seis comprobaciones; putchar de C y un espacio decimal fijo de20 bytes producen la respuesta. Retornar normalmente desde la entrada C vacía la salida.

## Notas por lenguaje

Aplicar los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior en toda familia, solo tiempo bajo1024 KB; con1–10 rivales exactos, referencia escasa y mayor límite relativo/de un tick. Excluir tiempos ajenos inferiores a0.015 s. Primer puesto y reducción30% no son condiciones independientes.

Rust no tiene rival actual, pero ampliar al mismo lenguaje aporta una fuente Rust1.25. Ambas versiones actuales están en tiempo2/2 y pasan por puesto en esa ampliación, ignorando memoria bajo1024 KB. La referencia escasa del compilador exacto no se aplica a esta ampliación de versión antigua. Por tanto la admisión Rust es numérica, no desconocida ni por ahorro de memoria; no requiere excepción manual o duplicado de base. Los puestos son observaciones en caché y no cambian los pares Accepted.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings.cpp](1786_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 380 KB | 11304047 |
| [1786_strings.go](1786_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1088 KB | 11289804 |
| [1786_strings.java](1786_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1576 KB | 11304048 |
| [1786_strings.py](1786_strings.py) | Python 3.12 x64 | strings | O(n^2) | AC | 0.109 s | 408 KB | 11304049 |
| [1786_strings.rs](1786_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 216 KB | 11289809 |
| [1786_strings_optimized.rs](1786_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.046 s | 60 KB | 11338276 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings_optimized.cpp](1786_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 120 KB | 11304276 |
| [1786_strings_optimized.java](1786_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.078 s | 392 KB | 11304277 |
| [1786_strings_optimized.py](1786_strings_optimized.py) | Python 3.12 x64 | strings | O(L) time; O(L) space | AC | 0.093 s | 380 KB | 11338275 |
