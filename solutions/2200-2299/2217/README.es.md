# 2217. Llegar a un palíndromo ordenando subcadenas de una cadena binaria

[Timus 2217](https://acm.timus.ru/problem.aspx?space=1&num=2217) · dificultad 549 · prefix_sums

Problema original de Timofey Imaev, de la clasificatoria del Campeonato Regional de los Urales ICPC 2025.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

En una cadena binaria S de longitud N se puede ordenar en orden no
decreciente cualquier subcadena, tantas veces como se quiera. ¿Puede
convertirse en palíndromo? Los límites son 1 segundo y 256 MB.

## Entrada

Dos líneas:enteroN,1≤N≤100000,y S de exactamenteN caracteres0o1. Operación escoge subcadena continua NO VACÍA1≤l≤r≤N y ordena no decreciente. Cualquier número de operaciones,INCLUIDAS CERO. N=1 y cadenas ya palíndromas danYES.

## Salida

YES o NO.

## Evaluación

Manifiesto exact:run_tests.py compara cadenas completas tras rstrip() en ambas. Solo blancos finales ignorados. Imprimir exactamenteYES oNO en mayúsculas;no se normalizan blancos iniciales,otras mayúsculas/minúsculas ni tokens extra.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
110000
```

Salida:

```
YES
```

### Ejemplo 2

Entrada:

```
5
10101
```

Salida:

```
YES
```

### Ejemplo 3

Entrada:

```
4
0011
```

Salida:

```
NO
```

## Solución

Ordenar una subcadena solo mueve ceros a la izquierda, y se puede hacer
con un intercambio adyacente "10" → "01" cada vez. Así una cadena T con
las mismas cuentas es alcanzable exactamente cuando cada prefijo de T
tiene al menos tantos ceros como el mismo prefijo de S.

Un palíndromo tiene tantos ceros en sus primeros k caracteres como en
los últimos k. Para un palíndromo alcanzable P, los primeros k
caracteres de P tienen al menos tantos ceros como los de S, y los
últimos k como mucho tantos como los de S, porque los ceros solo salen
del final. Así para todo k hasta N / 2:

ceros en los últimos k caracteres de S ≥ ceros en los primeros k.

Además, con N par los ceros se emparejan, así que su número debe ser
par; con N impar el carácter central se encarga de la paridad. Estas dos
condiciones también bastan. Sean Z el total de ceros, m = floor(N / 2),
h = floor(Z / 2), y A(k), B(k) las cuentas de ceros en los primeros y
últimos k caracteres de S. Las condiciones implican A(k) ≤ h para
k ≤ m y B(m) ≥ h. Elegimos la primera mitad de P con
Q(k) = min(B(k), h) ceros en cada prefijo de longitud k. Esta cuenta
empieza en cero, aumenta como máximo uno por carácter y termina en h.
Reflejamos esta mitad y, si N es impar, usamos un cero en el centro
exactamente cuando Z es impar. Como A(k) ≤ Q(k) ≤ B(k), ambas mitades
cumplen las restricciones de alcanzabilidad y este palíndromo es alcanzable.

Un recorrido desde ambos extremos guarda la diferencia acumulada de las
dos cuentas de ceros y responde NO cuando se vuelve negativa.

Trampa (test 12): el emparejamiento por sí solo no garantiza que un
objetivo sea alcanzable. Para S = "1001", la respuesta es YES porque
S ya es un palíndromo, pero "0110", con los ceros lo más a la izquierda
que permite el emparejamiento, es inalcanzable: sus tres primeros
caracteres contienen menos ceros que los tres primeros de S.

I bytes entrada,tiempo completoO(I+N). Conteo/paridad y recorrido de extremos usanO(1)contadores adicionales,pero todos conservan entradaN caracteres,no espacio totalO(1). C++ string;Go bufio.Reader/fmt.Fscan guarda string;Java BufferedReader/InputStreamReader lee DOS líneas/String y cuenta ceros antes. Rust conserva String de toda entrada y toma bytes prestados;Python conserva read().split() completo/tokenbytes. C++/Go/Java O(N)+lectores acotados,Python/Rust O(I+N)incluidos espacios arbitrarios. No arreglos de todos los prefijos ni simulación de ordenaciones. Conteos≤100000/balance absoluto≤50000,caben32bits con signo.

Ejemplos propios:110000 ordenando sufijo posiciones2…6 llega100001,YES;10101 ya palíndromo,cero operacionesYES;0011 tiene cuentas pares,pero ceros no pueden moverse a derecha y ambos palíndromos con dos ceros0110/1001 requieren eso,NO. Prueba alcance separado de paridad.

## Notas por lenguaje

Cinco Accepted intactos cubren versiones sencillas y rápidas,sin duplicadosoptimized. Vinculación es archivoAccepted ya verificado,no nuevo recibo exacto inventado. ParesID/compilador/tiempo/memoria intactos.

[Criterios comunes](../../RATING_CRITERIA.md)definen TANTO admisión COMO objetivo. Ordinario top10 O top15%,empates/porcentaje arriba;1–10 rivales compiladorEXACTO sustituyen puestos por primera/segunda/tercera referencia,15% y mínimo un tick mostrado. Nuestra memoria<1024KB omitida,si no AMBAS. Excluir autor propio/tiempos ajenos<0.015s antes de cohorte;suelo solo nuestros menores. Sin primer puesto independiente,objetivo por lenguaje,ganancia30% ni admisión sin rivales.

C++436KB soloTIEMPO1/45. Go UN exacto1.14,#11235386 límites0.109s/2249.40KB,nuestro0.031s/1552KB AMBAS. Java TRES exactos1.8,TERCERO#11172752 límite0.14375s,nuestro0.109s/996KB soloTIEMPO. Python CINCO exactosCPython3.12(más4PyPyactuales),TERCERO#11277619 límite0.109s,nuestro0.093s/388KB soloTIEMPO. Rust DOS exactos1.75,SEGUNDO#11163214 límite0.046s,nuestro0.031s/244KB soloTIEMPO. Por ello se elimina estrellaRust y nota obsoleta en cuatroREADME. Comparación del caché,no clasificación en vivo.

## Soluciones

Los cinco archivos existentes cubren ambos papeles según criterios comunes;observacionesAccepted históricas preservadas.

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2217_prefix_sums.cpp](2217_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(I+N) | AC | 0.015 s | 436 KB | 11295832 |
| [2217_prefix_sums.go](2217_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(I+N) | AC | 0.031 s | 1552 KB | 11295835 |
| [2217_prefix_sums.java](2217_prefix_sums.java) | Java 1.8 | prefix_sums | O(I+N) | AC | 0.109 s | 996 KB | 11295838 |
| [2217_prefix_sums.py](2217_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(I+N) | AC | 0.093 s | 388 KB | 11295836 |
| [2217_prefix_sums.rs](2217_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(I+N) | AC | 0.031 s | 244 KB | 11295841 |
