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

En los ejemplos propios `786432 = 2^18 · 3` tiene 19 factores y da No;`2621440 = 2^19 · 5` y `5811307335 = 3^19 · 5` tienen 20 cada uno y dan Yes.

Sea I los bytes de entrada y B=2000000. Cota total conservadora para TODOS los archivos: O(I+min(sqrt(n),B)+log(n)) tiempo, aritmética acotada n≤10^18. log(n) cuenta divisiones exitosas. En rápidos, si faltan r>2 factores, superar la prueba inferior exige divisor^r≤n y divisor≤10^6; el primer fallo termina. Con r≤2 se quitaron al menos 18 factores, resto≤10^18/2^18 y divisores≤1953125<B; primalidad de raíz prueba divisores<1400. Poda no elimina peor término de división. Potencias/enteros grandes Python tienen ancho acotado SOLO para dominio fijo; no es complejidad de bits sin límite. Estado numérico O(1). Rust sencillo y Python rápido guardan entrada completa O(I); input() Python sencillo guarda su única línea O(I), Scanner Java sencillo tiene cota conservadora O(I). C++/Go y Java rápido leen con espacio acotado O(1). Decimal canónico≤19 dígitos más salto.

## Soluciones optimizadas

versión optimizada de Java. Quita todos los factores dos, tres y cinco y prueba solo candidatos coprimos con treinta, empezando por siete. Un ciclo de ocho saltos genera esos candidatos: es una rueda aritmética, no una tabla de respuestas. La cota del producto mínimo sigue dividiendo antes de multiplicar para evitar overflow. Si faltan como máximo dos factores, un cuadrado conocido aporta exactamente dos si y solo si su raíz es prima; los no cuadrados continúan por la rueda. Math.sqrt solo propone un candidato, comprobado mediante multiplicación exacta en long, por lo que un cuadrado omitido sigue la vía general correcta. Se han quitado al menos dieciocho factores: el resto no supera 10^18/2^18, los divisores para probar la raíz son menores de 1400 y los del recorrido alternativo menores de 1953126. Lee bytes y emite bytes constantes. Se conservan las bases legibles de división de prueba.

versión optimizada de Python. Mantiene exactamente 20 factores primos con multiplicidad. Quita potencias de dos y tres y prueba divisores 6k-1 y 6k+1. Si faltan más de dos factores, divisor**remaining>n demuestra rechazo. Inmediatamente después de quitar doses y treses se comprueba una sola vez si faltan como máximo dos factores; solo entonces se usa isqrt exacto: un cuadrado solo sirve si faltan dos y su raíz es prima. Se han quitado al menos 18 factores, quedando como máximo 10^18/2^18; la prueba de primalidad de esa raíz necesita divisores menores de 1400. Si no se toma el atajo inicial, las reducciones posteriores siguen en el bucle de la rueda sin repetir isqrt. Los no cuadrados mantienen la rueda, con cota de divisor de 1953125 en esta fase. Límites fijos dan espacio constante, sin flotantes, primalidad probabilística ni tabla de respuestas. Esta versión se mide con PyPy 3.10 y la base usa CPython 3.12; por tanto, la diferencia de tiempo registrada incluye un cambio de intérprete. Salida directa al nivel superior seguida de os._exit(0).

versión optimizada de C++. Conserva el recuento exacto de factores primos y la cota del producto restante. Para n positivo≤10^18, ctz cuenta todos los doses; se retiran los tres y solo se prueban divisores 6k±1. Si faltan más de dos factores, multiplica la cota en enteros sin signo de 128 bits y para al superar el resto. Antes de multiplicar, la cota es≤10^18 y el divisor ronda como máximo 10^9, de modo que el producto cabe en 128 bits. Para los dos últimos factores mantiene la cota cuadrática. ctz nunca recibe cero; la decisión sigue siendo exactamente veinte factores con multiplicidad.

### Mejora medida

Las parejas de las tablas describen costes observados de programas completos. Los detalles anteriores explican las diferencias reales de almacenamiento y algoritmo; se conservan las bases útiles.

Las parejas seleccionadas de C++ y Java tienen menor tiempo y menor memoria que sus respectivas bases. La de PyPy tiene menor tiempo pero mayor memoria que la base CPython. La comparación es de programas completos entre intérpretes, no aísla una aceleración algorítmica, y ambas memorias de la familia Python están por debajo del umbral de exención numérica.

## Notas por lenguaje

La admisión sigue los [criterios compartidos](../../RATING_CRITERIA.md). Las filas optimizadas conservadas de C++, Java y PyPy cubren sus familias; las bases legibles de Go y Rust ya cumplen sin copias optimizadas separadas. Las demás bases permanecen como material didáctico. Solo se exime memoria cuando el candidato usa estrictamente menos de 1024 KB, de modo que el candidato Go conservado debe cumplir tiempo y memoria. Las comparaciones de grupos pequeños usan el compilador exacto según la regla común.

C++ llama ctz solo con n positivo, usa cota unsigned 128 y rueda 6 k±1; antes de multiplicar el producto parcial es como máximo 10^18 y el divisor como máximo 10^9; el producto temporal es como máximo 10^27 y cabe en 128 bits. Java enough divide antes de multiplicar, mantiene producto≤n≤10^18. Math.sqrt solo propone candidato, root*root==n se comprueba exacto; un cuadrado perdido sigue rueda correcta. Python usa isqrt exacto/enteros grandes y os.write antes de os._exit(0). Retornos anticipados también rechazan factores sobrantes.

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
| [2102_number_theory_optimized.java](2102_number_theory_optimized.java) | Java 1.8 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.109 s | 376 KB | 11341108 |
| [2102_number_theory_optimized.py](2102_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.14 s | 908 KB | 11341126 |
| [2102_number_theory_optimized.cpp](2102_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.015 s | 108 KB | 11326999 |
