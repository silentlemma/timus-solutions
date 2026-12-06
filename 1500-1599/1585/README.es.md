# 1585. La especie de pingüino más frecuente

[Timus 1585](https://acm.timus.ru/problem.aspx?space=1&num=1585) · dificultad 38 · implementation

Problema original de Vladimir Yakovlev, de la subregión oriental del NEERC del ACM ICPC 2007–2008, Ekaterimburgo, 27 de octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un cuaderno anota 1 ≤ N ≤ 1000 pingüinos, cada uno como «Emperor Penguin»,
«Little Penguin» o «Macaroni Penguin». Hay que imprimir la especie que
aparece más veces; es única.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y luego una especie por línea.

## Salida

La especie más frecuente.

## Evaluación

Las pruebas comparan toda la salida quitando solo blancos finales. Emita exactamente Emperor Penguin, Little Penguin o Macaroni Penguin con sus mayúsculas y un espacio interno. Blancos iniciales, texto alterado y tokens extra son significativos; el máximo está garantizado único.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
Emperor Penguin
Little Penguin
Emperor Penguin
Macaroni Penguin
Little Penguin
Emperor Penguin
Little Penguin
Little Penguin
```

Salida:

```
Little Penguin
```

## Solución

Se cuentan las anotaciones por su primera palabra y se imprime la
especie con la cuenta mayor, seguida de «Penguin». `O(N)`.

Detalles a tener en cuenta:

- cada anotación tiene un espacio dentro, así que se lee como línea
  entera o como dos palabras;
- puede faltar alguna especie por completo (prueba 03).

Solo hay tres especies, así que contadores/mapas y nombres ocupan O(1) estado auxiliar. Las implementaciones didácticas de C++/Go/Java leen incrementalmente tokens acotados; Python conserva O(I) texto/tokens completos y Rust O(I) texto, con I bytes de entrada. C++ optimizado lee caracteres con estado constante, Java añade búfer fijo de 256 bytes y Python conserva O(I) bytes y los recorre tres veces mediante bytes.count. Tres nombres fijos dan trabajo O(I)=O(N) en entrada válida, sin hacer constante el almacenamiento Python/Rust.

## Soluciones optimizadas

Las tres especies empiezan por mayúsculas distintas E, L y M. Ni Penguin ni los dígitos de N contienen esas mayúsculas, así que contarlas en la entrada cuenta exactamente las especies. C++ optimizado usa getchar y puts en lugar de analizar palabras con iostream. Java optimizado cuenta las letras en bloques fijos de 256 bytes. El máximo único garantizado determina la respuesta.

Las dos implementaciones Python son distintas: la base legible cuenta registros de pingüinos y la versión de bytes cuenta las apariciones de cada nombre completo de especie en la entrada retenida, eligiendo el más frecuente. La base ya proporciona cobertura válida. La variante separada de bytes tiene Accepted y mantiene el asterisco por no alcanzar el objetivo temporal actual.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Las bases C++, Go, Python y Rust ya ofrecen cobertura válida; Java usa su implementación separada que cuenta mayúsculas. Leer primeras palabras, nombres completos o iniciales distintas cuenta las mismas tres especies. Los criterios compartidos seleccionan la base Python válida y la alternativa por bytes conserva su asterisco.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1585_implementation.cpp](1585_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 388 KB | 11287935 |
| [1585_implementation.go](1585_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1132 KB | 11287937 |
| [1585_implementation.java](1585_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.171 s | 4576 KB | 11287943 |
| [1585_implementation.py](1585_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 512 KB | 11287941 |
| [1585_implementation.rs](1585_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 440 KB | 11287944 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1585_implementation_optimized.cpp](1585_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 88 KB | 11303626 |
| [1585_implementation_optimized.java](1585_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.109 s | 328 KB | 11303761 |
| [1585_implementation_optimized.py](1585_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(N) | AC | 0.078 s | 348 KB | 11303762 |

\* No está entre las 10 mejores ni en el 15% mejor de las soluciones de
su lenguaje en el juez actual; quizá se pueda optimizar más.
