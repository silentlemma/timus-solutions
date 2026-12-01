# 1885. Comodidad de los pasajeros

[Timus 1885](https://acm.timus.ru/problem.aspx?space=1&num=1885) · dificultad 186 · math

Problema original de Denis Dublennykh, de la subregión oriental del NEERC 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un avión debe subir a h metros en los primeros t segundos y luego
mantener esa altura. Sube como mucho v metros por segundo y no puede
bajar antes de llegar a h. A los pasajeros se les tapan los oídos
exactamente mientras el avión sube a más de x metros por segundo. Hay
que hallar el menor y el mayor tiempo posible con los oídos tapados.

Tiempo:1 segundo. Memoria:64 MB. La velocidad cambia instantáneamente. Antes de h la velocidad vertical es no negativa; puede alcanzar h antes y seguir nivelado. El umbral es estricto: exactamente x no tapa los oídos.

## Entrada

Una línea con cuatro enteros h,t,v,x:5000≤h≤12000,50≤t≤1200,1≤x<v≤100,h≤t·v. Altura en metros, tiempo en segundos, velocidades verticales en metros por segundo.

## Salida

El menor y el mayor tiempo, cada uno con error absoluto o relativo de como mucho 10⁻⁶.

## Evaluación

El manifiesto usa float:1 e-6. El ejecutor exige igual número de tokens, valores finitos y abs(actual−expected)≤10⁻⁶·max(1,abs(expected)) por token. Se requieren dos respuestas mínimo/máximo; no se comprueba ancho de formato. La validación independiente usa vértices racionales exactos de una región lineal de dos variables, no la respuesta flotante C++, y exige error absoluto≤10⁻⁶. CPython y el PyPy indicado se verifican aparte.

## Ejemplos

### Ejemplo 1

Entrada:

```
7500 300 60 15
```

Salida:

```
66.666667 300.000000
```

## Solución

Sean B la duración de velocidades estrictamente superiores a x y Z la altura ganada en ellas. El tiempo restante gana como mucho x metros por segundo, así que h≤v·B+x·(t−B) y B≥max(0,h−t·x)/(v−x). Si h≤t·x, ascender a h/t≤x da cero. Si no, B segundos a v y t−B a x alcanzan el límite; los cambios instantáneos hacen legal el horario.

Por arriba B≤t y x·B<h si B>0, pues la velocidad rápida es estrictamente mayor. El extremo numérico pedido es min(t,h/x). Si h/t>x, todo t a h/t alcanza t. Si h≤t·x es solo supremo: subir a x+ε≤v durante h/(x+ε) y después nivelarse. Al tender ε a cero positivo se aproxima h/x (también cuando h/x=t) sin alcanzarlo. La distinción estricta no cambia el extremo numérico solicitado.

En nuestro ejemplo h−t·x=3000 y v−x=45, mínimo 200/3 segundos redondeado a 66.666667. h/t=25 supera 15 y es menor que 60, de modo que el máximo 300 se alcanza. Velocidad exactamente 15 no contaría.

Un oráculo independiente enumera intersecciones de 0≤B≤t,x·B≤Z≤v·B,0≤h−Z≤x·(t−B) y toma mínimos/máximos B de vértices factibles con fracciones exactas. Igualdad con x en el grupo rápido es un cierre para el supremo, no afirma oídos tapados a x. Los vértices generan horarios de dos velocidades o familias límite. Se cubren h=t·v,h=t·x, un metro a cada lado, denominadores 1..99 y todo el rango legal de pares de velocidad.

La aritmética usa un número constante de operaciones acotadas. Con I bytes, leer tarda O(I), incluido en tablas. Ambos Python conservan la línea completa: O(I) espacio; Rust básico conserva String y cuatro doubles: O(I). Scanner Java y lectores C++/Go tienen cota conservadora O(I) de tokens. Java compacto 1024 bytes de entrada/64 salida y estado fijo C-I/O Rust usan O(1) auxiliar. Con entrada canónica acotada los ocho son O(1) tiempo/espacio.

## Soluciones optimizadas

Java usa numeradores/denominadores exactos y división larga para 12 decimales directos. Error absoluto de truncado<10⁻¹². Denominadores 1..99(o 1 al limitar a t), resto×10≤980. Cada respuesta≤t≤1200 usa como mucho 4 dígitos enteros; dos salidas con puntos/separadores≤36 bytes caben en 64. El lector 1024 bytes escanea entrada. Sin double,Locale.US ni formato general.

Accepted #11327530:0.078 s/336 KB. El auditor verifica el fuente descargado tras normalizar finales de línea; no se afirma identidad de bytes descargados antes de normalizar. El fuente actual no cambió. Base #11291097:0.109 s/1788 KB; antiguo optimizado #11324784:0.125 s/976 KB es par histórico aparte. Java actual cumple meta común, correctamente sin estrella.

Rust compacto lee cuatro doubles con scanf C comprobado/static %lf, luego printf estático de seis decimales. Punteros `f64` vivos y argumentos promovidos coinciden con declaraciones; no hay formato variable. `no_main` retorna por runtime C. Evita String/vector/formato Rust de la base, no las fórmulas. Ambos 0.046 s, base 248 KB y compacto 104 KB: representación de memoria/ejecución, no aceleración medida.

Python compacto PyPy usa numeradores enteros y S=10⁶, redondeando divisiones no negativas mediante floor((a·S+floor(b/2))/b) a 6 cifras. Error≤0.5·10⁻⁶, recortar máximo a t no lo aumenta; h−t·x se limita a cero. h≤12000 acota intermedios escalados por 12000000049, bajo 64 bits con signo; t·S≤1200000000. Imprime enteros y fracciones rellenadas sin formato porcentual general ni resultado concatenado. #11309564:0.109 s/272 KB en PyPy 3.10; base #11291095:0.078 s/392 KB en CPython 3.12. Memoria menor, tiempo registrado mayor, se guardan ambas.

En flotantes, enteros de entrada, t·x≤118800, resta y denominador positivo≤99 son exactos en `binary64`. El mínimo y los cocientes mostrados sin recorte son≤1200; error de división≤2⁻⁴³segundos. h/x intermedio puede alcanzar 12000, pero por encima de t se elige el entero exacto t. La distancia racional no nula a t es al menos 1/99, muy superior al error flotante, sin rama incorrecta de recorte. Imprimir 6 decimales añade≤0.5·10⁻⁶, total<10⁻⁶. Tiempo local no sustituye métricas del juez.

## Notas por lenguaje

Los ocho fuentes preservan mínimo/supremo. Java básico usa Scanner.nextInt y double; Go escanea `float64`, por lo que ceros iniciales no activan el camino entero de base automática. Python usa numeradores enteros antes de dividir, Rust básico analiza cuatro `f64` del String completo. Bases C++/Go/Python/Rust ya cumplen, sin copias optimizadas idénticas; Java básica queda didáctica.

La [política común](../../RATING_CRITERIA.md) usa solo tiempo estrictamente bajo 1024 KB, ambas métricas en otro caso; excluye rivales inferiores a 0.015 s, aplica referencia exacta escasa con mínimo un tick mostrado e identifica fallback antiguo. Sin primer lugar separado ni admisión por mejora 30%de base.

C++:106 rivales actuales tras excluir 159 sub 0.015 s, tiempo 1/107 a 132 KB pasa. Go: único exacto #10212910 a 0.015 s/960 KB, límites 0.031 s/1104 KB; nuestros 0.015 s/1088 KB cumplen ambos. Java 40 rivales: compacto tiempo 2/41 a 336 KB pasa, memoria 1/41 no requerida; base 1788 KB con tiempo 13/41 y memoria 27/41 falla, se conserva didáctica. La afirmación solo china 28/41,14/41 sin vínculo de envío se elimina como obsoleta, sin adjudicarla a un histórico sin pruebas.

Python 16 CPython y 12 PyPy exactos entre 28 rivales actuales familiares. Base CPython tiempo 3/29 a 392 KB pasa; compacto PyPy 17/29 supera top 10 y techo 15%=5, conserva estrella pese a memoria 1/29. Rust no tiene actuales: fallback explícito a dos antiguos Rust 1.45 x64 y 1.58 x64; ambos tiempo 3/3 bajo 1024 KB cumplen top 10 ordinario. Es fallback numérico, no ranking desconocido ni mejora relativa. Caché y pares de cada Accepted no se mezclan.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1885_math.cpp](1885_math.cpp) | G++ 13.2 x64 | math | O(I) including input; O(I) space | AC | 0.015 s | 132 KB | 11308434 |
| [1885_math.go](1885_math.go) | Go 1.14 x64 | math | O(I) including input; O(I) space | AC | 0.015 s | 1088 KB | 11291093 |
| [1885_math.java](1885_math.java) | Java 1.8 | math | O(I) including input; O(I) space | AC | 0.109 s | 1788 KB | 11291097 |
| [1885_math.py](1885_math.py) | Python 3.12 x64 | math | O(I) including input; O(I) space | AC | 0.078 s | 392 KB | 11291095 |
| [1885_math.rs](1885_math.rs) | Rust 1.75 x64 | math | O(I) including input; O(I) space | AC | 0.046 s | 248 KB | 11308435 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1885_math_optimized.py](1885_math_optimized.py) \* | PyPy 3.10 x64 | math | O(I) including input; O(I) space | AC | 0.109 s | 272 KB | 11309564 |
| [1885_math_optimized.java](1885_math_optimized.java) | Java 1.8 | math | O(I) including input; O(1) space | AC | 0.078 s | 336 KB | 11327530 |
| [1885_math_optimized.rs](1885_math_optimized.rs) | Rust 1.75 x64 | math | O(I) including input; O(1) space | AC | 0.046 s | 104 KB | 11325115 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.
