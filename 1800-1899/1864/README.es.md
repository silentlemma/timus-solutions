# 1864. Reunión en casa de Den

[Timus 1864](https://acm.timus.ru/problem.aspx?space=1&num=1864) · dificultad 177 · math

Problema original del folclore (preparado por Daniil Ayzenshteyn), del Campeonato Abierto de la Universidad Federal de los Urales, 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

n amigos fueron a casa de Den; el amigo i compró aᵢ litros de zumo, y
todos, Den incluido, bebieron lo mismo. Luego Den paga 100 rublos por
el zumo que bebió quien no lo había comprado, repartidos con justicia
entre los amigos que compraron más de lo que bebieron. ¿Cuántos rublos
recibe cada amigo, redondeando hacia abajo?

Límite de tiempo: 1.0 segundo. Límite de memoria: 64 MB.

## Entrada

n (2 ≤ n ≤ 100), luego a₁, …, aₙ (0 ≤ aᵢ ≤ 100) con suma positiva.

## Salida

Los rublos de cada amigo, redondeados hacia abajo.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
9 6 1 4
```

Salida:

```
71 28 0 0
```

### Ejemplo 2

Entrada:

```
2
6 9
```

Salida:

```
20 80
```

## Solución

Sea S el zumo total y c=S/(n+1) lo que bebe cada persona, incluido Den. El amigo i aporta para otros max(0,a_i-c) litros; los 100 rublos se reparten proporcionalmente a esas cantidades positivas. Multiplicar por n+1 da créditos enteros e_i=max(0,a_i(n+1)-S), respuesta floor(100 e_i/D), D=sum(e_i). Antes de recortar, los créditos suman S>0, por tanto D≥S>0. No hay división por cero. Redondear cada parte hacia abajo puede dejar dinero; no se fuerza suma 100.

C++/Go/Java/Rust sencillos calculan una vez S, créditos y denominador: tiempo O(n), espacio auxiliar O(n) para arreglos/vectores y salida retenida. Python sencillo recalcula sum(over) para CADA respuesta del generador; n sumas de n créditos cuestan O(n²), almacenando O(n). Se conserva esa versión didáctica correcta. Python y Rust sencillo leen toda la entrada: espacio máximo O(n+I), lectura O(I) para I bytes. Las magnitudes acotadas usan aritmética de palabra fija.

S≤10000, a_i(n+1)≤10100, crédito≤10100, D≤(n+1)S≤1010000; numerador 100 e_i≤1010000. Todo cabe en 32 bits con signo, también en i64. Como e_i≤D, cada salida es 0..100. Compras cero o exactamente iguales al consumo reciben cero.

Primer ejemplo propio: S=20, cinco personas beben 4; excedentes positivos 5y2litros. Pagos floor(500/7)=71 y floor(200/7)=28, dos ceros y sobra un rublo. En el segundo S=15, cada uno bebe 5; excedentes1y4 dan 20y80. Den también bebe y no se puede omitir.

## Soluciones optimizadas

Todos conservan la fórmula exacta. Java analiza dígitos directamente con System.in.read(), sin búfer explícito de tokens ni expresiones de Scanner. Reutiliza bought[] para créditos y codifica hasta cuatro bytes por amigo (0..100 y separador) en arreglo 4n, escrito una vez. Solo cambia su comentario de análisis: tokens ejecutables iguales, pero Accepted 11327834 y 0.093 s/368 KB corresponden a bytes anteriores; falta Accepted exacto nuevo. Su fila histórica sin asterisco cumple la meta temporal común, sin otra meta de primer puesto.

C++ cambia dos vectores por dos arreglos fijos de 100int. Rust reutiliza uno de 100i64 para compras y créditos, usa C getchar/putchar y retorna normalmente, preservando comentarios de seguridad. Esos arreglos explícitos ocupan 800 bytes en los compiladores x64 registrados más estado constante: espacio auxiliar O(1) bajo capacidad fija 100amigos y tiempo O(n). No se construyen String de entrada/salida de longitudn.

Go compacto recarga 256 bytes, mantiene cursor local entre dígitos, reutiliza compras y añade números con escrituras completas. Arreglos/salida siguen en O(n). Ambos Python compactos calculan una vez el denominador común, pasando de O(n²) a O(n), pero retienen O(n+I) para datos/entrada/salida. El PyPy anterior vacía stdout antes de os._exit(0); el CPython parsing vacía stdout Y stderr. El cierre no cambia la matemática ni garantiza velocidad portable.

Pares históricos: C++0.015 s/192 KB→0.015 s/104 KB; Go0.031 s/1116 KB→0.015 s/804 KB; Java0.125 s/1720 KB→0.093 s/368 KB; Rust0.031 s/236 KB→0.046 s/48 KB. Python baseCPython0.093 s/412 KB→compactoPyPy0.140 s/212 KB cambia código y entorno y es más lento en esta pareja; el otro CPython compacto mide 0.062 s/640 KB. Rust también es menor pero más lento; C++ empata. Se conservan sencillos y las dos alternativas Python distintas. Mejorar 30% es información histórica, no regla vigente de admisión.

## Notas por lenguaje

Los [criterios comunes](../../RATING_CRITERIA.md) rigen todos los lenguajes: diez primeros O 15% superior; solo tiempo bajo 1024 KB. Con 1–10 rivales elegibles del compilador exacto se usa primera/segunda/tercera referencia prescrita, margen 15% y al menos un tick mostrado, sustituyendo puestos. Se excluyen tiempos ajenos menores de 0.015 s ANTES de seleccionar muestra; no se elevan al umbral. Se declara el recurso a compiladores antiguos. Los sencillos se conservan por claridad aunque no cumplan meta rápida.

C++ tiene 59 rivales actuales: ambos tiempo 1/60 con 192/104 KB pasan por tiempo. Go tiene dos exactos: segundo 9276682 de 0.015 s/964 KB da límite 0.031 s y 1108.60 KB cuando cuenta memoria; base 0.031 s/1116 KB falla memoria, compacto 0.015 s/804 KB solo necesita tiempo y pasa. Java tiene 58: compacto 7/59 con 368 KB pasa, base 34/59 en tiempo y 38/59 en memoria con 1720 KB falla. El comentario Java corregido necesita Accepted propio; no se transfiere evidencia antigua.

CPython tiene nueve rivales exactos: tercero 11089049 de 0.078 s/428 KB da max(0.08970,0.093)=0.093 s; base 0.093 s/412 KB y compacto 0.062 s/640 KB pasan solo tiempo. PyPy tiene diez: tercero 10749056 de 0.109 s/292 KB da 0.12535 s; alternativa0.140 s/212 KB falla tiempo y conserva asterisco pese a poca memoria. CPython cubre la familia, PyPy sigue señalado con precisión.

Rust no tiene rival actual, pero sí dos históricos Rust1.25 y 1.58x64. Puestos temporales ordinarios 2/3 y 3/3 pasan diez primeros, memoria 236/48 KB ignorada. Es una comparación antigua, no aprobación sin datos ni excepción 30%. Todos los IDs Accepted y pares de métricas se conservan. Las muestras se descargaron en distintas fechas, sin inventar una fecha única.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math.cpp](1864_math.cpp) | G++ 13.2 x64 | math | O(n) time; O(n) space | AC | 0.015 s | 192 KB | 11304246 |
| [1864_math.go](1864_math.go) | Go 1.14 x64 | math | O(n) time; O(n) space | AC | 0.031 s | 1116 KB | 11290890 |
| [1864_math.java](1864_math.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.125 s | 1720 KB | 11290894 |
| [1864_math.py](1864_math.py) | Python 3.12 x64 | math | O(n²) time; O(n+I) space | AC | 0.093 s | 412 KB | 11290893 |
| [1864_math.rs](1864_math.rs) | Rust 1.75 x64 | math | O(n) time; O(n+I) space | AC | 0.031 s | 236 KB | 11304247 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math_optimized.cpp](1864_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) time; O(1) space | AC | 0.015 s | 104 KB | 11307321 |
| [1864_math_optimized.java](1864_math_optimized.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.093 s | 364 KB | 11334001 |
| [1864_math_optimized.py](1864_math_optimized.py) \* | PyPy 3.10 x64 | math | O(n) time; O(n+I) space | AC | 0.14 s | 212 KB | 11325076 |
| [1864_math_optimized.rs](1864_math_optimized.rs) | Rust 1.75 x64 | math | O(n) time; O(1) space | AC | 0.046 s | 48 KB | 11325116 |
| [1864_math_parsing_implementation_optimized.py](1864_math_parsing_implementation_optimized.py) | Python 3.12 x64 | math, parsing, implementation | O(n) time; O(n+I) space | AC | 0.062 s | 640 KB | 11329018 |
| [1864_parsing_optimized.go](1864_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(n) space | AC | 0.015 s | 804 KB | 11329136 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.
