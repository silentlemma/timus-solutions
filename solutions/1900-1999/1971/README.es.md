# 1971. Clasificar un producto dinámico sin desbordamiento

[Timus 1971](https://acm.timus.ru/problem.aspx?space=1&num=1971) · difficulty 674 · number_theory

Problema original de Denis Dublennykh, del Campeonato de Programación Deportiva de los Urales 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un fotograma de ancho W y alto H cuesta W·H operaciones sin efectos.
Cada opción activada multiplica el coste por su factor entero k. El
equipo ejecuta p operaciones por segundo; los FPS son p dividido por el
coste resultante. Todas las opciones empiezan activadas. Clasificar la
tasa tras cada cambio de opción o resolución, además del estado inicial.

Por debajo de 10 FPS: Slideshow; desde 60 inclusive: Perfect; en otro
caso: So-so. Límites: 2 segundos, 64 MB.

## Entrada

n, 0≤n≤100000, seguido de n nombres y factores 2≤k≤100. Los nombres
tienen 1…10 letras latinas minúsculas. Después W,H,p con 320≤W≤2560,
200≤H≤1600, 1≤p≤10⁹. Sigue m, 1≤m≤100000, y m órdenes On s, Off s o
Resolution w h con iguales límites de dimensiones. On siempre encuentra
la opción desactivada y Off activada. p no cambia.

## Salida

m+1 líneas: clasificación inicial y tras cada orden. Usar exactamente
Slideshow, So-so o Perfect. La igualdad con 10 pertenece a So-so y la
igualdad con 60 a Perfect.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
2
bloom 2
shadows 7
400 250 60000000
6
Off shadows
Resolution 2560 1600
Off bloom
On shadows
Resolution 400 250
On bloom
```

```
So-so
Perfect
Slideshow
So-so
Slideshow
Perfect
So-so
```

## Solución

### Guardar exponentes exactos

Solo hay 25 primos hasta 100. Precalcular la factorización de cada factor
permitido. Para cada primo q mantener E[q], suma de exponentes en las
opciones activadas. On añade la factorización y Off la resta; cambiar
la resolución no altera exponentes. El mapa de nombres a factores permanece.

Así la representación sigue siendo exacta aunque el producto sea enorme.
Limitar el producto almacenado pierde información necesaria al desactivar
muchas opciones después. Los logaritmos flotantes pueden fallar justo
en los umbrales de FPS.

### Calcular solo hasta el umbral inferior

Sea A=W·H y L=floor(p/(10A)). Si L=0, incluso el producto vacío queda
por debajo de 10 FPS: Slideshow. En otro caso iniciar Q=1 y expandir las
potencias primas. Antes de multiplicar por q, comprobar Q>floor(L/q).
Si ocurre, el producto completo supera L: devolver Slideshow inmediatamente.
En otro caso multiplicar y seguir.

El retorno temprano no modifica ningún exponente. Si se consumen todas
las potencias, Q es el producto exacto y hay al menos 10 FPS. Responder
Perfect si Q≤floor(p/(60A)); de lo contrario So-so.

Como A≥64000 y p≤10⁹, L≤1562. Cada multiplicación correcta al menos
duplica Q, de modo que hay como máximo diez y un intento fallido,
independientemente de E[q]. Recorrer los 25 primos también es constante;
los exponentes enormes no provocan bucles largos.

### Corrección y cotas

Los exponentes representan inicialmente el producto exacto de opciones
activadas. Sumar o restar una factorización conserva el invariante, y
la resolución no lo afecta. Durante una consulta Q es un prefijo de la
factorización. Un fallo demuestra que el producto completo supera L,
equivalente a p<10A·producto. Sin fallo, el producto es exacto y su
comparación con floor(p/(60A)) equivale al umbral superior. Así todas
las categorías y ambas igualdades se deciden correctamente tras cada cambio.

El exponente máximo es 600000, 60A≤245760000 y Q nunca supera 1562.
Excepto nombres codificados, bastan enteros de 32 bits. Con límite fijo
de factores y acceso hash esperado constante, tiempo total `O(n+m)`.
Espacio `O(n+m)` incluidos búferes de entrada/salida, o `O(n)` para
el estado mantenido.

En el ejemplo propio, el producto inicial es 2·7=14 a 400×250 y da So-so. Desactivar shadows deja producto 2 y da Perfect. Ampliar a 2560×1600 da Slideshow; desactivar bloom deja producto 1 y da So-so. Reactivar shadows da Slideshow. Volver a 400×250 da Perfect, y reactivar bloom restaura el So-so inicial.

Imprimir m+1 respuestas. Preservar todos los exponentes al clasificar;
la consulta no debe consumir el estado. No dividir en Off un producto
previamente limitado. Para n=0 el producto es uno. Usar desigualdades
enteras en 10 y 60. Cambiar resolución mantiene p fijo. Evitar millones
de tokens temporales y distinguir nombres que sean prefijos de otros.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas de exponentes primos; los optimizados siguientes mantienen recuentos de factores originales.

Python lee líneas y usa claves de bytes. C++ y Go usan flujos con búfer;
Rust guarda una cadena de entrada y presta subcadenas para nombres. Java
usa búfer de bytes y codifica nombres en long con base 27 y dígitos
1…26: hasta diez letras caben y los dígitos no nulos distinguen
prefijos. Java recorre 25 primos al actualizar; las otras versiones usan
factores dispersos.

## Soluciones optimizadas

Los optimizados distintos sustituyen las actualizaciones de exponentes primos y la reconstrucción acotada durante cada clasificación por 101 contadores de factores 2…100 y un producto mantenido. Reducen trabajo fijo por comando, no la cota asintótica esperada O(n+m). Once factores activos cuestan al menos 2¹¹·320·200 operaciones por fotograma: ni p=10⁹ permite alcanzar 10 FPS. Los contadores exactos se conservan cuando el producto visible no sirve; nunca se divide un producto truncado.

Python mantiene el producto exacto solo con hasta diez opciones, como máximo 100¹⁰=10²⁰, mediante enteros exactos. Al bajar de once a diez lo reconstruye desde los recuentos; una máscara de presencia visita solo factores con multiplicidad no nula. Con más opciones devuelve Slideshow sin usar el producto obsoleto. Frente a la lista de respuestas y join final del Python sencillo, el optimizado escribe respuestas cortas en bytes mediante stdout con búfer y no conserva O(m) respuestas. Ambos Python ya leen por líneas; no se atribuye a Python una nueva ventaja de entrada en flujo.

Go y Rust limitan el producto a floor(10⁹/(10·320·200))+1=1563. La multiplicación previa al límite no supera 1563·100=156300. Al desactivar, solo se divide un producto exacto; uno truncado se reconstruye únicamente cuando quedan hasta diez opciones, recorriendo 101 contadores fijos y hasta diez factores. Sus mapas guardan claves de nombres inyectivas en base 27 y 64 bits y factores de un byte, en vez de claves de texto; los dígitos no nulos preservan longitudes distintas. Go sencillo ya usa entrada y salida con búfer; el optimizado especializa el análisis y compacta el mapa. Rust además sustituye la String de entrada completa y la String de respuestas del sencillo por una línea reutilizada y BufWriter.

Con tokens de ancho acotado, el estado mantenido es O(n) más contadores y búferes fijos. Leer L bytes añade O(L) tiempo y los programas por líneas conservan el búfer de la línea más larga. Los cambios pueden reducir constantes y almacenamiento retenido. Los pares siguientes son mediciones individuales, no una garantía de que una sola modificación explique toda la diferencia temporal.

Se cuentan las opciones activas por multiplicador. Con más de diez opciones, incluso el coste mínimo produce Slideshow. Al regresar al intervalo pequeño, se reconstruye el producto a partir de los recuentos. Mientras sea exacto, se actualiza por multiplicación o división.

El envío 11318058 en Python tardó 0.296 s y usó 12456 KB. La versión sencilla tardó 0.343 s y usó 15812 KB.

El envío 11318061 en Go tardó 0.078 s y usó 2824 KB. La versión sencilla tardó 0.312 s y usó 12816 KB.

Se limita el producto a un valor fijo que da Slideshow incluso con el equipo más potente y la resolución mínima. Mientras el producto sea exacto, se divide por el multiplicador de la opción desactivada. Si se había alcanzado el límite, se reconstruye el producto a partir de los recuentos cuando quedan como máximo diez opciones.

El envío 11318063 en Rust tardó 0.046 s y usó 2436 KB. La versión sencilla tardó 0.078 s y usó 10176 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321877 · Java 1.8 №11321942 · Python 3.12 x64 №11321941 · Go 1.14 x64 №11322079 · Rust 1.75 x64 №11322080.

Los pares siguientes son históricos para los bytes anteriores a las correcciones numéricas: Go sencillo #11322079 (0,312 s / 12816 KB), Go optimizado #11318061 (0,078 s / 2824 KB), Java #11321942 (0,171 s / 14264 KB) y Rust optimizado #11318063 (0,046 s / 2436 KB). Los archivos actuales necesitan nuevos Accepted de sus bytes exactos. Go sencillo conserva entrada de texto habitual y convierte números con strconv.Atoi; los otros tres analizadores consumen ahora + opcional. Las regresiones case_066 y case_067 cubren signo positivo explícito y cantidad decimal de comandos con ceros iniciales. Se conservan algoritmos de producto, bases y comentarios útiles.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1971_number_theory.cpp](1971_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(n+m) | AC | 0.093 s | 7196 KB | 11321877 |
| [1971_number_theory.go](1971_number_theory.go) | Go 1.14 x64 | number_theory | O(n+m) | AC | 0.359 s | 12740 KB | 11333439 |
| [1971_number_theory.java](1971_number_theory.java) | Java 1.8 | number_theory | O(n+m) | AC | 0.171 s | 14272 KB | 11333942 |
| [1971_number_theory.py](1971_number_theory.py) | Python 3.12 x64 | number_theory | O(n+m) | AC | 0.343 s | 15812 KB | 11321941 |
| [1971_number_theory.rs](1971_number_theory.rs) | Rust 1.75 x64 | number_theory | O(n+m) | AC | 0.078 s | 10176 KB | 11322080 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1971_number_theory_optimized.py](1971_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(n+m) | AC | 0.296 s | 12456 KB | 11318058 |
| [1971_number_theory_optimized.go](1971_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(n+m) | AC | 0.046 s | 2832 KB | 11333448 |
| [1971_number_theory_optimized.rs](1971_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(n+m) | AC | 0.015 s | 2416 KB | 11333964 |

\* No hay envíos ajenos en Rust ni recurriendo a compiladores antiguos: la clasificación numérica es desconocida, no un fallo medido. La aprobación cualitativa existente estaba vinculada al antiguo fuente optimizado; al cambiar los bytes del analizador queda sin aplicar hasta obtener nuevo Accepted exacto y revisar el vínculo. Se mantiene el asterisco existente.
