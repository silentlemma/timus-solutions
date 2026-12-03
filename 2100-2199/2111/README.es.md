# 2111. Un coste de reparto que no depende del orden

[Timus 2111](https://acm.timus.ru/problem.aspx?space=1&num=2111) · dificultad 74 · math

Problema original de Anna Khanova, de la Olimpiada Académica Universitaria de Informática 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `2111_math_optimized.java` — #11335735, 0.109 s / 368 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Hay exactamente una carretera de la capital a cada una de n ciudades, de longitud dᵢ kilómetros; NO existen otras carreteras. La ciudad i necesita exactamente dᵢ toneladas. El camión carga toda la mercancía UNA vez en la capital; puede visitar ciudades en cualquier orden y dejar parte en cada visita, siempre por carreteras. Transportar m toneladas l kilómetros cuesta m·l. Hallar el impuesto mínimo para completar todas las entregas. Límites:1 segundo,256 MB.

## Entrada

Primera línea entero n,1 ≤ n ≤ 10⁵. Segunda línea exactamente n enteros d₁,…,dₙ separados por espacios,1 ≤ dᵢ ≤ 10⁴, en orden de ciudades. Cada dᵢ es longitud y demanda.

## Salida

Imprimir el impuesto mínimo como un entero en una única línea.

## Evaluación

Comparación local exacta: run_tests.same compara textos COMPLETOS tras rstrip(). Solo ignora blanco al final de toda la salida; espacios iniciales/interiores, signo más, ceros iniciales, notación decimal y respuestas extra importan. Sin tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
1 2 1 2
```

Salida:

```
36
```

## Solución

La red estrella obliga a pasar por la capital entre ciudades distintas. Con carga L antes de visitar i y entregar x toneladas, la ida y vuelta cuesta (2 L−x)·dᵢ. Como 0≤x≤dᵢ, cuesta al menos(2 L−x)·x=L²−(L−x)². Estos descensos de potencial telescopan desde S=Σdᵢ hasta 0; CUALQUIER ruta, incluso entregas divididas, cuesta al menos S². Visitar cada ciudad una vez entregando sus dᵢ completos alcanza igualdad. El último regreso vacío cuesta 0, se haga o no. Mínimo S² y cualquier orden de entregas completas es óptimo.

En el ejemplo propio S=1+2+1+2=6, respuesta 36.

Sea I bytes de entrada. Todos realizan O(I+n) trabajo, O(n) con decimales de ancho acotado, guardando solo suma aparte de E/S. Bases C++/Go/Java y TODAS optimizadas usan O(1) espacio auxiliar con límites numéricos/búferes fijos. Rust sencillo retiene String completo O(I); Python sencillo tokens y slice de referencias O(I+n), normalmente O(n). No hace falta array de distancias. S≤10⁹ y S²≤10¹⁸ caben en 64 bits con signo.

## Soluciones optimizadas

**Mediciones históricas anteriores al reenvío de comentarios.** Misma fórmula en todos; cambia análisis/almacenamiento. Pares Accepted anteriores a este reenvío de comentarios: C++0.015 s/104 KB frente a base 0.078 s/140 KB; Python 0.093 s/916 KB frente a 0.093 s/7368 KB; Rust 0.031 s/216 KB frente a 0.046 s/2140 KB; Java 0.125 s/388 KB (#11302204) frente a 0.156 s/488 KB (#11303535); Go 0.046 s/996 KB (#11328908) frente a 0.062 s/2776 KB (#11294777). Son mediciones separadas, no garantía repetible. Versiones sencillas y comentarios sustanciales conservados.

[Criterios compartidos](../../RATING_CRITERIA.md): top 10 O top 15% ordinario, empates comparten puesto y porcentaje arriba;1–10 rivales EXACTOS SUSTITUYEN puestos por referencia 1/2/3,15% y mínimo un tic. Nuestra memoria<1024 KB exime memoria, si no ambas. Excluir autor propio y externos bajo 0.015 s ANTES de cohorte; elevar solo propios menores. Sin primer puesto/mejora 30%/corteID-fecha separados. Todas rápidas<1024 KB pasan por TIEMPO:C++1/226,Java 1/140,Python 2/139. Go 4 EXACTOS,TERCERO#9163554 a 0.078 s/2368 KB da tope 0.093 s; Rust 1 EXACTO#11187852 a 0.031 s/2484 KB da 0.046 s. Python base pasa ambas 2/139; Rust base 0.046 s/2140 KB pasa 0.046 s y 2856.60 KB. Go base pasa tiempo pero 2776 KB excede 2723.20 KB; bases C++100/226 y Java 25/140 fallan tiempo y quedan didácticas. No requiere aprobación cualitativa.

## Notas por lenguaje

C++ usa long long,Go/Rust int 64/i 64,Java long,Python enteros exactos. StreamTokenizer de Java sencillo representa temporalmente solo n≤100000 y dᵢ≤10000 en double, ambos exactos; convierte ANTES de sumar/multiplicar en long. Ningún coste usa flotante.

C++ optimizado fread 8192 bytes;Java System.in 4096;Go recarga 8192 sobre bufio acotado,token inline 128 y capacidad de salida reutilizada 64 bytes. Rust usa stdin().lock().fill_buf()/consume() sin guardar todo. Los cuatro lectores admiten tokens partidos por recargas y el último token en EOF. Go conserva sus bytes hasta convertirlos; C++, Java y Rust conservan el valor numérico parcial. Bases Go bufio/Fscan y Java tokenizador también fluyen; Rust/Python sencillos retienen entrada.

Python optimizado lee 16384 bytes y guarda tokens del bloque y token incompleto. En general O(B+K),B=16384,K longitud máxima de token numérico; representación habitual K≤6,por tanto O(1) acotado. Une resto al bloque siguiente antes de split y EOF lo emite una vez. No hay lista de respuestas por ciudad. Máximo 19 dígitos y salto de línea. C++/Go/Java/Rust rápido recorren n distancias; Python/Rust sencillos y Python rápido suman todos los tokens tras cantidad, equivalente con exactamente n distancias válidas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2111_math.cpp](2111_math.cpp) | G++ 13.2 x64 | math | O(I+n) | AC | 0.078 s | 140 KB | 11294774 |
| [2111_math.go](2111_math.go) | Go 1.14 x64 | math | O(I+n) | AC | 0.062 s | 2776 KB | 11294777 |
| [2111_math.java](2111_math.java) | Java 1.8 | math | O(I+n) | AC | 0.156 s | 488 KB | 11303535 |
| [2111_math.py](2111_math.py) | Python 3.12 x64 | math | O(I+n) | AC | 0.093 s | 7368 KB | 11294779 |
| [2111_math.rs](2111_math.rs) | Rust 1.75 x64 | math | O(I+n) | AC | 0.046 s | 2140 KB | 11294783 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2111_math_optimized.cpp](2111_math_optimized.cpp) | G++ 13.2 x64 | math | O(I+n) | AC | 0.015 s | 104 KB | 11303673 |
| [2111_math_optimized.py](2111_math_optimized.py) | Python 3.12 x64 | math | O(I+n) | AC | 0.093 s | 916 KB | 11303800 |
| [2111_math_optimized.rs](2111_math_optimized.rs) | Rust 1.75 x64 | math | O(I+n) | AC | 0.031 s | 216 KB | 11303801 |
| [2111_math_optimized.java](2111_math_optimized.java) | Java 1.8 | math | O(I+n) | AC | 0.109 s | 368 KB | 11335735 |
| [2111_math_parsing_implementation_optimized.go](2111_math_parsing_implementation_optimized.go) | Go 1.14 x64 | math, parsing, implementation | O(I+n) | AC | 0.046 s | 996 KB | 11328908 |
