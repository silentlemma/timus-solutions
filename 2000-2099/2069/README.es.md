# 2069. La mejor ruta con a lo sumo dos giros

[Timus 2069](https://acm.timus.ru/problem.aspx?space=1&num=2069) · dificultad 226 · greedy

Problema original de Oleg Merkurev, preparado por Alexander Borzunov, del Concurso Regional de Programación por Equipos de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una ciudad es una cuadrícula de n calles verticales y m horizontales, y
cada calle tiene su propia popularidad. Una ruta va por las calles desde
la esquina superior izquierda hasta la inferior derecha, y su genialidad
es la menor popularidad entre las calles en las que recorre una
distancia no nula. Hallar la mayor genialidad posible. Los límites son
1 segundo y 64 MB.

## Entrada

n y m, 2 ≤ n, m ≤ 10⁵, después las n popularidades de las calles
verticales de izquierda a derecha y las m de las horizontales de arriba
abajo, una por línea, cada una de 1 a 10⁹.

## Salida

La mayor genialidad.

## Evaluación

El comparador local exact aplica rstrip() a las salidas completas real y esperada y luego compara exactamente. Los espacios y saltos iniciales o internos siguen siendo significativos; no analiza enteros ni normaliza ceros iniciales.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 3
4
2
8
3
11
2
```

Salida:

```
4
```

### Ejemplo 2

Entrada:

```
4 4
7
19
6
13
17
4
5
16
```

Salida:

```
16
```

## Solución

Sean v₁ … vₙ las calles verticales y h₁ … hₘ las horizontales; la ruta
empieza donde se cruzan v₁ y h₁ y termina donde se cruzan vₙ y hₘ. Su
primer paso va por v₁ o por h₁, y el último por vₙ o por hₘ, así que hay
cuatro casos.

- Empieza en v₁ y termina en hₘ. La genialidad es como mucho
  min(v₁, hₘ), y bajar por v₁ y luego ir a la derecha por hₘ la alcanza.
- Empieza en h₁ y termina en vₙ: como mucho min(h₁, vₙ), que se alcanza
  yendo a la derecha y luego hacia abajo.
- Empieza en h₁ y termina en hₘ. Para cambiar de fila la ruta debe
  recorrer alguna calle vertical, así que la genialidad es como mucho
  min(h₁, max v, hₘ). Ir a la derecha por h₁ hasta la mejor calle
  vertical, bajar por ella e ir a la derecha por hₘ da al menos ese valor.
- Empieza en v₁ y termina en vₙ: de forma simétrica min(v₁, max h, vₙ).

Toda ruta cae en uno de los casos y cada cota se alcanza, así que la
respuesta es el mayor de los cuatro valores, en O(n + m).

Sean I la longitud del texto de entrada y T la línea más larga. Todas las implementaciones tardan O(I+n+m); los decimales acotados dan el habitual O(n+m). Las bases C++, Go y Java guardan ambos arreglos de calles: espacio auxiliar O(n+m). Las bases Python y Rust conservan además texto o tokens de toda la entrada: espacio O(I+n+m).

En el ejemplo propio 1 las cotas con un giro son min(4,2)=2 y min(3,8)=3. Bajar por v₁=4, ir a la derecha por h₂=11 y bajar por v₃=8 alcanza 4. En el ejemplo propio 2, derecha por h₁=17, abajo por v₂=19 y derecha por h₄=16 alcanza 16.

## Soluciones optimizadas

Se calculan en flujo máximos y valores extremos de las calles de ambas direcciones, sin guardarlas todas. Un umbral es viable si y solo si alguna calle de cada dirección lo alcanza y cada extremo tiene una calle incidente adecuada. Su rejilla cruzada es conexa, de modo que las condiciones son necesarias y suficientes. El mínimo de los máximos direccionales y de los extremos produce la respuesta con memoria constante.

Las versiones optimizadas C++, Go, Java y Rust usan buffers fijos y espacio auxiliar O(1). Python optimizado lee una calle por línea según el enunciado, guardando como máximo una línea y buffers fijos: O(T). No guarda listas completas de calles ni tokens; las líneas decimales canónicas acotadas hacen constante T. Los envíos Python y Rust optimizados registrados usan menos memoria pero MÁS tiempo que las bases; el nombre no prueba aceleración y estas parejas medidas no aíslan una causa.

- `2069_greedy_optimized.cpp`: 0.015 s / 84 KB; base `2069_greedy.cpp`: 0.156 s / 964 KB; cambio respecto a la base: tiempo -90.4%, memoria -91.3%.
- `2069_greedy_optimized.go`: 0.031 s / 1020 KB; base `2069_greedy.go`: 0.062 s / 5704 KB; cambio respecto a la base: tiempo -50.0%, memoria -82.1%.
- `2069_greedy_optimized.java`: 0.109 s / 404 KB; base `2069_greedy.java`: 0.140 s / 1260 KB; cambio respecto a la base: tiempo -22.1%, memoria -67.9%.
- `2069_greedy_optimized.py`: 0.171 s / 412 KB; base `2069_greedy.py`: 0.125 s / 21628 KB; cambio respecto a la base: tiempo +36.8%, memoria -98.1%.
- `2069_greedy_optimized.rs`: 0.031 s / 196 KB; base `2069_greedy.rs`: 0.015 s / 6308 KB; cambio respecto a la base: tiempo +106.7%, memoria -96.9%.

## Notas por lenguaje

Se aplican los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior en todas las métricas requeridas y familias. Bajo 1024 KB solo tiempo; en otro caso ambas. Con 1–10 rivales del compilador exacto se sustituyen puestos por referencia min(3,count), margen 15% y al menos un tick mostrado para tiempo; se toma el mayor límite, no su suma. Se excluyen resultados AJENOS inferiores a 0.015 s antes de contar/elegir compiladores y comparar memoria; solo NUESTRO tiempo se limita inferiormente a 0.015 s. Compiladores actuales primero; sin rivales se registra recurso al mismo lenguaje histórico. Ni primer puesto separado ni mejora 30% son ya admisión.

Los puestos del 1–2 de noviembre de 2026 listados abajo son históricos. Cada barra separa puesto de TIEMPO y MEMORIA o los dos recuentos de rivales, no puesto y denominador. La cobertura actual usa cohortes completas en caché y Accepted de fuentes exactas:

- C++: base didáctica preferida `2069_greedy.cpp`; versión que cubre `2069_greedy_optimized.cpp`; puestos tiempo/memoria 1/1, registros de otros autores 51/51.

- Go: base didáctica preferida `2069_greedy.go`; versión que cubre `2069_greedy_optimized.go`; puestos tiempo/memoria 1/1, registros de otros autores 1/1.

- Java: base didáctica preferida `2069_greedy.java`; versión que cubre `2069_greedy.java`; puestos tiempo/memoria 1/1, registros de otros autores 2/2.

- Python/PyPy: base didáctica preferida `2069_greedy.py`; versión que cubre `2069_greedy_optimized.py`; puestos tiempo/memoria 2/1, registros de otros autores 4/4.

- Rust: base didáctica preferida `2069_greedy.rs`; versión que cubre `2069_greedy_optimized.rs`; puestos tiempo/memoria 1/1, registros de otros autores 1/1.

C++ optimizado 84 KB cumple tiempo 1/52; base 964 KB falla tiempo 30/52. Java base 1260 KB cumple AMBAS métricas 8/69 y 5/69; optimizada 404 KB cumple solo tiempo 1/69. DOS rivales exactos Go 1.14 eligen SEGUNDO #10790360 (0.031 s /11636 KB): optimizado 0.031 s /1020 KB cumple SOLO TIEMPO, límite 0.046 s; base 0.062 s /5704 KB falla tiempo y los puestos ordinarios pequeños no sustituyen la referencia. TRES rivales exactos CPython 3.12 eligen TERCERO #10554317 (0.343 s /9376 KB): límite temporal 0.39445 s; base 21628 KB supera memoria 10782.40 KB, optimizado 412 KB cumple SOLO TIEMPO. UN rival exacto Rust 1.75 #11236354 (0.046 s /1796 KB) da límites 0.062 s /2065.40 KB: base 6308 KB falla memoria pese a 0.015 s, optimizado 0.031 s /196 KB cumple SOLO TIEMPO. La base Java adecuada ya cubre su familia sin duplicarla; se conservan todas las fuentes didácticas.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2069_greedy.cpp](2069_greedy.cpp) | G++ 13.2 x64 | greedy | O(I+n+m) time; O(n+m) space | AC | 0.156 s | 964 KB | 11309218 |
| [2069_greedy.go](2069_greedy.go) | Go 1.14 x64 | greedy | O(I+n+m) time; O(n+m) space | AC | 0.062 s | 5704 KB | 11294438 |
| [2069_greedy.java](2069_greedy.java) | Java 1.8 | greedy | O(I+n+m) time; O(n+m) space | AC | 0.140 s | 1260 KB | 11309219 |
| [2069_greedy.py](2069_greedy.py) | Python 3.12 x64 | greedy | O(I+n+m) time; O(I+n+m) space | AC | 0.125 s | 21628 KB | 11309220 |
| [2069_greedy.rs](2069_greedy.rs) | Rust 1.75 x64 | greedy | O(I+n+m) time; O(I+n+m) space | AC | 0.015 s | 6308 KB | 11309221 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2069_greedy_optimized.cpp](2069_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(I+n+m) time; O(1) space | AC | 0.015 s | 84 KB | 11308572 |
| [2069_greedy_optimized.go](2069_greedy_optimized.go) | Go 1.14 x64 | greedy | O(I+n+m) time; O(1) space | AC | 0.031 s | 1020 KB | 11308575 |
| [2069_greedy_optimized.java](2069_greedy_optimized.java) | Java 1.8 | greedy | O(I+n+m) time; O(1) space | AC | 0.109 s | 404 KB | 11308581 |
| [2069_greedy_optimized.py](2069_greedy_optimized.py) | Python 3.12 x64 | greedy | O(I+n+m) time; O(T) space | AC | 0.171 s | 412 KB | 11308586 |
| [2069_greedy_optimized.rs](2069_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(I+n+m) time; O(1) space | AC | 0.031 s | 196 KB | 11308590 |
