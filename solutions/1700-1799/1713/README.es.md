# 1713. Subcadenas clave

[Timus 1713](https://acm.timus.ru/problem.aspx?space=1&num=1713) · dificultad 633 · strings

Problema original de Dmitry Ivankov (idea de Alexander Mironenko), de la subregión oriental del NEERC 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Límite de tiempo: 2 segundos. Memoria: 64 MB.

Una clave de un comando es una subcadena suya que no es subcadena de
ningún otro comando. Para cada uno de los n comandos, hallar una clave
más corta.

## Entrada

n (2 ≤ n ≤ 1000) y luego n comandos: de 1 a 100 letras latinas
minúsculas. Ningún comando es subcadena de otro.

## Salida

Una clave más corta de cada comando, en el orden de entrada. Se acepta
cualquier clave más corta.

## Evaluación

Manifiesto `judging: checker`: exactamente n tokens de claves en orden de comandos. Cada clave pertenece al suyo y a ningún otro. Longitud igual a la del token de referencia correspondiente: el checker confía en esas longitudes, no deriva óptimo independientemente. Acepta claves mínimas distintas de igual longitud, ignora saltos y permite repeticiones dentro del propio comando. Validación independiente enumera conjuntos de subcadenas por comando y guarda propietarios, no ocurrencias. Casos grandes usan diccionarios exactos de longitud fija y búsqueda monótona de longitud. Ejemplo propio con clave repetida en su comando; anterior conservado 14.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
ababa
cacab
bcabc
```

Salida:

```
ba
ac
bc
```

## Solución

Una subcadena que empieza en la posición p de un comando está en otro
comando justo cuando es prefijo de algún sufijo de ese otro comando.
Así que en p la clave más corta tiene una letra más que el prefijo
común más largo con algún sufijo de otro comando, si cabe antes del
final del comando.

Se ordenan todos los sufijos de todos los comandos, a lo sumo 10⁵. En
el orden, el prefijo común de dos sufijos es el mínimo de los prefijos
comunes de los vecinos entre ellos. Por eso el mayor prefijo común con
un sufijo de otro comando se alcanza en el sufijo así más cercano por
arriba o por abajo. Dos barridos lo hallan. Al bajar, el valor en curso
vuelve a empezar en el prefijo común con el vecino cuando este es de
otro comando, y si no toma el mínimo con él. Al subir es igual. El
mejor inicio de cada comando da su clave. `O(L log L · ℓ)` para L
letras en total y comandos de longitud ℓ.

Trampas:

- el comando entero siempre es una clave, pues ningún comando está
  dentro de otro, así que cada comando tiene respuesta;
- una subcadena que se repite dentro de su propio comando puede seguir siendo
  clave: solo cuentan los otros comandos;
- se acepta cualquier clave más corta, así que las pruebas usan un
  comprobador.

L≤100000 letras totales, ℓ≤100 longitud máxima, I entrada física y O salida formateada. L sufijos, O(L log L) comparaciones de hastaℓ caracteres. LCP didáctico Python usa búsqueda binaria con igualdad de rebanadas, peor O(ℓ log ℓ) por vecino; O(Lℓ log ℓ) sigue cubierto por O(L log L · ℓ), pues ℓ≤L.

C++ sencillo almacena pares enteros propietario/inicio y dos arreglos int, sin copiar texto: O(L+n) entradas, palabras originales, claves y pila de ordenación. Go guarda cabeceras de cadena prestadas y propietarios, más dos arreglos native-int; en x64 principales cargas≈24 L+8 L+8 L=40 Lbytes, sin capacidades ni otros encabezados. Rust presta slices/propietarios, dos arreglos usize y scratch O(L) de ordenación estable; retiene entrada completa y une respuestas. Con texto físico retenido, O(L+I+O) total.

Java 8 sencillo copia char[] en substring; Python copia contenido en rebanadas. Longitud agregada T=sum(m(m+1)/2)≤L(ℓ+1)/2≤5050000 caracteres: espacio O(Lℓ+I+O), más O(L) objetos/referencias/scratch. Java añade Integer de orden y arreglos owner/adjacent/shared; Python tuplas/listas/claves. No es carga O(L) de una implementación solo de posiciones.

## Soluciones optimizadas

Go almacena cada posición de sufijo en 32 bits y guarda las longitudes de los prefijos comunes en arreglos de bytes. El envío 11317316 usó 1728 KB frente a 10568 KB de la versión sencilla.

Rust almacena cada posición de sufijo en 32 bits y guarda las longitudes de los prefijos comunes en arreglos de bytes. El envío 11317319 usó 800 KB frente a 5644 KB de la versión sencilla.

Java almacena cada posición de sufijo en 32 bits y guarda las longitudes de los prefijos comunes en arreglos de bytes. El envío 11317320 usó 2000 KB frente a 20308 KB de la versión sencilla.

Python empaqueta cada sufijo y su posición en un entero. Cada letra minúscula ocupa cinco bits. El relleno con ceros coloca primero el sufijo más corto cuando es prefijo de otro. Al descartar los bits de posición, el bit distinto de mayor peso señala la primera letra diferente. Python 3.12 x64, envío 11319668. Tiempo 0,546 → 0,328 s, memoria 20160 → 12324 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321951 · Python 3.12 x64 №11321948 · Rust 1.75 x64 №11321950 · Go 1.14 x64 №11322285 · Java 1.8 №11322286.

C++ guarda las posiciones de los sufijos en enteros de 32 bits y las longitudes de prefijo en bytes. G++ 13.2 x64, envío 11322344. Tiempo 0,062 → 0,062 s, memoria 1908 → 676 KB.

C++/Go/Rust rápidos empaquetan (owner<<7)|start en u32: owner≤999,start≤99, valor≤127971<2¹⁷. Dos arreglos adjacent/left de L bytes; LCP≤100 cabe también en byte Java con signo. Carga principal 4 L+L+L=6 Lbytes más palabras/respuestas/IO/ordenación. Java usa merge sort primitivo con dos int[L], scratch compartido; después dos byte[L] e int[n] para inicio/longitud, sin cadenas por sufijo ni Integer de orden. Rust conserva I bytes; Scanner Go lee tokens de hasta 100 bytes.

Python rápido codifica letras 1..26 con 5 bits, rellena ceros hastaℓ y añade 17 bits de posición. Cero menor que letras ordena prefijos primero; bits bajos solo desempatan texto idéntico. XOR sin posición identifica primera letra distinta; igualdad usa longitud restante real. Enteros de hasta 5ℓ+17≤517 bits. Con q limbs, operaciones O(q), tiempo O(Lq log L), espacio O(Lq+I+O), sin suponer enteros ilimitados de coste unitario. ℓ≤100 acota q. Posiciones finales unsigned int y dos bytearrays LCP; pico incluye lista entera y arreglos antes de borrar lista, sin prometer caída inmediata de RSS.

## Notas por lenguaje

Se aplican [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Ambos C++ cumplen: sencillo 1908 KB ambas métricas tiempo 4/28/memoria 1/28; rápido 676 KB solo tiempo 4/28. Java 9 envíos rivales exactos, tercero #10561262 (0.546 s /19308 KB), límites 0.62790 s /22204.20 KB; ambos Java cumplen ambas, sin atajo top 10.

Rust sin rivales actuales tiene dos envíos antiguos aptos del mismo lenguaje (Rust 1.45/1.58). Fallback documentado da puestos ordinarios 1/3; sencillo 5644 KB ambas, rápido 800 KB solo tiempo. Rust cumple numéricamente, no meta pendiente con asterisco.

Go/Python sin rivales aptos tras fallback familiar: numérico desconocido. Se revisan individualmente Go rápido intacto y Python didáctico intacto contra C++ didáctico Accepted exacto en registro privado. Base Python usa mismo algoritmo de orden de sufijos dentro de límites; su Accepted no se sustituye por la revisión empaquetada cambiada. Cobertura cualitativa, no primer puesto inventado. Asteriscos existentes conservados por desconocimiento.

Dos mejoras adicionales solo añaden comentarios ingleses en C++/Python rápidos sobre índices, LCP, ceros y bit diferente mayor. Tokens C++ sin comentarios y AST Python intactos, pero bytes finales necesitan Accepted propio. Pares de tabla #11322344 (0.062 s /676 KB) y #11319668 (0.328 s /12324 KB) son de fuentes anteriores sin comentarios y quedan históricos. Otros ocho archivos y todos los pares de tabla intactos, sin nuevas mediciones.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1713_strings.cpp](1713_strings.cpp) | G++ 13.2 x64 | strings | O(L log L · ℓ) | AC | 0.062 s | 1908 KB | 11321951 |
| [1713_strings.go](1713_strings.go) | Go 1.14 x64 | strings | O(L log L · ℓ) | AC | 0.14 s | 10568 KB | 11322285 |
| [1713_strings.java](1713_strings.java) | Java 1.8 | strings | O(L log L · ℓ) | AC | 0.296 s | 20308 KB | 11322286 |
| [1713_strings.py](1713_strings.py) | Python 3.12 x64 | strings | O(L log L · ℓ) | AC | 0.546 s | 20160 KB | 11321948 |
| [1713_strings.rs](1713_strings.rs) | Rust 1.75 x64 | strings | O(L log L · ℓ) | AC | 0.078 s | 5644 KB | 11321950 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1713_strings_optimized.go](1713_strings_optimized.go) \* | Go 1.14 x64 | strings | O(L log L · ℓ) | AC | 0.078 s | 1728 KB | 11317316 |
| [1713_strings_optimized.rs](1713_strings_optimized.rs) | Rust 1.75 x64 | strings | O(L log L · ℓ) | AC | 0.046 s | 800 KB | 11317319 |
| [1713_strings_optimized.java](1713_strings_optimized.java) | Java 1.8 | strings | O(L log L · ℓ) | AC | 0.281 s | 2000 KB | 11317320 |
| [1713_strings_optimized.py](1713_strings_optimized.py) \* | Python 3.12 x64 | strings | O(L log L · ℓ) | AC | 0.359 s | 12368 KB | 11333528 |
| [1713_strings_optimized.cpp](1713_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L log L · ℓ) | AC | 0.062 s | 680 KB | 11333985 |

\* Accepted; Go/Python no tienen envíos rivales aptos para objetivo numérico. Aprobaciones cualitativas se registran aparte; marcas existentes conservadas.
