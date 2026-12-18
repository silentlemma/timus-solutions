# 2138. Invertir el orden de bytes de un número de 32 bits

[Timus 2138](https://acm.timus.ru/problem.aspx?space=1&num=2138) · dificultad 111 · math

Problema original de Aidar Islamov, del Concurso de Programación por Equipos de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un número de hasta 2³² − 1 se envía como cuatro cifras en base 256. Los
ordenadores "buenos" leen las cifras desde la más significativa y los
"malos" desde la menos significativa. Un ordenador de un tipo recibió un
número de uno del otro tipo y lo leyó como v. Imprimir el número que se
envió en realidad. Los límites son 0.5 segundos y 256 MB.

## Entrada

Primera línea exactamente GOOD o BAD,tipo del EMISOR. Segunda línea entero recibido v,0≤v≤4294967295. Tipos del emisor/receptor opuestos. Las cuatro cifras base 256 incluyen bytes cero iniciales;se introduce texto decimal,no cuatro bytes separados.

## Salida

El número enviado.

## Evaluación

Comparación local exacta:run_tests.same compara textos COMPLETOS tras rstrip(). Solo blanco al final de toda salida se ignora. Espacios iniciales/interiores,números extra,signo más,ceros decimales iniciales y notación fraccionaria importan. Un entero decimal no negativo 0..4294967295,sin tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
GOOD
16909060
```

Salida:

```
67305985
```

### Ejemplo 2

Entrada:

```
BAD
2147483649
```

Salida:

```
16777344
```

## Solución

Sea quien sea el emisor, el receptor lee las mismas cuatro cifras en el
orden opuesto. Así que la respuesta es v con sus cuatro cifras en base
256 invertidas, y el tipo del emisor no importa. Se toman las cifras de v
desde la más baja con % 256 y / 256 y se construye el resultado desde
arriba, o se usa un intercambio de bytes.

Siempre invertir CUATRO bytes. Ejemplo propio 1:16909060 con[1,2,3,4]da[4,3,2,1]y 67305985. Segundo:[128,0,0,1]da[1,0,0,128]y 16777344;entrada sobre 32 bits con signo es válida. Invertir dos veces restaura,por eso funciona igual para ambos emisores.

Aritmética cuatro pasos/O(1)palabras acotadas. Con I bytes,tiempo total O(I+1)como tablas;formato habitual de dos líneas máximo 16 bytes,O(1). Entrada aparte:Rust/Python bitmask asignan O(I),Python básico líneas temporales O(W)pico,Wbytes de línea máxima. Con campos acotados todo normalmente O(1);C++/Go/Java usan entrada acotada habitual.

## Soluciones optimizadas

Java optimizado sustituye Scanner por un bucle de dígitos en System.in. GOOD/BAD no contienen dígitos y la entrada válida solo tiene un campo numérico, por lo que acumular todos los dígitos es correcto aquí. Ambas Java mantienen cuatro pasos de inversión en base 256 y System.out.println. Python extrae bytes con máscaras y desplazamientos. Ambas Rust leen el String completo y usan swap_bytes; la optimizada sustituye str::parse por acumulación decimal explícita. Su rama con signo no interviene. Se conservan las bases.

En los Accepted emparejados, Python registra el mismo tiempo y menor memoria, aunque sigue guardando toda la entrada. Rust registra menor tiempo y menor memoria a cambio de un analizador explícito más largo que la conversión numérica de biblioteca; también conserva toda la entrada. La diferencia de un tick es una observación, no una prueba de aceleración estable o asintótica.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md):top 10 Otop 15% ordinario,empates comparten puesto,porcentaje arriba.1–10 rivales EXACTOS SUSTITUYEN puestos por referencia 1/2/3,15% y mínimo tic. Memoria NUESTRA<1024 KBexime memoria,si no AMBAS. Excluir autor/externos<0.015 s ANTES de cohorte;elevar solo propios menores.

Java básico cumple tiempo pero no memoria, por lo que falla el criterio combinado. Java optimizado queda bajo el umbral de memoria, cumple solo con tiempo y cubre Java. Los cinco lenguajes tienen Accepted admisibles del código exacto; se conservan las bases. Las mediciones se registran solo en tablas.

C++unsigned/Rust u 32 contienen cuatro bytes;Go uint64/Java long evitan salida 32 bits con signo.Tras kpasos valor<256^k,sin overflow unsigned C++hasta k=4.Python enteros exactos,base to_bytes(4)/from_bytes,otra cuatro máscaras/desplazamientos.No omitir ceros de bytes iniciales.Comentarios,bases,IDs Accepted y pares tiempo/memoria conservados.

## Soluciones

### Sencillas

| Solución | Lenguaje | Método | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2138_math.cpp](2138_math.cpp) | G++ 13.2 x64 | math | O(I+1) | AC | 0.015 s | 132 KB | 11304054 |
| [2138_math.go](2138_math.go) | Go 1.14 x64 | math | O(I+1) | AC | 0.031 s | 1068 KB | 11294918 |
| [2138_math.java](2138_math.java) | Java 1.8 | math | O(I+1) | AC | 0.109 s | 1580 KB | 11304060 |
| [2138_math.py](2138_math.py) | Python 3.12 x64 | math | O(I+1) | AC | 0.078 s | 424 KB | 11294919 |
| [2138_math.rs](2138_math.rs) | Rust 1.75 x64 | math | O(I+1) | AC | 0.031 s | 236 KB | 11294921 |

### Optimizadas

| Solución | Lenguaje | Método | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2138_math_optimized.java](2138_math_optimized.java) | Java 1.8 | math | O(I+1) | AC | 0.109 s | 344 KB | 11304333 |
| [2138_bitmask_optimized.py](2138_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(I+1) | AC | 0.078 s | 348 KB | 11324232 |
| [2138_math_optimized.rs](2138_math_optimized.rs) | Rust 1.75 x64 | math | O(I+1) | AC | 0.015 s | 224 KB | 11328633 |
