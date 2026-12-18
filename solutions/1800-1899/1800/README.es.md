# 1800. Primera cara de contacto de un segmento que cae y gira

[Timus 1800](https://acm.timus.ru/problem.aspx?space=1&num=1800) · dificultad 169 · math

Problema original de Alex Samsonov, de la subregión oriental del NEERC 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una tostada, un segmento delgado de longitud l, cae desde la altura h
con la mantequilla hacia abajo, sostenida horizontal. Cae libremente
(g = 9,81 m/s²) y gira alrededor de su centro a ω revoluciones por
minuto en un plano vertical. ¿Qué lado toca primero el suelo? Se
garantiza que no lo toca estando vertical.

Tiempo límite:0.5 segundos. Memoria límite:64MB.

## Entrada

l y h en centímetros y ω en revoluciones por minuto, enteros de 1 a
1000.

## Salida

Imprime butter si toca primero la cara con mantequilla inicialmente inferior; en otro caso bread.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

[tests/test_endpoint_face.py](tests/test_endpoint_face.py) compara la paridad de eventos verticales con un recorrido continuo independiente, usando búsqueda ternaria de la pendiente cóncava. También prueba el contacto interior cuyo cuarto representativo es posterior, pero conserva la misma cara.

## Ejemplos

### Ejemplo 1

Entrada:

```
20 200 10
```

Salida:

```
butter
```

### Ejemplo 2

Entrada:

```
20 200 30
```

Salida:

```
bread
```

## Solución

Sean H=h/100 metros, semilongitud a=l/200 y velocidad angular w=2πr/60, donde r es rpm de entrada. El centro está a H−gt²/2 y el extremo inferior a f(t)=H−gt²/2−a|sin(wt)|, inicialmente positivo. Primer contacto es el primer valor no positivo; cuarto de vuelta k con k mod4 igual0 o3 da butter, otros bread. Una frontera horizontal comparte cara entre sus dos cuartos; el primer contacto vertical está excluido.

q=π/(2w)=15/r, recorrer[kq,(k+1)q]. En pares |sin| crece, f decrece estrictamente y basta el final. En impares θ=wt−floor(k/2)π∈[π/2,π], f′=−gt−aw cosθ, f″=−g+aw²sinθ, f‴=aw³cosθ≤0. La pendiente es cóncava, comienza negativa y tiene a lo sumo un máximo interior. Bases bisecan f″100 veces para el máximo; si la pendiente allí es positiva, otras100 bisecciones hallan primer cero de f′, mínimo local de f. Comparar mínimo y final con cero: solo el final puede perder contacto interior. Cuartos anteriores descartados, el primero con contacto da la cara correcta.

El centro cae a más tardar en sqrt(20/9.81) segundos, y sqrt(20/9.81)<1.428; con r≤1000 bastan96 cuartos. Barrido completo O(Q·100), Q≤96, escrito O(r) con pasos fijos, estado geométrico O(1). Python y Rust base guardan entrada física O(I) en memoria/tiempo; C++ y compactos Java/Go/Rust usan búfer de flujo/recarga acotado; Java docente conserva Scanner, cuyo almacenamiento interno es distinto del estado geométrico constante. No se relaja precisión ni se calcula solo caída del centro.

Ejemplos propios con20cm y200cm:10rpm toca en cuarto 0(butter),30rpm en cuarto1(bread). Pruebas cubren segmento largo bajo, vecinos verticales, contacto horizontal exacto y mínimo interior impar con final positivo. En centímetros enteros, primer contacto vertical equivale a(2h−l)r²=981·15²·n² para n impar positivo: antes de ese instante el centro es más alto y desplazamiento≤a, así todos los huecos previos son positivos. Generadores excluyen igualdad exactamente;19,500,15 no está definido, alturas499/501 son vecinos válidos de caras opuestas.

Una comprobación numérica independiente puede subdividir cada cuarto acotando por separado altura del centro y desplazamiento del extremo, sin resolver raíces de f′ o f″. Cotas inferiores positivas descartan intervalos; muestras negativas prueban contacto y aritmética racional entera evalúa extremos, incluida igualdad horizontal válida. Harían falta márgenes numéricos conservadores; seguiría siendo verificación dirigida y no prueba exhaustiva sobre todas las ternas válidas.

## Soluciones optimizadas

Se conservan los diez fuentes byte por byte. C++ compacto cambia solo scanf/puts, cálculo100pasos igual a base. Rust compacto conserva barrido completo,60pasos en ambas bisecciones, getchar/putchar y entrada C sin String/vector de entrada. Los intervalos impares positivos tienen razón de extremos≤2,60 divisiones por dos alcanzan precisión double; se conserva mínimo interior y paridad absoluta.

Python compacto empieza en max(0,floor(t₀/q)−1), t₀=sqrt(2max(0,H−a)/g). Antes no hay contacto porque desplazamiento≤a; cuarto previo protege redondeo y contacto llega antes del siguiente extremo vertical desde t₀, quedando como máximo cuatro cuartos próximos. Conserva AMBAS bisecciones de curvatura y pendiente con60pasos. Entrada física sigue completa O(I), solo geometría constante; print,stdout.flush,os._exit completan salida antes de omitir cierre del intérprete. Un fuente seleccionado CPython, sin copia PyPy.

Java compacto determina la cara sin localizar el instante del primer contacto. Se considera la continuación matemática de la caída y la rotación después del contacto. En el contacto la altura del centro no supera la semilongitud a; toda posición vertical posterior tiene el extremo inferior bajo el suelo. Las alturas verticales decrecen estrictamente. Sea j=2k+1 el primer extremo vertical de altura no positiva. El anterior, si existe, es positivo y precede al contacto; este ya ocurre a más tardar en j. La cara es constante entre verticales consecutivas, aunque un contacto interior preceda al cuarto representativo. Para j=1 es el cuarto inicial con mantequilla abajo; los siguientes intervalos de media vuelta alternan. La respuesta es butter si k es par. El enunciado excluye el primer contacto vertical.

En el extremo j el tiempo es 15j/r segundos. Multiplicar su altura por 200r², positivo, da la prueba exacta (2h−l)r²−220725(2k+1)²≤0; 220725=981·15² incorpora gravedad 9.81 y centímetros. El primer k apto está en 0..48: (2h−l)r²≤2·1000³ y 220725·97² supera esa cota. La búsqueda binaria monótona entera necesita como máximo seis comparaciones. Productos con 64 bits con signo; no usa punto flotante ni trigonometría. Para I bytes físicos de entrada, tiempo O(I+log49), espacio retenido O(1); recarga 64 bytes y vacía la respuesta completa antes del retorno normal de main. Go compacto sigue recorriendo desde el cuarto 0 con desplazamiento analítico del máximo de pendiente y 100 bisecciones del cero; su lector de 256 bytes evita fmt y procesa tres tokens de hasta cuatro cifras. El extremo 97 es un testigo de la trayectoria continuada, sin afirmar que el primer contacto físico necesite más de 96 cuartos.

C++ tiene igual tiempo mostrado y menor memoria registrada que su base. Java, Go y Rust mejoran ambas métricas. CPython compacto registra menor tiempo pero más memoria que su base; ambos registros Python quedan estrictamente bajo el límite de exención de memoria. Las observaciones emparejadas no prueban que un tick sea repetible. Compiladores y pares exactos con fuente coincidente figuran solo en las tablas.

## Notas por lenguaje

Las cinco familias tienen fuentes compactas aptas según los [criterios compartidos](../../RATING_CRITERIA.md). Se excluye memoria solo estrictamente por debajo de 1024 KB; en otro caso se evalúan ambas métricas. Java/Python legibles siguen siendo pedagógicos aunque no cumplan el objetivo rápido. Las tablas dan compiladores y pares actuales, sin tomar memoria de otro intérprete o ejecución histórica.

Los registros Python seleccionados usan CPython, no PyPy. La prueba anterior conserva el dominio entero acotado, la exclusión del primer contacto vertical y el convenio de frontera horizontal. Las suites completas ejecutan todos los casos guardados y generados, incluido un contacto interior de cuarto impar que se pierde al mirar solo extremos. No hay secuencia de respuestas pregenerada.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1800_math.cpp](1800_math.cpp) | G++ 13.2 x64 | math | O(omega) | AC | 0.015 s | 372 KB | 11304236 |
| [1800_math.go](1800_math.go) | Go 1.14 x64 | math | O(omega) | AC | 0.031 s | 1084 KB | 11289935 |
| [1800_math.java](1800_math.java) | Java 1.8 | math | O(omega) | AC | 0.109 s | 1576 KB | 11304238 |
| [1800_math.py](1800_math.py) | Python 3.12 x64 | math | O(omega) | AC | 0.093 s | 592 KB | 11289938 |
| [1800_math.rs](1800_math.rs) | Rust 1.75 x64 | math | O(omega) | AC | 0.046 s | 236 KB | 11304241 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1800_math_optimized.cpp](1800_math_optimized.cpp) | G++ 13.2 x64 | math | O(omega) | AC | 0.015 s | 100 KB | 11307243 |
| [1800_math_optimized.java](1800_math_optimized.java) | Java 1.8 | math | O(I+log49) time; O(1) space | AC | 0.093 s | 336 KB | 11341254 |
| [1800_math_optimized.rs](1800_math_optimized.rs) | Rust 1.75 x64 | math | O(Q·60) time; O(1) space | AC | 0.031 s | 60 KB | 11325533 |
| [1800_math_optimized.py](1800_math_optimized.py) | Python 3.12 x64 | math | O(Q·60) time; O(1) auxiliary state | AC | 0.078 s | 1008 KB | 11327037 |
| [1800_math_parsing_optimized.go](1800_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(omega) | AC | 0.015 s | 836 KB | 11329344 |
