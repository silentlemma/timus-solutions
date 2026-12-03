# 1349. Ejemplos de potencias positivas

[Timus 1349](https://acm.timus.ru/problem.aspx?space=1&num=1349) · dificultad 51 · math

Problema original atribuido a Pierre Fermat, del Campeonato Escolar, marzo de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1349_math_optimized.py` — #11335531, 0.062 s / 620 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Dado n, 0 ≤ n ≤ 100, hay que hallar tres enteros distintos a, b, c de 1
a 100 con aⁿ + bⁿ = cⁿ, el de menor a, luego menor b y luego menor c, o
imprimir −1 si no hay ninguno.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El número n.

## Salida

a, b y c, o −1.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
```

Salida:

```
3 4 5
```

### Ejemplo 2

Entrada:

```
3
```

Salida:

```
-1
```

## Solución

- n = 0: toda potencia vale 1, y 1 + 1 nunca es 1, así que no hay
  respuesta.
- n = 1: a + b = c, y la menor elección con tres números distintos es
  1 2 3.
- n = 2: la menor terna pitagórica, 3 4 5, es la primera en el orden
  pedido.
- n ≥ 3: por el último teorema de Fermat, aⁿ + bⁿ = cⁿ no tiene solución
  en enteros positivos.

`O(1)`.

Detalles a tener en cuenta:

- n = 0 no tiene respuesta aunque todas las potencias sean iguales
  (prueba 01);
- los números deben ser distintos, lo que descarta respuestas como
  1 1 2 para n = 1.

Una búsqueda sobre todas las ternas hasta 100 para n de 0 a 5 dio las
mismas respuestas.

## Soluciones optimizadas

**Mediciones históricas anteriores al reenvío de comentarios.** `1349_math_optimized.py`. Conserva casos completos: solo potencias uno/dos admiten testigos positivos mínimos 1,2,3 y 3,4,5; cero y mayores que dos no tienen solución. Normaliza token decimal quitando blancos exteriores, signo más opcional y ceros iniciales; compara bytes 1/2 sin int ni diccionario. Escribe respuesta completa antes de os._exit(0). O(I) análisis de I bytes, trabajo matemático constante, sin tabla arbitraria. CPython nuevo 0.062 s/644 KB frente a PyPy viejo 0.109 s/172 KB: memoria mayor explícita, base intacta.

**Mediciones históricas anteriores al reenvío de comentarios.** Python #11327873 `0.062 s / 644 KB` cumple sólo por tiempo, 5/130;
bajo 1024 KB no cuenta memoria 98/130. No hay primer puesto separado
ni asterisco Python. PyPy anterior #11325067 `0.109 s / 172 KB` es
otro par histórico, no las medidas del CPython actual. Se conservan bases.

**Mediciones históricas anteriores al reenvío de comentarios.** - `1349_math_optimized.py`: 0.062 s / 644 KB; base didáctica conservada `1349_math.py`: 0.093 s / 336 KB.

Las soluciones optimizadas imprimen las mismas tres respuestas. Java
analiza el exponente a mano con `System.in.read` en lugar de `Scanner`:
0.062 s en lugar de 0.125 s y 316 KB en lugar de 1612 KB. Rust escribe
la respuesta como una cadena de bytes con `write_all` en lugar de
`println!`: 0.031 s en lugar de 0.062 s y 212 KB en lugar de 232 KB.

## Notas por lenguaje

La selección matemática y el diccionario Python de dos respuestas
usan O(1) tiempo/espacio. Con I bytes de entrada, analizar cuesta
O(I), aparte de las operaciones aritméticas constantes. Ambos Rust
retienen String; Python rápido guarda bytes y copias strip: O(I).
Python sencillo retiene temporalmente una línea: O(longitud de línea).
C++/Go/Java no guardan explícitamente toda la entrada: estado matemático
O(1), más búferes/tokens del analizador. Una cota conservadora de
espacio total para escrituras arbitrariamente largas es O(I+1);
la entrada canónica acotada y salida fija reducen todo a constantes.

Rigen los [criterios comunes](../../RATING_CRITERIA.md): excluir
rivales bajo 0.015 s, sin primer puesto separado ni admisión por
mejora del 30%. Java rápido cumple con tiempo 1/267. Go tiene dos
rivales exactos; la segunda referencia mide 0.015 s / 1004 KB y
los límites son 0.031 s / 1154.60 KB; sus
1064 KB requieren ambas métricas. Rust tiene tres rivales exactos,
la tercera referencia mide 0.046 s y el límite temporal es 0.062 s; ambas versiones cumplen sólo
por tiempo. Se conservan pares históricos y fuentes sencillas útiles.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1349_math.cpp](1349_math.cpp) | G++ 13.2 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.015 s | 124 KB | 11285147 |
| [1349_math.go](1349_math.go) | Go 1.14 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.015 s | 1064 KB | 11285150 |
| [1349_math.java](1349_math.java) | Java 1.8 | math | O(I) input; O(1) mathematical cases | AC | 0.125 s | 1612 KB | 11285153 |
| [1349_math.py](1349_math.py) | Python 3.12 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.093 s | 336 KB | 11285152 |
| [1349_math.rs](1349_math.rs) | Rust 1.75 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.062 s | 232 KB | 11285154 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1349_math_optimized.java](1349_math_optimized.java) | Java 1.8 | math | O(I) input; O(1) mathematical cases | AC | 0.062 s | 316 KB | 11303601 |
| [1349_math_optimized.rs](1349_math_optimized.rs) | Rust 1.75 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.031 s | 212 KB | 11303602 |
| [1349_math_optimized.py](1349_math_optimized.py) | Python 3.12 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.062 s | 620 KB | 11335531 |
