# 1786. La biografía de Sandro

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

Las bases C++/Go/Java/Rust tardan O(n) y retienen O(n) texto. Python base copia además text[start:] en cada inicio: Θ(n²) caracteres copiados en total, pero O(n) espacio vivo máximo, no O(n²). El coste existe aunque zip consuma solo seis caracteres. El estado de trabajo aparte del texto es O(1); leer toda la entrada en Python/Rust añade O(I) bytes físicos si se cuenta por separado el relleno de espacios.

C++ optimizado usa un arreglo fijo de 201 bytes, O(1) espacio auxiliar bajo el límite de 200 letras. Java optimizado aún retiene StringBuilder, O(n). Python optimizado traduce el texto con seis tablas de 256 bytes en seis flujos alineados de costes: O(n) tiempo y O(n) espacio de texto/flujos más tablas constantes. Rust optimizado retiene solo un anillo de seis bytes y un temporal decimal fijo: O(n) tiempo y O(1) espacio auxiliar más búferes de C. Por tanto, atribuir O(n) espacio a todas las implementaciones resulta impreciso.

En el ejemplo propio la mejor ventana es sAndrq: s→S y A→a cuestan 5 cada una, q→o otros 5, total 15. sANDRO cuesta 30 y zZZZZZ el máximo 60. Las pruebas cubren ventanas inicial/final, longitud máxima y ambas tarifas. Un oráculo independiente de caminos mínimos en el grafo de operaciones de 52 letras verifica cambios individuales y textos completos sin asumir la fórmula.

## Soluciones optimizadas

Se conservan las cinco fuentes docentes y comentarios sustantivos. C++ optimizado usa scanf("%200s") acotado, arreglo de 201 bytes y comparaciones ASCII con 'Z' y desplazamiento 'a'−'A'. Accepted #11304276 es 0.015 s / 120 KB frente a #11304047, 0.015 s / 380 KB (68.42% menos memoria). Java usa las mismas comprobaciones ASCII y lee bytes de System.in conservando StringBuilder: #11304277, 0.078 s / 392 KB, frente a #11304048, 0.109 s / 1576 KB (28.44% menos tiempo, 75.13% menos memoria).

Python crea una tabla de 256 bytes por posición objetivo. En letras ASCII legales, bit32 distingue el caso y OR32 lo normaliza; los costes son 0,5,10. Traducir texto y cortar offset..offset+windows alinea un coste por posición; sumar columnas cubre las n−5 ventanas. #11325470 es 0.078 s / 400 KB frente a #11304049, 0.109 s / 408 KB; no fuerza salida del intérprete.

Rust lee mediante getchar de C y conserva las últimas seis letras en anillo. Tras incrementar size, (size+offset)%6 apunta a la más antigua y sus sucesoras. Cada ventana completa hace seis comprobaciones. putchar de C y un temporal decimal fijo de 20 bytes emiten la respuesta; retornar normalmente desde la entrada C vacía la salida del entorno. #11325109 es 0.062 s / 64 KB frente a #11289809, 0.031 s / 216 KB: más lento con menos memoria. Son pares distintos, no una ejecución combinada ni admisión por porcentaje de reducción.

## Notas por lenguaje

Aplicar los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior en toda familia, solo tiempo bajo1024 KB; con1–10 rivales exactos, referencia escasa y mayor límite relativo/de un tick. Excluir tiempos ajenos inferiores a0.015 s. Primer puesto y reducción30% no son condiciones independientes.

Caché C++:87 rivales, ambas versiones tiempo1/88 pasan. Java:83, optimizada1/84 pasa, base docente falla tiempo19/84 y memoria47/84. Python:31 rivales actuales de familia(15 CPython,16 PyPy), optimizada2/32 pasa, base20/32 no; ambas bajo1024 KB ignoran memoria. Go tiene TRES rivales exactos: tercera referencia #9181619,0.031 s / 1012 KB, permite0.046 s / 1163.80 KB. Su única fuente legible0.031 s / 1088 KB pasa AMBAS, aunque memoria4/4.

Rust no tiene rival actual, pero ampliar al mismo lenguaje aporta una fuente Rust1.25. Ambas versiones actuales están en tiempo2/2 y pasan por puesto en esa ampliación, ignorando memoria bajo1024 KB. La referencia escasa del compilador exacto no se aplica a esta ampliación de versión antigua. Por tanto la admisión Rust es numérica, no desconocida ni por ahorro de memoria; no requiere excepción manual o duplicado de base. Los puestos son observaciones en caché y no cambian los pares Accepted.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings.cpp](1786_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 380 KB | 11304047 |
| [1786_strings.go](1786_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1088 KB | 11289804 |
| [1786_strings.java](1786_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1576 KB | 11304048 |
| [1786_strings.py](1786_strings.py) | Python 3.12 x64 | strings | O(n^2) | AC | 0.109 s | 408 KB | 11304049 |
| [1786_strings.rs](1786_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 216 KB | 11289809 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings_optimized.cpp](1786_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 120 KB | 11304276 |
| [1786_strings_optimized.java](1786_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.078 s | 392 KB | 11304277 |
| [1786_strings_optimized.rs](1786_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.062 s | 64 KB | 11325109 |
| [1786_strings_optimized.py](1786_strings_optimized.py) | Python 3.12 x64 | strings | O(L) time; O(L) space | AC | 0.078 s | 400 KB | 11325470 |
