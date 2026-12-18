# 1718. Rejuzgado

[Timus 1718](https://acm.timus.ru/problem.aspx?space=1&num=1718) · dificultad 309 · implementation

Problema original de Alexander Ipatov, preparado por Alex Samsonov, de la subregión oriental del NEERC 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0,5 segundos. Memoria: 64 MB.

Un problema tenía siete tests. Se añadieron diez tests nuevos tras
ellos, luego se quitó el test 6, y se vuelven a juzgar todas las
soluciones anteriores. Cada autor cuya lista de veredictos cambiados no
está vacía recibe una carta. Dados los veredictos antiguos, hallar el
menor y el mayor número posible de cartas.

## Entrada

Primero n (1≤n≤1000), número de envíos, no autores distintos. Cada una de n líneas contiene nombre no vacío de hasta 30 caracteres y veredicto anterior. Nombres permiten letras latinas, dígitos, guion bajo, paréntesis y corchetes, sin espacios; autores distintos no se diferencian solo por mayúsculas. Se usa la escritura dada.

AC: pasó los siete tests antiguos. CE: no compiló, no ejecutó tests. ML X, TL X, WA X (1≤X≤7): pasó los anteriores y falló primero X por memoria, tiempo o respuesta incorrecta. El número forma parte del veredicto: WA 7 difiere de WA 6.

## Salida

Imprimir mínimo y máximo de autores distintos que reciben carta. Un autor recibe una si cambia al menos un envío, así0≤mínimo≤máximo≤autores distintos≤n.

## Evaluación

Manifiesto `judging: tokens`: exactamente dos tokens enteros decimales, mínimo y máximo. Ignora blancos separadores y salto final; rechaza extra/ausentes, intercambio de valores distintos, signos o ceros iniciales. Pruebas independientes simulan resultados antiguos, quitan test 6, añaden diez nuevos y recalculan primer fallo antes de enumerar autores con carta, sin asumir clasificación de las fuentes. Ejemplo propio solapa categorías sin duplicar autor; anterior conservado 10.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
A_(1) WA 7
A_(1) AC
B[2] TL 6
B[2] ML 2
C_3 CE
D4 AC
E5 WA 5
```

Salida:

```
1 3
```

## Solución

Tras el cambio, los tests 1 … 5 se quedan, el antiguo test 7 pasa a ser
el 6 y los nuevos son 7 … 16. Cada veredicto antiguo o cambia seguro, o
puede cambiar, o se queda seguro:

- CE y los fallos en los tests 1 … 5 se quedan, pues van primero los
  mismos tests;
- un fallo en el test 7 debe cambiar: ese test es ahora el número 6,
  así que en el mejor caso el veredicto dice 6 en vez de 7;
- AC puede cambiar, pues un test nuevo puede fallar, y un fallo en el
  test 6 puede cambiar, pues ese test ya no está y la ejecución sigue
  con el antiguo test 7. Si falla el antiguo test 7 del mismo modo, el
  veredicto queda igual, ya que ese test es ahora el número 6.

Así, el menor número de cartas es el de autores con un fallo en el
test 7. El mayor añade los que tienen un AC o un fallo en el test 6.
Los nombres se cuentan en conjuntos: `O(n log n)` en C++, `O(n)`
esperado en los demás.

Trampas:

- un autor cuenta una vez, cambien cuantas soluciones cambien;
- un fallo en el antiguo test 6 puede conservar exactamente el mismo
  veredicto, así que no obliga a una carta;
- los nombres tienen corchetes y paréntesis, pero no espacios, así que
  leer por palabras funciona.

Máximo es tamaño de UNIÓN de autores obligatorios y opcionales, no suma. Python hace must|may; otras bases incluyen obligatorios también en posibles. Repetir envíos no duplica cartas.

H≤30 longitud, d≤n autores, I entrada física. C++ sencillo usa dos std::set ordenados: O(nH log(d+1)) tiempo y O(dH) nombres/nodos. Hash Go/Java/Python/Rust: esperado O(nH); O(n) de tablas abrevia esperanza con H fijo. Sin búsquedas constantes, cota conservadora por colisiones O(n²H), no lineal garantizada. Carga nombres/referencias O(dH), entradas/buckets O(d). Go posee cadenas; Java retiene entrada StringBuilder/tokenizador y claves; Python tokens split y unión temporal; Rust presta nombres del String de entrada retenido. Lectura completa O(I+dH+n) espacio, más búferes fijos/escalares.

m≤n registros que podrían cambiar: ordenación O(I+mH log(m+1)); cada grupo cuenta una carta, obligatoria si algún registro lo es. C++ vector de nombres NUL y arreglo fijo 1000 de offsets que sobreviven reasignación; descartar reduce tamaño lógico, quizá no capacidad. Espacio O(nH+MAX_RECORDS) más pila. Rust retiene I bytes y m tuplas prestadas/bool con pila de sort inestable: O(I+m). Go fija 1000 registros de 30 bytes+bool=31000, entrada 4096 y salida 16: 35112 bytes de cargas fijas incluso n=1, más escalares/pila. Ceros distinguen prefijos pues ASCII permitido no es cero; caben longitud 30 y 1000 registros. Conteos≤1000 ocupan≤10 bytes con espacio/salto.

## Soluciones optimizadas

C++, Go y Rust descartan los veredictos que no cambian, ordenan los demás por autor y cuentan cada grupo una sola vez. La carta es obligatoria si algún registro del grupo la exige. C++ guarda posiciones en un búfer de nombres, Rust usa vistas de la entrada y Go guarda cada nombre en un campo fijo de 30 bytes.

Pares de fuentes intactas: C++#11289295 (0.015 s /596 KB) a #11310341 (0.015 s /204 KB),392 KB menos con tiempo mostrado igual. Go#11289298 (0.031 s /1344 KB) a #11310848 (0.015 s /916 KB),428 KB menos. Rust#11289303 (0.046 s /532 KB) a #11310402 (0.031 s /360 KB),172 KB menos. Cada par de su Accepted. Un tick Go/Rust no prueba mejora algorítmica por sí solo: sort cambia hash esperado lineal por O(m log m) comparaciones, reduciendo asignaciones y contenedores. Go fijo reserva máximo incluso pequeño. Java/Python ya cumplen con bases; sin copias idénticas.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md): ambos C++ bajo 1024 KB solo tiempo 1/40. Java 1140 KB ambas, tiempo 1/30/memoria 7/30 cumplen top 10. CPython 4 rivales exactos, tercero #11148170 (0.078 s /1052 KB), límite 0.093 s: nuestro 0.078 s /724 KB solo tiempo cumple, se quita asterisco obsoleto de base sin cambiar fuente/medidas. Puestos ordinarios no evitan regla pequeña.

Go un rival exacto #10237008 (0.031 s /1284 KB), límite 0.046 s; base 0.031 s /1344 KB cumple ambas y 1476.60 KB, sort 0.015 s /916 KB solo tiempo cumple. Rust sin rivales aptos tras fallback familiar queda numéricamente desconocido. Rust sort intacto tiene aprobación cualitativa individual contra C++ sort Accepted exacto intacto, revalidada para contrato actual en registro privado. Se conserva estrella Rust según regla desconocida, no fallo medido ni primer puesto.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1718_implementation.cpp](1718_implementation.cpp) | G++ 13.2 x64 | implementation | O(n log n) | AC | 0.015 s | 596 KB | 11289295 |
| [1718_implementation.go](1718_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1344 KB | 11289298 |
| [1718_implementation.java](1718_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.078 s | 1140 KB | 11289301 |
| [1718_implementation.py](1718_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 724 KB | 11289299 |
| [1718_implementation.rs](1718_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 532 KB | 11289303 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1718_sorting.cpp](1718_sorting.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.015 s | 204 KB | 11310341 |
| [1718_sorting.rs](1718_sorting.rs) \* | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.031 s | 360 KB | 11310402 |
| [1718_sorting.go](1718_sorting.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.015 s | 916 KB | 11310848 |

\* Accepted; sin rivales aptos para el objetivo numérico de Rust sort. Revisión cualitativa aparte; marca Rust previa conservada.
