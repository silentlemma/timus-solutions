# 1796. Cantidades posibles de billetes

[Timus 1796](https://acm.timus.ru/problem.aspx?space=1&num=1796) · dificultad 111 · math

Problema original de Eugene Kurpilyansky (preparado por Egor Shchelkonogov), del Concurso Regional de Programación por Equipos de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un pago usa billetes de 10, 50, 100, 500, 1000 y 5000 rublos. Alcanza para cierta cantidad de entradas, pero deja de alcanzar al retirar cualquier billete. Dadas las cantidades por denominación y el precio, enumera todos los números positivos posibles de entradas.

Tiempo límite:1.0 segundo. Memoria límite:64MB.

## Entrada

La primera línea contiene seis cantidades no negativas, para denominaciones10,50,100,500,1000,5000, en ese orden; cada cantidad≤1000. La segunda línea contiene el precio entero entre1 y1000. Existe al menos una cantidad positiva de entradas factible, por lo que el pago no está vacío.

## Salida

Primera línea: número de respuestas. Segunda: todos los números de entradas factibles en orden estrictamente creciente, separados por espacios.

## Evaluación

El ejecutor compara los tokens en orden. Los casos guardados cubren límites exactos de pago, denominaciones ausentes, sumas grandes y salida máxima. Los casos generados usan la base C++ como referencia. El manifiesto no ejecuta una enumeración de retiradas de denominaciones ni un oráculo independiente de búsqueda binaria.

## Ejemplos

### Ejemplo 1

Entrada:

```
0 0 2 0 0 0
30
```

Salida:

```
3
4 5 6
```

### Ejemplo 2

Entrada:

```
3 1 0 0 0 0
11
```

Salida:

```
1
7
```

## Solución

Sean T el total y s el menor billete realmente presente. Comprar k entradas requiere k·price≤T. Tras quitar cualquier billete debe faltar dinero; quitar el menor deja la mayor cantidad. Por tanto es necesario y suficiente T−s<k·price≤T: todos los enteros de floor((T−s)/price)+1 a floor(T/price), en orden. La desigualdad izquierda es estricta incluso si T−s es divisible por precio; denominaciones ausentes no pueden ser s.

Primer ejemplo propio T=200,s=100,precio30: gastos120,150,180 dan4,5,6 entradas. Segundo T=80,s=10,precio11: solo7. La garantía excluye pago vacío e intervalo vacío.

T≤1000·(10+50+100+500+1000+5000)=6660000 y entradas≤6660000; bastan32 bits con signo aunque varios fuentes usan64. Si A es el número de respuestas, A≤ceil(s/price)≤5000. Cada respuesta tiene hasta siete cifras;1000 billetes máximos con precio1 producen4995001..5000000,5000 respuestas de siete cifras y40005 bytes incluyendo cabecera/saltos.

Los siete programas conservados emiten A respuestas. C++ básico, Go, ambos Java y Rust básico acumulan salida, O(A+D) para D bytes. Python print(*range) materializa O(A) argumentos aunque range sea constante. Python usa temporalmente O(I) bytes de texto y tokens al leer, liberándolos tras convertir los enteros; Rust conserva su String de entrada. C++ incremental usa salida acotada. El trabajo por bytes es O(I+D); O(A) en tablas supone ancho numérico acotado.

## Soluciones optimizadas

C++ usa scanf/printf y emite respuestas inmediatamente, con almacenamiento de salida acotado. Java analiza tokens directamente en vez de Scanner, pero conserva StringBuilder. Rust legible guarda String de entrada y respuestas acumuladas.

## Notas por lenguaje

Aplicar [criterios comunes](../../RATING_CRITERIA.md): primeros10 O15% para todas las familias; bajo1024KB solo tiempo. Con1–10 rivales exactos usar referencia prescrita y mayor tolerancia relativa/de un tick, excluyendo tiempos ajenos bajo0.015s. Observaciones de caché, no nueva consulta.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1796_math.cpp](1796_math.cpp) | G++ 13.2 x64 | math | O(answers) | AC | 0.015 s | 452 KB | 11304050 |
| [1796_math.go](1796_math.go) | Go 1.14 x64 | math | O(answers) | AC | 0.031 s | 1288 KB | 11289894 |
| [1796_math.java](1796_math.java) | Java 1.8 | math | O(answers) | AC | 0.109 s | 1980 KB | 11304051 |
| [1796_math.py](1796_math.py) | Python 3.12 x64 | math | O(answers) | AC | 0.078 s | 720 KB | 11304052 |
| [1796_math.rs](1796_math.rs) | Rust 1.75 x64 | math | O(answers) | AC | 0.015 s | 476 KB | 11304053 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1796_math_optimized.cpp](1796_math_optimized.cpp) | G++ 13.2 x64 | math | O(answers) | AC | 0.015 s | 128 KB | 11304279 |
| [1796_math_optimized.java](1796_math_optimized.java) | Java 1.8 | math | O(answers) | AC | 0.093 s | 756 KB | 11338283 |
