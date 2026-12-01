# 2141. Suma alterna máxima de un segmento

[Timus 2141](https://acm.timus.ru/problem.aspx?space=1&num=2141) · dificultad 251 · dp

Problema original de Alexander Lozhkin, del Concurso por Equipos de Programación de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Elegir un segmento contiguo de una sucesión, posiblemente vacío, y
sumarlo con signos alternos: el primer elemento elegido con más, el
segundo con menos y así sucesivamente. Hallar el mayor valor posible.
Los límites son 1 segundo y 256 MB.

## Entrada

La primera línea contiene n, 1 ≤ n ≤ 10⁵. La segunda tiene exactamente n enteros a₁ … aₙ, −10⁵ ≤ aᵢ ≤ 10⁵. El segmento elegido empieza siempre con signo positivo, sin depender del índice original.

## Salida

La mayor suma alterna (0 para el segmento vacío).

## Evaluación

La evaluación local exacta compara las cadenas COMPLETAS real y esperada después de rstrip(). Solo ignora el espacio en blanco al final de toda la salida. Espacios iniciales o internos, otro número, signo positivo, ceros decimales iniciales o notación fraccionaria siguen siendo significativos. Imprimir un entero entre 0 y 10¹⁰; sin tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
1 3 5
```

Salida:

```
5
```

### Ejemplo 2

Entrada:

```
3
4 -5 6
```

Salida:

```
15
```

### Ejemplo 3

Entrada:

```
2
-3 -5
```

Salida:

```
2
```

## Solución

Se recorre la sucesión guardando dos valores para los segmentos que
terminan en el elemento actual: P, la mejor suma cuando este elemento
lleva más, y M, cuando lleva menos. Un elemento con más empieza un
segmento nuevo o va tras uno con menos, y un elemento con menos siempre
va tras uno con más:

- P = a + max(0, M anterior),
- M = P anterior − a.

El primer elemento solo puede llevar más, así que se empieza con P = a₁,
y M se pone a 0, lo que en el paso siguiente solo significa "empezar de
nuevo". La respuesta es el mayor P o M visto, o 0. Las sumas llegan a
10¹⁰, así que hacen falta enteros de 64 bits. El recorrido cuesta O(n).

En el ejemplo propio 2 se toman los tres valores:4 − (−5) + 6 = 15. En el 3, ambos negativos dan−3 − (−5) = 2; en el 1 conviene solo 5.

Las transiciones cubren ambos signos finales: el positivo inicia un segmento unitario o prolonga un negativo, y el negativo prolonga el positivo ANTERIOR. Guardar el estado viejo antes de sobrescribirlo. M=0 inicial es un centinela para reiniciar, no un segmento no vacío con signo final negativo. El máximo con 0 permite la respuesta vacía. El valor absoluto no supera n·10⁵ ≤ 10¹⁰: acumuladores nativos de 64 bits y enteros Python exactos. Java StreamTokenizer convierte exactamente cada token de magnitud hasta 10⁵ antes de operar con long.

I es el número de bytes de entrada. Los ocho programas completos cuestan O(I+n), equivalente a O(n) con los tokens de longitud acotada del problema; las tablas usan el mismo n. La DP sola usa O(1) palabras. C++/Go básicos y optimizados y Java leen con búferes acotados (C++/Go optimizados:4096 bytes), O(1) espacio auxiliar bajo los límites legales. Python básico retiene tokens, enteros y cortes: pico O(I+n) bytes/palabras en este dominio de anchura fija. Rust retiene toda la String de entrada:O(I) bytes; su iterador no recopila un vector.

Python optimizado lee bloques B=65536 bytes y conserva el fragmento pendiente de longitud W≤7 para un token con signo. Bloque, concatenación, tokens split e iterador vivo ocupan O(B+W), no O(n), más O(1) palabras de DP. Un token puede cortarse incluso después del menos. Se cuentan asignaciones temporales de entrada; se preservan comentarios y las cinco versiones sencillas.

## Soluciones optimizadas

Se mantiene la DP de dos estados para segmentos de signos alternos, incluyendo la respuesta vacía. El nuevo estado negativo usa el positivo anterior, que debe guardarse antes de sobrescribir. Comparaciones directas evitan llamadas repetidas. La lectura acotada de tokens con signo reemplaza listas completas y cortes, conservando correctamente tokens divididos entre bloques. Las sumas nativas usan 64 bits.

- `2141_dp_optimized.cpp`: 0.031 s / 84 KB; base `2141_dp.cpp`: 0.078 s / 140 KB; cambio respecto a la base: tiempo -60.3%, memoria -40.0%.
- `2141_dp_optimized.go`: 0.031 s / 924 KB; base `2141_dp.go`: 0.078 s / 1916 KB; cambio respecto a la base: tiempo -60.3%, memoria -51.8%.
- `2141_dp_optimized.py`: 0.156 s / 1392 KB; base `2141_dp.py`: 0.156 s / 12300 KB; cambio respecto a la base: tiempo -0.0%, memoria -88.7%.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md) usan top 10 O top 15% para todas las familias, empates compartidos y porcentajes redondeados arriba. Con 1–10 envíos ajenos del compilador EXACTO, referencia 1/2/3 con 15% y al menos un tick mostrado SUSTITUYE los puestos. Memoria NUESTRA menor de 1024 KB omite memoria; de lo contrario se exigen AMBAS métricas. Excluir nuestro autor y tiempos ajenos menores de 0.015 s ANTES de elegir cohorte; aplicar suelo solo a nuestros tiempos menores. La instantánea de noviembre es histórica, sin regla aparte de primer puesto o mejora porcentual. No tener rivales no demuestra admisión.

C++ tiene tiempo básico 58/106 y optimizado 6/106; ambos menores de 1024 KB, solo califica el tiempo optimizado. Python cuenta 30 rivales actuales: básico 9/31 tiempo y 13/31 memoria no cumple ambas; optimizado 9/31 y 1/31 cumple top 10 en AMBAS, y 1392 KB sigue exigiendo memoria. Las sencillas se conservan para enseñar. Las mediciones pareadas permanecen; un solo tick no demuestra aceleración algorítmica.

Go tiene TRES rivales exactos 1.14:TERCERO#10538058,0.093 s/6092 KB, límites 0.109 s/7005.80 KB. Básico 0.078 s/1916 KB cumple AMBAS, optimizado 0.031 s/924 KB solo tiempo. Java básico 488 KB usa tiempo 1/20. Rust tiene UN rival exacto 1.75,#11240637,0.031 s/3756 KB; límites 0.046 s/4319.40 KB admiten nuestro 0.031 s/2136 KB en AMBAS. Las bases Go,Java,Rust ya cubren sus conjuntos rápidos sin duplicados. Los ocho fuentes Accepted y pares de mediciones no cambian; tampoco las marcas.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2141_dp.cpp](2141_dp.cpp) | G++ 13.2 x64 | dp | O(I+n) | AC | 0.078 s | 140 KB | 11294922 |
| [2141_dp.go](2141_dp.go) | Go 1.14 x64 | dp | O(I+n) | AC | 0.078 s | 1916 KB | 11294923 |
| [2141_dp.java](2141_dp.java) | Java 1.8 | dp | O(I+n) | AC | 0.109 s | 488 KB | 11309242 |
| [2141_dp.py](2141_dp.py) | Python 3.12 x64 | dp | O(I+n) | AC | 0.156 s | 12300 KB | 11309243 |
| [2141_dp.rs](2141_dp.rs) | Rust 1.75 x64 | dp | O(I+n) | AC | 0.031 s | 2136 KB | 11309244 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2141_dp_optimized.cpp](2141_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+n) | AC | 0.031 s | 84 KB | 11308803 |
| [2141_dp_optimized.go](2141_dp_optimized.go) | Go 1.14 x64 | dp | O(I+n) | AC | 0.031 s | 924 KB | 11308805 |
| [2141_dp_optimized.py](2141_dp_optimized.py) | Python 3.12 x64 | dp | O(I+n) | AC | 0.156 s | 1392 KB | 11308802 |
