# 2145. Contar repartos de problemas que cada estudiante puede resolver

[Timus 2145](https://acm.timus.ru/problem.aspx?space=1&num=2145) · dificultad 375 · combinatorics, sorting

Problema original de Valentin Zuev, del Concurso por Equipos de Programación de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n estudiantes tienen conocimiento aᵢ y n problemas tienen dificultad bⱼ;
un estudiante resuelve un problema cuando aᵢ ≥ bⱼ. Contar, módulo p, las
formas de dar a cada estudiante exactamente un problema, todos
distintos, de modo que cada uno pueda resolver el suyo. Los límites son
3 segundos y 256 MB.

## Entrada

Exactamente CUATRO líneas:entero n,1≤n≤100000; n conocimientos enteros aᵢ; n dificultades enteras bⱼ; entero p. Cada aᵢ,bⱼ está en 0..10⁹ y 1≤p≤10⁹. Estudiantes y problemas siguen siendo distintos aunque tengan igual valor; contar biyecciones, no solo asignaciones de dificultad.

## Salida

El número de formas módulo p.

## Evaluación

La comparación local exacta usa cadenas COMPLETAS tras rstrip():solo ignora blancos al FINAL de toda la salida. Espacios iniciales/internos, signo positivo, ceros decimales iniciales, fracciones o tokens extra importan. Imprimir un entero 0≤respuesta<p, incluido 0 para p=1. Sin tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
0 5
5 0
7
```

Salida:

```
1
```

### Ejemplo 2

Entrada:

```
3
4 4 4
0 2 4
10
```

Salida:

```
6
```

## Solución

Se ordenan los estudiantes por conocimiento no decreciente; los empates pueden ordenarse arbitrariamente. Sea cᵢ el número de problemas que resuelve el estudiante i, contando desde 0. Este resuelve cualquier problema asignado a un estudiante anterior, cuyo conocimiento es menor o igual, incluidos los empates. Los i estudiantes anteriores ya han tomado i problemas distintos entre esos cᵢ. Quedan cᵢ − i opciones para el estudiante i, y la respuesta es el producto de esos factores. Después de un factor cero, el producto sigue siendo cero.

Ordene también las dificultades. Un único cursor c avanza mientras b[c] ≤ a[i]; su posición es cᵢ. Como los conocimientos no decrecen, c nunca retrocede y avanza como máximo n veces en total. Así se calculan los recuentos en tiempo lineal después de ordenar.

Ejemplo propio 1:tiene una biyección, conocimiento 0 debe tomar dificultad 0 y conocimiento 5 toma dificultad 5. En el 2 todos los tres estudiantes distintos resuelven los tres problemas distintos, aun con conocimientos iguales, dando 3!=6 módulo 10.

Cuando cᵢ−i deja de ser positivo, alcanza 0 antes de ser negativo:cᵢ no decrece e i aumenta 1. Las bases que siguen con factores negativos ya tienen ways=0 y lo conservan, sin contar opciones negativas. Si todo factor es positivo, conjuntos elegibles anidados dan ese número de extensiones de CADA asignación parcial. No hace falta división, p primo ni inversos factoriales. Un p compuesto puede dar residuo 0 aun existiendo asignaciones; todo producto posterior conserva 0.

I son bytes de entrada. Siete fuentes tienen peor tiempo completo O(I+n*log(n+1)). Java 8 llama dos veces Arrays.sort(long[]) primitivo; su recursión dual-pivot fijada carece de fallback heap/depth, por tanto la tabla da cota peor CONSERVADORA O(I+n²), sin afirmar que los casos actuales la alcancen. Tras ordenar el recorrido es lineal. Arreglos nativos básicos con pila/auxiliares de sort usan O(n); Python retiene tokens completos, dos arreglos y cortes/listas temporales:pico O(I+n) en el dominio acotado. Rust retiene String completo y dos vectores:O(I+n). Optimizado Python map/islice elimina cortes explícitos de la base pero el iterador vivo conserva tokens split completos:O(I+n), no flujo O(n). Búferes de eventos C++/Go se cuentan abajo.

Valores≤10⁹ codifican eventos≤2000000001 en 32 bits; hay≤2 n≤200000 eventos. Acumulador reducido tiene magnitud<p y factor magnitud≤n, producto<10¹⁴ cabe en 64 bits con signo; las implementaciones de eventos multiplican en uint64 y almacenan los eventos en uint32. Java StreamTokenizer representa exactamente cada token≤10⁹ antes de operar long. Se conservan ocho implementaciones, incluidas cinco bases legibles.

## Soluciones optimizadas

C++/Go optimizados codifican problema 2 b y estudiante 2 a+1 en UN arreglo de 2 n eventos uint32, frente a dos arreglos n-elementos 64 bits. A igualdad, el problema va antes, implementando b≤a. Problema aumenta free; estudiante multiplica ways por free, verifica ways==0 y SALE ANTES de free--, evitando subdesbordamiento sin opciones o con p=1. Terminar al residuo 0 también vale para p compuesto.

C++ sustituye scanf por su lector real fread de 16384 bytes; Go cambia Fscan por bufio.Scanner/ScanWords fijo 4096 bytes y conversión decimal directa, sort.Sort del tipo uint32 y búfer de salida 16 bytes. Datos de eventos 8 n bytes frente a 16 n básicos, más búferes/pila.

Python optimizado sigue con DOS ARREGLOS, no eventos. Construye arreglos ordenados con islice del map compartido y para al producto 0 módulo p. Tras imprimir main, el guard independiente vacía AMBOS stdout y stderr antes de os._exit(0). Cambia cierre del proceso, no complejidad matemática. Se conserva la versión sencilla. Java/Rust usan sus bases claras de dos arreglos, sin exigir copia o fuente optimizada aparte.

## Notas por lenguaje

Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md). C++ utiliza puestos ordinarios; las muestras pequeñas del mismo compilador para Go, Java, Python y Rust usan el tercer rival designado y el límite temporal con tick. La memoria estrictamente inferior a 1024 KB queda exenta; en otro caso se comparan ambas métricas. Las bases actuales de Go, Java, Python y Rust ya cumplen los criterios. C++ básico se conserva para estudio y C++ optimizado aporta la cobertura admisible. Python optimizado también cumple y registra menor tiempo y memoria que su base. Las tablas siguientes contienen las parejas actuales de mediciones ligadas al código exacto.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting.cpp](2145_combinatorics_sorting.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 1748 KB | 11345832 |
| [2145_combinatorics_sorting.go](2145_combinatorics_sorting.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.218 s | 5708 KB | 11345837 |
| [2145_combinatorics_sorting.java](2145_combinatorics_sorting.java) | Java 1.8 | combinatorics, sorting | O(I+n²) | AC | 0.203 s | 2116 KB | 11345844 |
| [2145_combinatorics_sorting.py](2145_combinatorics_sorting.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 21412 KB | 11345848 |
| [2145_combinatorics_sorting.rs](2145_combinatorics_sorting.rs) | Rust 1.75 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.046 s | 6348 KB | 11345850 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting_optimized.cpp](2145_combinatorics_sorting_optimized.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.031 s | 924 KB | 11310444 |
| [2145_combinatorics_sorting_optimized.go](2145_combinatorics_sorting_optimized.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.078 s | 1740 KB | 11310447 |
| [2145_combinatorics_sorting_optimized.py](2145_combinatorics_sorting_optimized.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.171 s | 20788 KB | 11345852 |
