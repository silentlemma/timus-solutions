# 1724. El origen del hombre aclarado

[Timus 1724](https://acm.timus.ru/problem.aspx?space=1&num=1724) · dificultad 658 · strings

Problema original de Alex Samsonov (preparado por Ivan Burmistrov), del Concurso Regional de Programación por Equipos de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

Las cadenas de ADN usan los nucleótidos `A`, `C`, `G`, `T` y sus
antinucleótidos `a`, `c`, `g`, `t`. Una cadena humana es la vacía, dos
cadenas humanas seguidas, o una cadena humana con un nucleótido delante
y su antinucleótido al final. Responder si ciertas subcadenas de una
cadena son humanas.

## Entrada

Una cadena de longitud L (1 ≤ L ≤ 100 000) sobre `ACGTacgt`, luego q
(1 ≤ q ≤ 50 000) y q pares l y r (1 ≤ l ≤ r ≤ L), la primera y la
última posición de una subcadena.

## Salida

Una línea de q caracteres: `1` si la subcadena es humana y `0` si no.

## Comprobación

Manifiesto por tokens: exactamente uno de q bits en orden de consultas, idéntico byte a byte al esperado. Ignora blancos extremos y salto final, pero dividir bits en varios tokens o añadir tokens falla. Sin tolerancia numérica ni respuestas alternativas. Verificaciones independientes cortas derivan respuestas desde la gramática, sin asumir igualdad de estados.

## Ejemplos

### Ejemplo 1

Entrada:

```
gACcaTtAa
7
2 5
1 9
2 9
3 4
5 6
6 7
8 9
```

Salida:

```
1011011
```

## Solución

Las cadenas humanas son secuencias de paréntesis de cuatro clases: un
nucleótido abre y su antinucleótido cierra. Una subcadena es humana
justo cuando una pila, alimentada con sus letras, nunca encuentra un
cierre que no encaje con la cima y termina vacía.

Se alimenta toda la cadena a una sola pila y se da un nombre a la pila
tras cada prefijo, un nodo de un árbol. Apilar crea un hijo nuevo del
nodo actual, un cierre que encaja vuelve al padre, y un cierre que no
encaja, o que llega al fondo, empieza un nodo suelto nuevo. Una
subcadena de l a r es humana justo cuando el nodo tras r es el nodo
tras l − 1: un trozo humano solo apila lo que vuelve a desapilar, y un
trozo que baja de su inicio, o encuentra un cierre equivocado, ya no
puede volver, porque cada apilado posterior crea un nodo nuevo. Así cada
consulta es una comparación. `O(L + q)`.

Ejemplo propio empieza con cierre inválido `g`. Intervalos 2–5 (`ACca`), 2–9 (`ACcaTtAa`), 3–4 (`Cc`), 6–7 (`Tt`), 8–9 (`Aa`) son válidos. El intervalo completo empieza cerrando y 5–6 es `aT`, dando los dos ceros.

Trampas:

- `cC` y `GTgt` no son humanas: importan el orden y el anidamiento;
- un cierre que encaja con la pila global puede pertenecer a una
  apertura anterior a l, por eso no basta con que la pila tenga el
  mismo contenido y el nodo debe ser el mismo;
- con 50 000 consultas y un límite de 0,5 s, cada consulta debe
  responderse sin recorrer su subcadena.

Cada push necesita identidad nueva aunque letra y padre coincidan con nodo anterior. Si no, `AaAa` recrearía pila aparente `A` tras prefijos 1 y 3 y aceptaría erróneamente 2–3 (`aA`). Cierres inválidos crean raíces nuevas con centinela no letra, imposible desapilarlas luego. Como máximo L nodos nuevos; cada consulta compara dos enteros, sin recursión.

Todas las bases usan O(L+q) algorítmico: O(L) estados, padres, letras y ADN, más respuesta O(q). Conversión a string Go y builder/cadena final Java pueden añadir temporal O(q). Python lee/split toda entrada, copia referencias data[2:], decodifica ADN y guarda objetos enteros/referencias; Rust retiene String físico completo. Con I bytes físicos, espacio y tiempo incluido parsing O(I+L+q). Tabla O(L+q) trata coordenadas de hasta seis dígitos como campos constantes. Datos no equivalen a RSS del runtime/asignador.

DP independiente por intervalos usa gramática vacío/concatenación/envoltura sobre todas las subcadenas cortas; coincide con pilas tipadas por consulta. Máximos largos con fórmulas para solo aperturas/cierres, anidación profunda y pares adyacentes. Sin afirmar nueva comparación en juez.

## Soluciones optimizadas

ID compacto es posición 1-base del carácter creador, también barrera nueva de cierre erróneo, no solo aperturas. Cierre válido vuelve a state[current−1]; si no, ID es posición actual. Barrera procede de minúscula, no iguala byte mayúsculo de apertura, imposible desapilarla. Identidades de ocurrencias preservan el bosque didáctico. ID≤100000<2^17, bastan uint32/u32; array('I') ocupa cuatro bytes por elemento en entorno CPython soportado.

Go usa un arreglo de 32 bits para los estados de prefijo y los enlaces de la pila, y escribe cada respuesta al procesarla. El envío 11317325 usó 2360 KB frente a 6968 KB de la versión sencilla.

Rust usa un arreglo de 32 bits para los estados de prefijo y los enlaces de la pila, y escribe cada respuesta al procesarla. El envío 11317330 usó 888 KB frente a 3416 KB de la versión sencilla.

Python guarda los estados de prefijo y los enlaces de la pila en un arreglo de 32 bits, lee las consultas línea a línea y acumula las respuestas en un arreglo de bytes. El envío 11317334 usó 1120 KB frente a 13616 KB de la versión sencilla.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321922 · Java 1.8 №11321749 · Rust 1.75 x64 №11321912 · Go 1.14 x64 №11322069 · Python 3.12 x64 №11322070.

Go compacto procesa consultas/salida en streaming, retiene búfer Scanner y estados de 32 bits O(L), total O(L). Capacidad máxima de token 100001 permite ADN legal100000 más separador; states consume Scanner.Bytes antes de avanzar. Rust compacto lee números/escribe en streaming, pero conserva String ADN y estados, O(L) más búferes fijos. Python compacto libera ADN temporal tras preprocesar, retiene estados O(L) y q+1 bytes de salida, tokeniza una línea de consulta: O(L+q) total, no O(L); línea legal acotada, sin retener todos los tokens.

Tiempos Accepted pareados Go 0.078→0.031 s, Rust 0.046→0.062 s, Python 0.14→0.171 s; ahorros de memoria de esos pares 4608, 2528, 12496 KB. Rust/Python compactos son más lentos medidos pero gastan menos memoria; optimizar memoria no promete acelerar. Bases y pares de una misma presentación conservados.

## Notas de los lenguajes

Bases C++/Go/Java usan entrada buffered normal y arreglos explícitos padre/letra; Python listas de objetos/referencias, Rust usize nativo. Compactos reutilizan enlaces prefijo e índices 32 bits; Go/Rust salida streaming, Python bytes acumulados. Según [criterios](../../RATING_CRITERIA.md), C++ cumple ambas: tiempo 2/29/memoria5/29. Go un rival exacto #9894591 (0.046 s /15292 KB), límites0.062 s/17585.80 KB: base0.078 s falla tiempo pero queda por claridad; compacto0.031 s/2360 KB cumple ambas. Java nueve exactos, tercero #8879587 (0.218 s /15648 KB), límites0.25070 s/17995.20 KB; nuestro0.125 s/5816 KB cumple. CPython dos exactos pese a nueve modernos familiares; segundo #11150425 (0.375 s /33756 KB), límites0.43125 s/38819.40 KB, ambas versiones cumplen ambas. Rust sin rival actual recurre a uno Rust1.45, ambos cumplen puestos ordinarios top10; compacto888 KB solo tiempo. Bases C++/Java bastan sin duplicar. Marcas y medidas intactas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1724_strings.cpp](1724_strings.cpp) | G++ 13.2 x64 | strings | O(L + q) | AC | 0.031 s | 1592 KB | 11321922 |
| [1724_strings.go](1724_strings.go) | Go 1.14 x64 | strings | O(L + q) | AC | 0.078 s | 6968 KB | 11322069 |
| [1724_strings.java](1724_strings.java) | Java 1.8 | strings | O(L + q) | AC | 0.125 s | 5816 KB | 11321749 |
| [1724_strings.py](1724_strings.py) | Python 3.12 x64 | strings | O(L + q) | AC | 0.14 s | 13616 KB | 11322070 |
| [1724_strings.rs](1724_strings.rs) | Rust 1.75 x64 | strings | O(L + q) | AC | 0.046 s | 3416 KB | 11321912 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1724_strings_optimized.go](1724_strings_optimized.go) | Go 1.14 x64 | strings | O(L + q) | AC | 0.031 s | 2360 KB | 11317325 |
| [1724_strings_optimized.rs](1724_strings_optimized.rs) | Rust 1.75 x64 | strings | O(L + q) | AC | 0.062 s | 888 KB | 11317330 |
| [1724_strings_optimized.py](1724_strings_optimized.py) | Python 3.12 x64 | strings | O(L + q) | AC | 0.171 s | 1120 KB | 11317334 |
