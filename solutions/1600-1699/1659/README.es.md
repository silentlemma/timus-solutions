# 1659. Triángulos regulares

[Timus 1659](https://acm.timus.ru/problem.aspx?space=1&num=1659) · dificultad 650 · geometry

Problema original de Vladimir Yakovlev, del cuarto de final de la subregión oriental del NEERC 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se da un triángulo regular. Hay que marcar seis puntos más, tres
estrictamente dentro y tres estrictamente fuera, de modo que los nueve
puntos sean vértices de al menos nueve triángulos regulares, incluido el
dado. Dos cualesquiera de los nueve puntos deben distar al menos 1, cada
punto nuevo debe estar a al menos 0,1 de los lados del triángulo, y los
lados se consideran iguales si difieren en a lo sumo 10⁻⁶.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Tres líneas con los vértices del triángulo. Las coordenadas valen a lo
sumo 100 en valor absoluto y los lados miden al menos 10.

## Salida

Los tres puntos interiores y luego los tres exteriores, uno por línea.

## Evaluación

El repositorio usa `judging: checker`: acepta seis puntos nuevos válidos sin compararlos con coordenadas de referencia. Lee exactamente doce tokens flotantes finitos e ignora los saltos de línea. Los tres primeros deben estar estrictamente dentro y los tres últimos fuera. Cada punto nuevo debe distar al menos 0,1−10⁻⁶ de los tres segmentos cerrados de los lados. Las 36 parejas de los nueve puntos deben distar al menos 1−10⁻⁶. Entre las 84 ternas, al menos nueve deben tener diferencia entre lado mayor y menor de como máximo 10⁻⁶. Rechaza tokens ausentes/sobrantes, NaN e infinitos; ignora el argumento de referencia. El enunciado pide un punto por línea y todas las implementaciones lo cumplen. La respuesta mostrada es una construcción válida, no una salida única.

## Ejemplos

### Ejemplo 1

Entrada:

```
0 0
12 0
6 10.392304845413
```

Salida:

```
3.0000000000 1.7320508076
9.0000000000 1.7320508076
6.0000000000 6.9282032303
15.0000000000 8.6602540378
-3.0000000000 8.6602540378
6.0000000000 -6.9282032303
```

Se acepta cualquier respuesta válida. Se muestra un ejemplo propio con lado 12. La prueba 12 conserva la entrada publicada anterior con una respuesta válida. El enunciado original da deliberadamente una respuesta incorrecta a su muestra: esos puntos solo forman tres triángulos regulares.

## Solución

Se coloca el centro g del triángulo en el origen y se llaman a, b y c los
vectores hacia los vértices A, B y C; tienen la misma longitud, forman
120° entre sí y a + b + c = 0. Los puntos interiores son t·a, t·b, t·c y
los exteriores −s·a, −s·b, −s·c. Cada terna es por sí sola un triángulo
regular, y con el dado suman tres.

Los otros seis salen de ternas como A, el punto interior t·b y el
exterior −s·c. Girar el plano 60° en el sentido adecuado lleva a en −c y
b en −a, así que lleva el lado de t·b a A, es decir a − t·b, a −c + t·a.
Ese vector es igual a −s·c − t·b exactamente cuando s = 1 + t (usando
a + b = −c), y con esa elección la terna es regular. Cada vértice se
combina así con sus dos vecinos, lo que da seis triángulos y nueve en
total.

La solución toma t = 1/2 y s = 3/2. Con lados de al menos 10, todas las
distancias quedan holgadamente por encima de los límites: el triángulo
interior tiene lado de al menos 5, un punto interior está a un cuarto del
radio circunscrito (al menos 1,44) del lado más cercano, y uno exterior
queda un radio entero más allá del lado más cercano. `O(1)`.

Detalles a tener en cuenta:

- los vértices pueden venir en cualquier orden, horario o antihorario; a
  la construcción le da igual;
- los puntos exteriores de un triángulo grande quedan muy fuera del
  cuadrado de la entrada, cosa que el enunciado permite;
- la respuesta no se compara sino que se verifica: el comprobador cuenta
  los triángulos regulares y revisa todas las distancias.

## Soluciones optimizadas

Los ocho archivos usan las mismas dos homotecias respecto al centroide, con escalas 1/2 y −3/2. No hay otro algoritmo geométrico ni tabla: tres vértices y seis puntos de salida requieren O(1) aritmética y almacenamiento de coordenadas. Las alternativas reducen E/S y objetos temporales, no el número de puntos.

Python `1659_geometry_optimized.py` desempaqueta seis float desde stdin binario, conserva una tupla de tres pares, enlaza stdout.write una vez y escribe seis f-strings directamente. El didáctico crea una lista de float, otra de puntos y seis cadenas antes de join. Rust `1659_geometry_optimized.rs` lee un vértice por línea no vacía mediante BufRead bloqueado, guarda un array fijo de tres pares y escribe mediante stdout bloqueado; el didáctico lee todo, recopila `Vec<f64>` y acumula String con format!. Go `1659_geometry_optimized.go` usa ScanWords/strconv.ParseFloat, array fijo de puntos y arrays iniciales de 512 bytes para escáner/salida; AppendFloat crea un único slice de bytes antes de un Write. El didáctico usa fmt.Fscan/Fprintf con flujos con búfer. Se conservan estas diferencias reales, los archivos didácticos y sus comentarios.

Se conservan debajo las mediciones Accepted emparejadas. Las alternativas Rust/Go reportan menos memoria pero más tiempo bruto; su nombre no demuestra mayor velocidad. Un tick y ejecuciones distintas no prueban una aceleración controlada.

El envío 11318089 en Python tardó 0.062 s y usó 364 KB. La versión sencilla tardó 0.093 s y usó 476 KB.

El envío 11318101 en Rust tardó 0.015 s y usó 240 KB. La versión sencilla tardó 0.001 s y usó 272 KB.

El envío 11318105 en Go tardó 0.031 s y usó 940 KB. La versión sencilla tardó 0.015 s y usó 1116 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321944 · Java 1.8 №11321945 · Rust 1.75 x64 №11321946 · Go 1.14 x64 №11322066 · Python 3.12 x64 №11322068.

## Notas por lenguaje

Todas las versiones usan doble precisión y diez cifras tras el punto decimal. C++ usa scanf/printf; Java lee todo, analiza seis double y formatea con Locale.US para mantener el punto. La alternativa Rust espera una pareja de coordenadas por línea, según el enunciado. El centroide, no el origen, garantiza invariancia ante traslación y orden de vértices. La salida puede superar el cuadrado de entrada. O(1) en la tabla describe geometría con tokens de coordenadas de tamaño fijo; leer I caracteres y escribir B cuesta O(I+B), y las variantes read-all conservan la entrada.

La cobertura aplica los [criterios comunes](../../RATING_CRITERIA.md). Bastan C++/Java didácticos sin copias idénticas. Go didáctico también pasa: 1116 KB exige ambas métricas; el único rival exacto #11027673 a 0,015 s / 1092 KB da límites 0,031 s / 1255,80 KB. La alternativa Go está bajo 1024 KB y solo compara tiempo. Python didáctico #11322068 a 0,093 s / 476 KB excede el límite 0,078 s; cubre Python #11318089 a 0,062 s / 364 KB, conservando el sencillo por claridad y corrección. Siete rivales exactos Python eligen al tercero #10632237 a 0,062 s / 580 KB. Rust tiene un rival antiguo Rust 1.45 tras ampliar versiones del mismo lenguaje; no referencia exacta pequeña, ambas versiones pasan ranking ordinario. Se conserva Accepted bruto 0,001 s y se eleva a 0,015 s al comparar. No cambian IDs Accepted, compiladores ni pares de mediciones.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1659_geometry.cpp](1659_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 136 KB | 11321944 |
| [1659_geometry.go](1659_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 1116 KB | 11322066 |
| [1659_geometry.java](1659_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.078 s | 1056 KB | 11321945 |
| [1659_geometry.py](1659_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.093 s | 476 KB | 11322068 |
| [1659_geometry.rs](1659_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.001 s | 272 KB | 11321946 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1659_geometry_optimized.py](1659_geometry_optimized.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.062 s | 364 KB | 11318089 |
| [1659_geometry_optimized.rs](1659_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 240 KB | 11318101 |
| [1659_geometry_optimized.go](1659_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 940 KB | 11318105 |
