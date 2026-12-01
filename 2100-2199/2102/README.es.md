# 2102. Exactamente veinte factores primos

[Timus 2102](https://acm.timus.ru/problem.aspx?space=1&num=2102) · dificultad 147 · number_theory

Problema original de Vladimir Leskov, del Campeonato Juvenil de la UrFU 2016.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Decir si en la factorización de n los exponentes suman exactamente 20,
es decir, si n es producto de exactamente 20 primos contados con
multiplicidad. Los límites son 2 segundos y 64 MB.

## Entrada

La única línea contiene entero n,1 ≤ n ≤ 10^18. Factores con multiplicidad;n=1 no tiene ninguno.

## Salida

`Yes` o `No`.

## Evaluación

Comparación local exacta: run_tests.same compara textos COMPLETOS real y esperado tras rstrip(). Solo ignora el espacio blanco final de toda la salida. Mayúsculas, espacios iniciales/interiores y salida extra importan. Imprimir exactamente `Yes` o `No`; sin tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
786432
```

Salida:

```
No
```

### Ejemplo 2

Entrada:

```
2621440
```

Salida:

```
Yes
```

### Ejemplo 3

Entrada:

```
5811307335
```

Salida:

```
Yes
```

## Solución

Se divide n entre cada d de 2 a B = 2·10⁶ mientras d² ≤ n, contando los
factores primos quitados. Si el bucle se detiene porque d² supera lo que
queda, el resto es 1 o un primo y aporta 0 o 1. Si no, el resto es al
menos B² = 4·10¹², así que la parte quitada es a lo sumo 10¹⁸ / B²,
menos de 2¹⁸, es decir, menos de 18 factores hasta ahora; el resto no
tiene factores menores que B y es a lo sumo 10¹⁸ < B³, así que aporta a
lo sumo dos. El total no puede llegar a 20, y la respuesta es No. El
trabajo es O(min(sqrt n, B)).

En los ejemplos propios 786432=2^18*3 tiene 19 factores y da No;2621440=2^19*5 y 5811307335=3^19*5 tienen 20 cada uno y dan Yes.

Sea I los bytes de entrada y B=2000000. Cota total conservadora para TODOS los archivos: O(I+min(sqrt(n),B)+log(n)) tiempo, aritmética acotada n≤10^18. log(n) cuenta divisiones exitosas. En rápidos, si faltan r>2 factores, superar la prueba inferior exige divisor^r≤n y divisor≤10^6; el primer fallo termina. Con r≤2 se quitaron al menos 18 factores, resto≤10^18/2^18 y divisores≤1953125<B; primalidad de raíz prueba divisores<1400. Poda no elimina peor término de división. Potencias/enteros grandes Python tienen ancho acotado SOLO para dominio fijo; no es complejidad de bits sin límite. Estado numérico O(1). Rust sencillo y Python rápido guardan entrada completa O(I); input() Python sencillo guarda su única línea O(I), Scanner Java sencillo tiene cota conservadora O(I). C++/Go y Java rápido leen con espacio acotado O(1). Decimal canónico≤19 dígitos más salto.

## Soluciones optimizadas

`2102_number_theory_optimized.java`. Mantiene exactamente 20 factores primos. Quita doses y treses, prueba 6k-1/6k+1; enough comprueba el mínimo producto restante dividiendo antes de multiplicar para evitar overflow. Con hasta dos factores pendientes, un cuadrado aporta exactamente dos solo si su raíz es prima. Math.sqrt propone un candidato, aceptado únicamente tras root*root==n exacto en long; si pierde un cuadrado sigue la rueda original correcta. Tras quitar al menos 18 factores, queda como máximo 10^18/2^18; primalidad de la raíz requiere divisores menores de 1400 y la alternativa tiene cota 1953125. Lee el único long byte a byte y escribe bytes constantes. Sin tabla de respuestas ni primalidad probabilística. Código Java real comprobado en 315488 casos exactos y 100000 comparaciones del límite de producto sin overflow. Conserva la división didáctica.

Accepted exacto Java 1.8 #11327435: 0.109 s / 468 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 1/78, memoria 1/78. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. Tiempo cumple, memoria exenta. Fila sin asterisco correcta. El registro optimizado documentado antes #11304532 era 0.14 s / 400 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

- `2102_number_theory_optimized.java`: 0.109 s / 468 KB; base didáctica conservada `2102_number_theory.java`: 0.125 s / 1592 KB.

`2102_number_theory_optimized.py`. Mantiene exactamente 20 factores primos con multiplicidad. Quita potencias de dos y tres y prueba divisores 6k-1 y 6k+1. Si faltan más de dos factores, divisor**remaining>n demuestra rechazo. Con dos o menos usa isqrt exacto: un cuadrado solo sirve si faltan dos y su raíz es prima. Se han quitado al menos 18 factores, quedando como máximo 10^18/2^18; la prueba de primalidad de esa raíz necesita divisores menores de 1400. Los no cuadrados mantienen la rueda, con cota de divisor de 1953125 en esta fase. Límites fijos dan espacio constante, sin flotantes, primalidad probabilística ni tabla de respuestas. Este Accepted usa PyPy 3.10; la medición antigua de CPython es un par de otro runtime. Salida directa al nivel superior seguida de os._exit(0).

Accepted exacto PyPy 3.10 x64 #11327440: 0.125 s / 928 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 8/28, memoria 6/28. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. Tiempo8/28 cumple top10, memoria exenta; fila correctamente sin asterisco. El registro optimizado documentado antes #11304531 (Python 3.12 x64) era 0.265 s / 424 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

- `2102_number_theory_optimized.py`: 0.125 s / 928 KB; base didáctica conservada `2102_number_theory.py`: 0.453 s / 388 KB.

`2102_number_theory_optimized.cpp`. Conserva el recuento exacto de factores primos y la cota del producto restante. Para n positivo≤10^18, ctz cuenta todos los doses; se retiran los tres y solo se prueban divisores 6k±1. Si faltan más de dos factores, multiplica la cota en enteros sin signo de 128 bits y para al superar el resto. Antes de multiplicar, la cota es≤10^18 y el divisor ronda como máximo 10^9, de modo que el producto cabe en 128 bits. Para los dos últimos factores mantiene la cota cuadrática. ctz nunca recibe cero; la decisión sigue siendo exactamente veinte factores con multiplicidad.

Accepted del fuente exacto #11326999: 0.015 s / 108 KB. Comparación G++ 13.2 guardada el 2026-11-20: tiempo 1/113, memoria 1/113.

### Mejora medida

[Criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% ordinario, empates comparten puesto y porcentaje redondea arriba.1–10 rivales del compilador EXACTO SUSTITUYEN puestos por referencia 1/2/3,margen 15% y mínimo un tic. Nuestra memoria<1024 KB exime memoria; si no, ambas. Excluir autor propio y tiempos externos bajo 0.015 s ANTES de cohorte; elevar nuestros inferiores al mínimo. Sin primer puesto separado, alternativa top 30%, mejora 30% ni corteID. Tres filas optimizadas pasan sin asteriscos; bases didácticas lentas conservadas. Pares históricos son ejecuciones individuales, no garantía de aceleración repetible.

## Notas por lenguaje

Caché actual:C++ rápido tiempo 1/113 pasa; base tiempo 20/113 falla aunque memoria 3/113. Java rápida tiempo 1/78 con 468 KB pasa sin memoria; base tiempo 11/78 cumple top 15% pero memoria 24/78 falla, queda didáctica. PyPy rápido tiempo 8/28 con 928 KB pasa top 10 sin memoria y SIN asterisco; CPython sencillo tiempo 22/28 falla. Ambos intérpretes exactos tienen más de 10 rivales, se aplica grupo actual ordinario del lenguaje. Go tiene 4 rivales EXACTOS:TERCERO#9103113 a 0.046 s/984 KB da topes 0.062 s/1131.60 KB; archivo único sencillo/rápido 0.046 s/1120 KB pasa AMBAS. Rust tiene 1 rival EXACTO:#10752730 a 0.328 s/260 KB da tope 0.37720 s; archivo único 0.031 s/232 KB pasa SOLO TIEMPO. Go/Rust no necesitan duplicar archivos para cubrir rol rápido.

C++ llama ctz solo con n positivo, usa cota unsigned 128 y rueda 6 k±1; antes de multiplicar parcial≤10^18/divisor≤10^9,temporal≤10^27 cabe 128 bits. Java enough divide antes de multiplicar, mantiene producto≤n≤10^18. Math.sqrt solo propone candidato, root*root==n se comprueba exacto; un cuadrado perdido sigue rueda correcta. Python usa isqrt exacto/enteros grandes y os.write antes de os._exit(0). Retornos anticipados también rechazan factores sobrantes.315488 casos Java y 100000 comparaciones de producto anteriores son conteos históricos, no ejecuciones nuevas de esta revisión. El par siguiente pertenece a C++, no Rust:

Accepted del fuente exacto #11326999: 0.015 s / 108 KB; base conservada: 0.031 s / 116 KB. El tiempo se compara con suelo 0.015 s.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2102_number_theory.cpp](2102_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.031 s | 116 KB | 11304072 |
| [2102_number_theory.go](2102_number_theory.go) | Go 1.14 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.046 s | 1120 KB | 11294722 |
| [2102_number_theory.java](2102_number_theory.java) | Java 1.8 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.125 s | 1592 KB | 11304073 |
| [2102_number_theory.py](2102_number_theory.py) | Python 3.12 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.453 s | 388 KB | 11304074 |
| [2102_number_theory.rs](2102_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.031 s | 232 KB | 11294726 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2102_number_theory_optimized.java](2102_number_theory_optimized.java) | Java 1.8 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.109 s | 468 KB | 11327435 |
| [2102_number_theory_optimized.py](2102_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.125 s | 928 KB | 11327440 |
| [2102_number_theory_optimized.cpp](2102_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.015 s | 108 KB | 11326999 |
