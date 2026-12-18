# 1073. La menor cantidad de parcelas cuadradas que cuestan exactamente N

[Timus 1073](https://acm.timus.ru/problem.aspx?space=1&num=1073) · dificultad 140 · number_theory

Problema original de Stanislav Vasiliev, del Ural State University Personal Contest Online, febrero de 2001, Students Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una parcela cuadrada de lado `a` cuesta `a²`. Hay que gastar exactamente
`N` (`1 ≤ N ≤ 60000`) en el menor número posible de parcelas, es decir,
escribir `N` como suma del menor número de cuadrados de enteros
positivos. Imprime cuántas parcelas hacen falta.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N`.

## Salida

El menor número de cuadrados.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
21
```

Salida:

```
3
```

## Solución

La respuesta nunca pasa de 4: por el teorema de Lagrange todo entero
positivo es suma de cuatro cuadrados. Los demás casos se distinguen
fácilmente.

- 1 si `N` es un cuadrado perfecto.
- 2 si `N − a²` es un cuadrado perfecto para algún `1 ≤ a < √N`; son como
  mucho 244 comprobaciones.
- 4 si `N = 4^a (8b + 7)`: por el teorema de los tres cuadrados de
  Legendre, son exactamente los números que no son suma de tres
  cuadrados. Se divide entre 4 mientras se pueda y se mira el resto
  módulo 8.
- 3 en otro caso.

`O(√N)`.

Todas las versiones almacenadas basadas en teoremas usan O(1) palabras
aritméticas auxiliares: pruebas de cuadrados, recorridos y eliminación
de potencias de cuatro sin tablas ni recursión. Los búferes generales
de entrada/salida son aparte. La dinámica opcional descrita abajo
usaría O(N) entradas; es una alternativa, no un programa del repositorio.

Una programación dinámica sobre todas las cantidades,
`best[v] = 1 + min best[v − a²]`, en `O(N√N)`, unos 10 millones de pasos,
también entra en los límites en lenguajes compilados, pero es lenta en
Python, y los teoremas la hacen innecesaria.

Detalles a tener en cuenta:

- el factor `4^a` importa: 28 = 4 · 7 también necesita cuatro cuadrados,
  así que comprobar solo `N mod 8 = 7` no basta;
- la raíz cuadrada en coma flotante se redondea antes de volver a elevarla
  al cuadrado, para que un resultado como `6.9999…` no oculte un cuadrado
  perfecto.

La fórmula se comprobó con la programación dinámica para cada `N` hasta
60000.

## Soluciones optimizadas

versión optimizada en Java. Mantiene la teoría de cuadrados: prueba uno, elimina potencias de cuatro y aplica el caso 8b+7 de Legendre para cuatro. Busca dos cuadrados con extremos monótonos desde 1 y floor(sqrt(n)), sin raíz por candidato: suma pequeña incrementa el izquierdo, grande reduce el derecho. Sin pareja la respuesta es tres. Quitar potencias de cuatro conserva el mínimo. O(sqrt(N)) tiempo y O(1) espacio; N<=60000 permite productos int. Lee el único entero byte a byte sin Scanner. Conserva la base didáctica. La función Java real se contrastó con programación dinámica independiente para todos los valores 1..60000.

Accepted exacto Java 1.8 : 0.093 s / 344 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 2/210, memoria 2/210. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. La caché confirma admisión solo por tiempo, coherente con Java sin asterisco; no hay meta separada de primer puesto. El registro optimizado documentado antes  era 0.125 s / 352 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

- versión optimizada en Java: 0.093 s / 344 KB; base didáctica conservada versión básica en Java: 0.109 s / 1596 KB.

### Mejora medida

El Accepted actual de Java reduce memoria de 1596 KB a 344 KB
(aproximadamente 78,4%). Es una ganancia medida, no otra regla de
admisión. Rigen los [criterios compartidos](../../RATING_CRITERIA.md);
Java optimizado bajo 1 MiB cumple solo por tiempo. Se conservan las
bases y no se exige un primer puesto separado.

## Notas por lenguaje

La lista siguiente pertenece a la instantánea histórica del 31 de
octubre de 2026, no enumera todas las fuentes que cumplen hoy. La caché
actual también confirma Python simple solo por tiempo. C++/Rust bajo
1 MiB solo comparan tiempo; Go base compara ambas métricas de referencia
pequeña. Se reutilizan las bases sin copias optimizadas idénticas.

- versión básica en C++.
- versión básica en Go.
- versión básica en Rust.

- Python usa `math.isqrt` exacta. Los otros lenguajes obtienen un candidato
  entero a partir de una raíz en coma flotante y verifican su cuadrado con
  aritmética entera exacta; la precisión basta para elegirlo en todo el rango.
  El recorrido optimizado de pares de Java parte por separado de floor(sqrt(n)).

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1073_number_theory.cpp](1073_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(√N) | AC | 0.015 s | 132 KB | 11278937 |
| [1073_number_theory.go](1073_number_theory.go) | Go 1.14 x64 | number_theory | O(√N) | AC | 0.031 s | 1076 KB | 11278938 |
| [1073_number_theory.java](1073_number_theory.java) | Java 1.8 | number_theory | O(√N) | AC | 0.109 s | 1596 KB | 11278942 |
| [1073_number_theory.py](1073_number_theory.py) | Python 3.12 x64 | number_theory | O(√N) | AC | 0.078 s | 440 KB | 11278940 |
| [1073_number_theory.rs](1073_number_theory.rs) | Rust 1.75 x64 | number_theory | O(√N) | AC | 0.015 s | 228 KB | 11278944 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1073_number_theory_optimized.java](1073_number_theory_optimized.java) | Java 1.8 | number_theory | O(sqrt(N)) time; O(1) storage | AC | 0.093 s | 344 KB | 11327336 |
