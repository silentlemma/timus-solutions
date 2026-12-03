# 1881. Distribuir palabras en páginas

[Timus 1881](https://acm.timus.ru/problem.aspx?space=1&num=1881) · dificultad 62 · simulation

Problema original de Fedor Fominykh, del Concurso Regional por Equipos de Programación de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1881_simulation_optimized.java` — #11335695, 0.093 s / 360 KB; `1881_simulation_optimized.rs` — #11335686, 0.046 s / 216 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Una página tiene h líneas de w caracteres. Las palabras de una línea se
separan con un solo espacio, y una palabra que no cabe en la línea
actual empieza otra; las palabras nunca se parten. ¿Cuántas páginas
ocupa un texto de n palabras?

Tiempo: 0.5 segundos. Memoria: 64 MB. La primera línea contiene los tres enteros h, w, n; las siguientes n líneas contienen una palabra cada una.

## Entrada

h, w y n (1 ≤ h, w ≤ 100, 1 ≤ n ≤ 10 000), luego n palabras, una por
línea, cada una de como mucho w caracteres; su longitud total es como
mucho 10 000.
Las palabras no están vacías y solo contienen letras inglesas mayúsculas
y minúsculas y los signos de puntuación `.,!?`.

## Salida

El número de páginas.

## Comprobación

El manifiesto usa tokens. El ejecutor compara literalmente las secuencias separadas por blancos: un token de páginas; blancos exteriores permitidos, tokens adicionales u otra escritura rechazados. La validación independiente construye líneas reales con las palabras, las agrupa en páginas de como mucho h líneas y cuenta las páginas.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 7 5
Read
it
then
write
code!
```

Salida:

```
2
```

## Solución

Se procesan las palabras en orden. Si una palabra entera cabe en la línea actual, con un espacio separador cuando corresponde, se añade; en otro caso inicia otra línea. Siempre cabe en una línea nueva porque es no vacía y su longitud no supera w. El centinela −1 elimina el espacio inicial; Rust compacto comprueba `used == 0` explícitamente. Se devuelve ceil(lines/h), sin página final vacía.

Esto implementa directamente el ajuste solicitado y minimiza las líneas con orden fijo: al terminar cada línea, el voraz consumió al menos tantas palabras como cualquier disposición válida con ese número de líneas. Un salto anticipado no adelanta las restantes. Una longitud exactamente w cabe; solo un exceso estricto fuerza salto.

Sean B los bytes de entrada, L la suma de longitudes y M la línea de entrada más larga. Todas las versiones escanean O(B) caracteres y hacen O(n) actualizaciones. Cada palabra no vacía tiene como máximo 100 caracteres ASCII; O(n) describe ese trabajo acotado, pero O(B) incluye lectura y blancos de cabecera.

C++ y Go básicos conservan solo una palabra y búferes fijos de biblioteca: espacio auxiliar vivo O(w + 1), o conservadoramente O(M + 1) si un token de cabecera es inusualmente largo. Java básico construye StringBuilder con todo el texto y tokeniza una copia; Python lee/divide todo; Rust conserva String completo. Estos tres usan espacio O(B), aunque el estado del ajuste es constante.

Nuestro ejemplo produce Read it / then / write / code!: cuatro líneas, dos por página, dos páginas. Read it llena exactamente el ancho 7; then y write no caben juntas. Puntuación y mayúsculas también cuentan por longitud.

Las verificaciones independientes construyen líneas y páginas literales para secuencias pequeñas exhaustivas, palabras aleatorias, cantidad y longitud máximas, fronteras de búfer, CRLF y EOF final. El resultado no copia la recurrencia de ancho ocupado de las implementaciones.

## Soluciones optimizadas

C++ cuenta caracteres con getchar sin guardar palabras: tiempo O(B), espacio auxiliar O(1), incluidos búferes fijos de biblioteca. Accepted exacto #11303646 es 0.031 s/128 KB; base #11291031 es 0.015 s/404 KB. El compacto tiene menos memoria pero mayor tiempo registrado, no el mismo; no demuestra velocidad estable.

**Mediciones históricas anteriores al reenvío de comentarios.** Java cuenta bytes de palabra en su arreglo de 1024 bytes, incluso al cruzar recargas o acabar en EOF, sin String por palabra ni texto unido. Conserva ancho/líneas y escribe la respuesta≤10000 con búferes fijos de 1024 bytes de salida y 10 dígitos. Tiempo O(B), espacio O(1). #11327457:0.109 s/356 KB; base #11291035:0.109 s/1336 KB. El antiguo #11303783 a 0.125 s/408 KB es un par histórico separado, no la medición del fuente actual.

El generador Python consume entrada binaria por líneas y divide solo la actual: tiempo O(B), espacio O(M), no un búfer de bloques fijo. M incluye la cabecera y las líneas de palabras. Cada línea de palabra tiene longitud a lo sumo w; la longitud de la cabecera se cuenta aparte incluso sin relleno. #11303784:0.093 s/488 KB frente a base #11291034:0.078 s/656 KB: menor memoria, mayor tiempo registrado.

**Mediciones históricas anteriores al reenvío de comentarios.** Rust compacto lee todo en `Vec<u8>`. `Input.word` devuelve porciones de bytes; solo los tres primeros campos se convierten a `u64`. Los restantes son palabras y se mide su longitud, no tokens numéricos. Simula ajuste con `used == 0` para línea vacía, formatea un entero acotado en 64 bytes de pila y llama `stdout().lock().write_all`. Es simulación de palabras, no una recurrencia matemática con solo entrada numérica. Tiempo O(B), espacio O(B) para Vec completo. #11328605:0.015 s/220 KB; base #11291036:0.031 s/256 KB.

## Notas de lenguaje

El código Java actual exacto #11335695 (0.093 s / 360 KB) cumple el criterio de tiempo. La cobertura rápida de Rust la aporta la versión básica conservada #11291036 (0.031 s / 256 KB). La versión compacta distinta #11335686 (0.046 s / 216 KB) mantiene el asterisco porque su límite de tiempo es 0.031 s. Ambas mediciones de Rust están por debajo de 1024 KB, por lo que esta clasificación solo considera el tiempo.

Los nueve fuentes preservan orden y regla de ajuste. ASCII hace iguales longitudes en bytes y caracteres en todos los lenguajes. Java básico usa BufferedReader/StringBuilder/StringTokenizer, no Scanner. Longitud≤100, ancho ocupado≤100 y líneas/páginas≤n≤10000 aseguran contadores y búferes suficientes. Se preservan las versiones claras y compactas distintas sin cambios.

Los [criterios comunes](../../RATING_CRITERIA.md) no exigen primer lugar separado. Estrictamente bajo 1024 KB solo tiempo, en otro caso ambas métricas. Se excluyen rivales inferiores a 0.015 s; grupos exactos escasos usan referencia con al menos un tick mostrado. Un fallback antiguo debe indicarse.

**Mediciones históricas anteriores al reenvío de comentarios.** Caché C++:170 rivales actuales tras exclusiones, base tiempo 1/171 pasa; compacto 143/171 falla y conserva estrella aunque memoria 1/171. Go: único rival exacto #9065627 a 0.046 s/1724 KB permite 0.062 s/1982.60 KB; base 0.031 s/1236 KB cumple ambos. Java 201 rivales, tiempo 21/202; compacto 356 KB pasa 15% con techo 31. Base 1336 KB exige memoria, puesto 43 falla, queda didáctica. Java correctamente no tiene estrella.

**Mediciones históricas anteriores al reenvío de comentarios.** Python:77 CPython exactos entre 102 rivales actuales familiares. Base tiempo 1/103 a 656 KB pasa; compacto 18/103 supera top 10 y techo del 15%=16, conserva estrella. Rust: dos exactos, segundo #10543794 a 0.015 s/508 KB permite 0.031 s; base 0.031 s/256 KB y compacto 0.015 s/220 KB pasan solo tiempo. Comparaciones guardadas, no rankings nuevos; ningún Accepted mezcla mediciones de ejecuciones diferentes.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1881_simulation.cpp](1881_simulation.cpp) | G++ 13.2 x64 | simulation | O(B) time; O(w + 1), conservatively O(M + 1) space | AC | 0.015 s | 404 KB | 11291031 |
| [1881_simulation.go](1881_simulation.go) | Go 1.14 x64 | simulation | O(B) time; O(w + 1), conservatively O(M + 1) space | AC | 0.031 s | 1236 KB | 11291032 |
| [1881_simulation.java](1881_simulation.java) | Java 1.8 | simulation | O(B) time; O(B) space | AC | 0.109 s | 1336 KB | 11291035 |
| [1881_simulation.py](1881_simulation.py) | Python 3.12 x64 | simulation | O(B) time; O(B) space | AC | 0.078 s | 656 KB | 11291034 |
| [1881_simulation.rs](1881_simulation.rs) | Rust 1.75 x64 | simulation | O(B) time; O(B) space | AC | 0.031 s | 256 KB | 11291036 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1881_simulation_optimized.cpp](1881_simulation_optimized.cpp) \* | G++ 13.2 x64 | simulation | O(B) time; O(1) space | AC | 0.031 s | 128 KB | 11303646 |
| [1881_simulation_optimized.java](1881_simulation_optimized.java) | Java 1.8 | simulation | O(B) time; O(1) space | AC | 0.093 s | 360 KB | 11335695 |
| [1881_simulation_optimized.py](1881_simulation_optimized.py) \* | Python 3.12 x64 | simulation | O(B) time; O(M) space | AC | 0.093 s | 488 KB | 11303784 |
| [1881_simulation_optimized.rs](1881_simulation_optimized.rs) \* | Rust 1.75 x64 | simulation | O(B) time; O(B) space | AC | 0.046 s | 216 KB | 11335686 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
