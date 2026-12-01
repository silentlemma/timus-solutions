# 2098. Pagar en efectivo o pagar más por el seguro

[Timus 2098](https://acm.timus.ru/problem.aspx?space=1&num=2098) · dificultad 325 · math

Problema original de Denis Dublennykh, del Concurso Individual Abierto de la UrFU 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Tras un pequeño accidente un conductor puede pagar b rublos en efectivo,
o declararlo y dejar que pague el seguro. El seguro cuesta c ahora y
sube d cada año, así que los próximos k años cuestan c + d, c + 2d, …,
c + kd; tras un accidente declarado esos k pagos son un p por ciento
más caros. Decir qué opción es más barata (Insurance en caso de empate)
y por cuánto. Los límites son 1 segundo y 64 MB.

## Entrada

Los cinco valores son enteros. Línea 1:b,1≤b≤100000. Línea 2:c d,1≤c,d≤10000. Línea 3:k p,1≤k,p≤100. El primer pago aumentado es el PRÓXIMO año,c+d, no el c actual.

## Salida

Primera línea:`Cash` solo si pagar directamente es estrictamente más barato; si no,`Insurance`, incluidos empates. Segunda: ahorro no negativo en rublos. El juez original permite error absoluto O relativo≤10^-6; todos los programas del repositorio imprimen la cantidad exacta con dos decimales.

## Evaluación

Localmente exact usa run_tests.same: compara cadenas COMPLETAS real/esperada tras rstrip(), sin tolerancia flotante ni tokens enteros. Solo ignora blanco al final completo; importan mayúsculas, salto etiqueta/importe, blanco inicial, puntuación y dos decimales canónicos. Es más estricto que la tolerancia original; centésimas enteras representan exactamente todo ahorro.

## Ejemplos

### Ejemplo 1

Entrada:

```
160
275 25
3 17
```

Salida:

```
Cash
5.75
```

### Ejemplo 2

Entrada:

```
800
420 30
4 35
```

Salida:

```
Insurance
107.00
```

## Solución

Las dos opciones pagan el seguro normal S = k·c + d·k(k + 1)/2 de los
próximos k años. El efectivo añade b y la declaración añade S·p/100.
Comparar 100·b con S·p mantiene todo en enteros (a lo sumo unos 5·10⁹),
y su diferencia absoluta dividida entre 100 es el ahorro, impreso de forma exacta
con dos decimales.

Ejemplo propio 1: pagos 300,325,350 suman 975; declarar añade 165.75 y efectivo 160: Cash ahorra 5.75. Ejemplo 2:450,480,510,540 suman 1980; recargo 693 frente a 800 efectivo: Insurance ahorra 107.00. Se cancelan primas comunes, no recargos.

I son bytes de entrada y T la línea/token más largo. Aritmética de cinco enteros:O(1) tiempo/estado bajo los límites, lectura realO(I). C++/Go sencillo, Java FastInput.nextLong realmente usado y Rust optimizado conservan búferes acotados,O(1). Scanner Java sencillo tiene cota conservadoraO(I), constante con entrada corta común. Python lee/divide tres líneas,O(T) máximo. Rust sencillo read_to_string y Go optimizado ioutil.ReadAll guardan TODA entrada,O(I), aunque estado numérico sea constante. Entrada canónica máxima 27 bytes LF o 30 CRLF. Rust rellena búfer 64 incluso con blanco adicional; respuesta 32 bytes usa como máximo 19 en el dominio válido. S≤51500000,S*p≤5150000000; producto Rust rate*years*(2*cost+increase*(years+1)) ANTES de dividir≤10300000000:64 bits necesarios y suficientes.100*b≤10000000.

## Soluciones optimizadas

`2098_math_optimized.java` conserva aritmética 64 bits y formato, incluido String.format para fracción. Este programa llama solo nextLong directo cinco veces con búfer recargable 1024 bytes; helpers token/UTF-8/lookahead no usados no reservan entrada completa. Ocho fuentes Accepted, bases y comentarios sustanciales intactos.

Frente a `2098_math.java`: tiempo 0.125 s → 0.093 s; memoria 1 716 KB → 904 KB.

Rust compara 100b con el recargo entero p·k·(2c+d(k+1))/2. La diferencia absoluta ya representa el ahorro en centésimas y se imprime como parte entera y dos cifras decimales. Un empate elige Insurance. Los cálculos usan enteros de 64 bits y no necesitan formatear números en coma flotante. Los búferes fijos de bytes guardan la entrada y la respuesta completa. Rust lee y escribe mediante la biblioteca de ejecución de C.

Se conservan bases Accepted SIN copias idénticas. C++ y Python califican; Go base pasa comparación escasa exacta, no una afirmación genérica de rango ordinario. Java sencillo NO califica:0.125 s/1716 KB, tiempo 27/32/memoria 22/32; Java rápido distinto 0.093 s/904 KB pasa solo tiempo 3/32. Rust sencillo tiene rango numérico desconocido; el optimizado revisado por separado cubre por aprobación cualitativa. Las bases requieren corrección, no admisión de velocidad.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2098_math_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328655 (Go 1.14 x64): **0.015 s / 928 KB**. Comparación archivada: `2098_math.go` (Go 1.14 x64) — 0.031 s / 1080 KB (#11294672).

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% ordinario;1–10 rivales EXACTOS sustituyen por referencia 1/2/3, margen 15% y al menos un tic temporal. Excluir nuestro autor y rivales<0.015 s ANTES de elegir cohorte; elevar solo nuestros tiempos menores. Nuestra memoria<1024 KB: solo tiempo; si no, ambas. Sin primer puesto separado, mejora 30%, corteID ni límite de filas de memoria. C++tiempo 1/36 pasa. Go tiene 2 EXACTOS: SEGUNDO#9141456 a 0.015 s/1016 KB, límites 0.031 s/1168.40 KB; base 0.031 s/1080 KB pasa AMBAS, rápida 0.015 s/928 KB solo tiempo. CPython tiene 8 EXACTOS: TERCERO#11124201 a 0.078 s/752 KB, límite 0.093 s; nuestro 0.078 s/424 KB pasa solo tiempo pese a memoria 10/16 en grupo actual amplio. Java rápido tiempo 3/32 pasa:904 KB exime memoria 9/32. Rust sigue sin rivales ni ampliando versiones: rango DESCONOCIDO; aprobación algorítmica individual distinta de éxito/fallo medido. Conserva su marcador optimizado como desconocido, no fallo numérico. Métricas emparejadas ligadas a cada Accepted; un tic o menos memoria no prueba rapidez repetible.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2098_math.cpp](2098_math.cpp) | G++ 13.2 x64 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.015 s | 136 KB | 11294670 |
| [2098_math.go](2098_math.go) | Go 1.14 x64 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.031 s | 1080 KB | 11294672 |
| [2098_math.java](2098_math.java) | Java 1.8 | math | O(I) input + O(1) arithmetic; O(I) space | AC | 0.125 s | 1716 KB | 11325556 |
| [2098_math.py](2098_math.py) | Python 3.12 x64 | math | O(I) input + O(1) arithmetic; O(T) space | AC | 0.078 s | 424 KB | 11294673 |
| [2098_math.rs](2098_math.rs) | Rust 1.75 x64 | math | O(I) input + O(1) arithmetic; O(I) space | AC | 0.046 s | 228 KB | 11294676 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2098_math_optimized.rs](2098_math_optimized.rs) \* | Rust 1.75 x64 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.015 s | 60 KB | 11311232 |
| [2098_math_optimized.java](2098_math_optimized.java) | Java 1.8 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.093 s | 904 KB | 11324795 |
| [2098_math_optimized.go](2098_math_optimized.go) | Go 1.14 x64 | math | O(I) input + O(1) arithmetic; O(I) space | AC | 0.015 s | 928 KB | 11328655 |

\* Rust tiene rango numérico desconocido al no haber rivales. Aprobación algorítmica individual separada; conserva el marcador sin afirmar fallo medido.
