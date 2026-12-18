# 1600. El aeropuerto

[Timus 1600](https://acm.timus.ru/problem.aspx?space=1&num=1600) · dificultad 552 · geometry

Problema original de Vladimir Yakovlev, del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Como máximo 500 objetos se mueven en tres dimensiones en línea recta y con velocidad constante. Inicialmente cada par está a más distancia que d. Hallar el primer instante no negativo en que algún par queda a distancia como máximo d. La tangencia cuenta; si varios pares llegan a la vez, se admite cualquiera.

0.1 ≤ d ≤ 10000. El valor absoluto de cada coordenada inicial es como máximo 10000 y la rapidez de cada objeto (norma euclídea de su velocidad) como máximo 100. El enunciado no limita los dígitos decimales.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primera línea: n y d. Siguen n líneas con x, y, z, vx, vy, vz: posición inicial y componentes de velocidad. Los objetos se numeran de 1 a n en orden de entrada. Se permiten fracciones; acotar componentes por separado no sustituye la cota de la norma.

## Salida

Imprimir `OK` si nunca se alcanza la distancia crítica. En otro caso, `ALARM!`, seguido del primer instante redondeado a tres decimales y dos índices distintos. Se permite cualquier orden del par.

## Comprobación

El verificador local separa por espacios y exige exactamente `OK` en casos sin alarma. En otro caso exige cuatro tokens: `ALARM!`, un tiempo decimal finito no negativo y dos índices distintos de 1..n. El error absoluto respecto al primer tiempo guardado no supera 0.0011. Además reconstruye el par elegido con racionales exactos de los decimales originales y demuestra que su primera entrada cae en tiempo propuesto ±0.0011, evaluando el polinomio antes/en/después del punto más cercano, sin raíz flotante. Admite otro par simultáneo y ambos órdenes. El tiempo mínimo guardado sigue siendo de confianza: el verificador no enumera todos los pares. Las regresiones de tiempos enormes y casi tangencias tienen respuestas analíticas.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 2
0 0 0 1 0 0
10 0 0 -1 0 0
```

Salida:

```
ALARM!
4.000 1 2
```

La separación empieza en 10 y disminuye 2 por segundo, por lo que llega a 2 tras 4 segundos. El ejemplo publicado anterior se conserva como prueba 14.

## Solución

Para cada par, posición relativa p y velocidad v dan a=v·v, b=p·v, c=p·p−d², inicialmente c>0. La frontera cumple a t²+2 b t+c=0. Si b≥0 no se aproxima; si Δ=b²−ac<0 pasa de largo. En otro caso a>0 y la raíz menor es la primera entrada; Δ=0 es tangencia válida. Toda primera alarma pertenece a un par: basta enumerar n(n−1)/2, como máximo 124750, y elegir la menor entrada.

Las bases C++, Java y Rust normalizan decimales a escala entera común; Go lee racionales exactos y elimina denominadores, Python usa `Fraction` antes de la misma reducción. No se redondea entrada para decidir signos. Las cinco bases siguen en archivos separados; comparación final y formato se corrigieron junto con los optimizados. Los cocientes flotantes normalizados anteriores perdían milisegundos en tiempo 9·10^40.

El tiempo se guarda como coeficientes exactos de una cuadrática. Para comparar primera raíz r con racional q se usa el vértice −b/a: en/después del vértice r≤q; antes, el signo de a q²+2 b q+c es el de r−q. Entre dos raíces se comprueba primero si la derecha queda después del vértice izquierdo. Si no, se elimina su término cuadrático en el polinomio izquierdo, quedando una expresión lineal cuyo signo es otra comparación racional. Se reconocen raíces iguales sin elegir el par por un empate flotante.

Solo se redondea la raíz ganadora. Python, Go y Java calculan exactamente floor(sqrt(Δ·scale²)) y un cociente entero para floor(scale·r); una comparación racional corrige la posible unidad de exceso. Java 8 usa raíz entera de Newton. C++ y Rust encierran la raíz escalada con duplicaciones y búsqueda binaria. Con scale=2000, `(floor(2000r)+1)//2` produce milisegundos con mitades hacia arriba. Se separan segundos enteros y tres dígitos, sin float ni dependencia del límite decimal de enteros Python. El barrido también usa una cota entera exacta.

Regresiones: 15 pasa fuera de d=1 por exactamente 10^-40; 16 incluye un token legal de 163 caracteres con ceros; 17 tiene tiempo 9·10^40; en 18 dos tiempos enormes difieren un segundo y se exige par 1,3; 19 tiene tiempo 9·10^200; 20 cruza solo 10^-70 dentro de tangencia. Velocidades relativas diminutas impiden una cota general del tiempo.

La complejidad distingue pares de precisión. I es tamaño de entrada, B máxima precisión normalizada de operandos/salida, P coste de analizar/escalar, A(B) cota exacta por par incluyendo comparar raíces, R(B) coste de redondeo entero final. Total O(P+n² A(B)+R(B)); solo operandos de tamaño fijo justifican O(n²) entre pares. La multiplicación propia es cuadrática en grupos de dígitos; reducción racional, enteros de biblioteca y división dependen de precisión. C++/Rust redondean con O(B) evaluaciones exactas del polinomio: R(B)=O(B M(B)) con coste multiplicativo M(B); los otros usan raíz/división entera. Arreglos exactos O(nB), temporales de par/mejor raíz O(B), entrada retenida añade O(I). No se guardan todos los pares. Python ordenado por x ordena n objetos y tiene pico O(n) de cortes, pero conserva un peor número cuadrático de pares.

La prueba 21 reproduce underflow: rapidez 5 e-160 da discriminante flotante−5 e-324 para una intersección real. Las cotas flotantes incluyen por ello un mínimo positivo 1 e-280. Con coordenadas acotadas por 10000 y rapidez por 100, supera conservadoramente errores subnormales propagados; los casos diminutos/inciertos pasan a aritmética exacta y no se rechazan con tolerancia nula.

## Soluciones optimizadas

- C++ conserva la entrada con búfer y la ruta exacta de centésimas. Los demás decimales también reciben filtros conservadores de fallos con margen positivo de subdesbordamiento. Una cota superior de la mejor entrada exacta, redondeada hacia arriba, descarta pares aún exteriores y acercándose en ese instante. Solo se descartan fallos certificados; los demás se verifican, comparan y redondean con enteros completos. Si la cota no es representable de forma segura, se omite esa poda.
- `1600_geometry_optimized.py` guarda enteros exactos, ordena por x con índices originales, rechaza pares que no pueden acercarse sobre x y corta usando `floor(best_time)+1` exacto. Índices y cota conservadora siguen válidos para tiempos enormes.
- `1600_bruteforce_geometry.py` analiza una sola vez los coeficientes decimales exactos, los normaliza a escala entera común y enumera todos los pares; no usa el barrido ordenado por x del otro Python. Una prueba polinómica exacta en la cota superior de la mejor entrada evita comparaciones inútiles de raíces. Los exponentes habituales ocupan un byte; un diccionario conserva exponentes mayores sin restringir su rango. Se libera la entrada plana al agrupar objetos, evitando dos matrices enteras completas simultáneas. Orden y redondeo siguen exactos; espacio O(nB+W), con precisión B y longitud máxima de línea W. Se vacían stdout y stderr antes de os._exit(0).
- Java conserva tokens con búfer y objetos double/`BigDecimal`, frente a `Scanner`/matriz global `BigInteger` didácticos. Cotas de error rechazan fallos claros y cada superviviente elimina escala decimal para una cuadrática entera. Velocidades no nulas que sufren underflow no se tratan como idénticas.
- Go conserva objetos flotantes y cadenas originales frente a la base racional/entera global. Filtra fallos claros; el resto usa coeficientes racionales exactos, elimina denominadores, compara raíces y redondea con raíz entera. Tokens de velocidad idénticos permiten rechazo seguro barato. El tokenizador con búfer crece dinámicamente.
- `1600_geometry_math_optimized.rs` comprueba la ruta i128 acotada antes de reservar arreglos globales de enteros grandes. Filtros flotantes conservadores de fallo/plazo preceden ahora a ambas rutas exactas; casos ambiguos y subdesbordamiento mantienen la aritmética exacta. La prueba del plazo en i128 solo se usa dentro de cotas demostradas. Los candidatos restantes se amplían para comparar y redondear raíces exactamente. Se conserva la otra versión Rust anterior.

Cada fila de la tabla dispone ahora de un Accepted del código actual exacto. Las mediciones anteriores son comparaciones históricas, no se transfieren al código corregido. Se conservan cinco versiones didácticas y siete alternativas optimizadas distintas.

## Notas de lenguaje

Todas las versiones ordenan raíces y redondean con enteros exactos. C++/Rust renovados usan flotantes solo para rechazos certificados; el nuevo Python exhaustivo usa enteros escalados. Mantener el plazo conservador se incluye en el coste exacto por par A(B), conservando la cota dependiente de precisión. Se mantienen las bases y el Python ordenado por x. Las tablas dan medidas emparejadas y compiladores reales; solo se omite memoria cuando es menor de 1024KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1600_geometry.cpp](1600_geometry.cpp) | G++ 13.2 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.343 s | 600 KB | 11333884 |
| [1600_geometry.go](1600_geometry.go) | Go 1.14 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.109 s | 2772 KB | 11333414 |
| [1600_geometry.java](1600_geometry.java) | Java 1.8 | geometry | O(P + n² A(B) + R(B)) | AC | 0.234 s | 7016 KB | 11333934 |
| [1600_geometry.py](1600_geometry.py) | Python 3.12 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.171 s | 1652 KB | 11333881 |
| [1600_geometry.rs](1600_geometry.rs) | Rust 1.75 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.234 s | 616 KB | 11333960 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1600_geometry_optimized.py](1600_geometry_optimized.py) | Python 3.12 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.093 s | 1260 KB | 11333882 |
| [1600_bruteforce_geometry.py](1600_bruteforce_geometry.py) | Python 3.12 x64 | bruteforce, geometry | O(P + n² A(B) + R(B)) | AC | 0.171 s | 1336 KB | 11334241 |
| [1600_geometry_optimized.java](1600_geometry_optimized.java) | Java 1.8 | geometry | O(P + n² A(B) + R(B)) | AC | 0.109 s | 2844 KB | 11333937 |
| [1600_geometry_optimized.go](1600_geometry_optimized.go) | Go 1.14 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.031 s | 4276 KB | 11333423 |
| [1600_geometry_optimized.cpp](1600_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.015 s | 500 KB | 11334112 |
| [1600_geometry_optimized.rs](1600_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.031 s | 544 KB | 11333962 |
| [1600_geometry_math_optimized.rs](1600_geometry_math_optimized.rs) | Rust 1.75 x64 | geometry, math | O(P + n² A(B) + R(B)) | AC | 0.015 s | 460 KB | 11334362 |
