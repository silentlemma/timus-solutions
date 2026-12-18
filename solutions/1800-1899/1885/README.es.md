# 1885. Tiempo por encima de un umbral de ascenso

[Timus 1885](https://acm.timus.ru/problem.aspx?space=1&num=1885) · dificultad 186 · math

Problema original de Denis Dublennykh, de la subregión oriental del NEERC 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un avión parte de altura cero y debe alcanzar h metros en t segundos como máximo. Su velocidad vertical puede cambiar al instante entre 0 y v metros por segundo. Al alcanzar h mantiene la altura. Halla las cotas inferior y superior del tiempo total de ascenso a más de x metros por segundo. Una velocidad igual a x no cuenta. Los límites son 1 s y 64 MB.

## Entrada

Una línea con cuatro enteros h,t,v,x:5000≤h≤12000,50≤t≤1200,1≤x<v≤100,h≤t·v. Altura en metros, tiempo en segundos, velocidades verticales en metros por segundo.

## Salida

Imprime el mínimo y el extremo superior en segundos. Cuando h ≤ tx, el segundo valor es un supremo que no se alcanza. Se admite un error absoluto o relativo máximo de 10⁻⁶ por valor.

## Evaluación

La comprobación local exige dos números finitos en orden. Para cada valor esperado y el error absoluto máximo es 10⁻⁶ · max(1, abs(y)). Hay pruebas con h = tv, h = tx y un metro a cada lado de tx.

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

## Soluciones optimizadas

Java emplea búferes de bytes fijos y división larga. Con doce decimales el error de truncamiento es inferior a 10⁻¹². Esto requiere lectura y formato decimal manuales. Rust conserva la división en coma flotante y seis decimales, pero usa un punto de entrada en C con scanf y printf. Las llamadas unsafe requieren tipos compatibles y punteros válidos. Ambas versiones registran menos memoria que sus versiones básicas. Java también reduce el tiempo, mientras que Rust empata.

## Notas por lenguaje

La aritmética toma tiempo constante. Leer I bytes cuesta O(I). Basta O(I) de espacio para las versiones básicas y O(1) para las de búfer fijo. En este intervalo de valores, la división en coma flotante con seis decimales de salida cumple la tolerancia.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1885_math.cpp](1885_math.cpp) | G++ 13.2 x64 | math | O(I) including input; O(I) space | AC | 0.015 s | 136 KB | 11341576 |
| [1885_math.go](1885_math.go) | Go 1.14 x64 | math | O(I) including input; O(I) space | AC | 0.031 s | 1080 KB | 11341573 |
| [1885_math.java](1885_math.java) | Java 1.8 | math | O(I) including input; O(I) space | AC | 0.109 s | 1792 KB | 11341571 |
| [1885_math.py](1885_math.py) | Python 3.12 x64 | math | O(I) including input; O(I) space | AC | 0.062 s | 340 KB | 11341572 |
| [1885_math.rs](1885_math.rs) | Rust 1.75 x64 | math | O(I) including input; O(I) space | AC | 0.046 s | 252 KB | 11341579 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1885_math_optimized.java](1885_math_optimized.java) | Java 1.8 | math | O(I) including input; O(1) space | AC | 0.093 s | 356 KB | 11341591 |
| [1885_math_optimized.rs](1885_math_optimized.rs) | Rust 1.75 x64 | math | O(I) including input; O(1) space | AC | 0.046 s | 104 KB | 11325115 |
