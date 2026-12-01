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

Se ordenan los estudiantes por conocimiento y se reparten los problemas
desde el más débil. Sea cᵢ el número de problemas que resuelve el
estudiante i-ésimo (contando desde 0). Todo problema que resuelve un
estudiante más débil lo resuelve también el i-ésimo, y los i más débiles
ya se llevaron i problemas distintos de los cᵢ del i-ésimo. Se lleven lo
que se lleven, el i-ésimo tiene exactamente cᵢ − i opciones, así que la
respuesta es el producto de los cᵢ − i. En cuanto un factor vale 0, el
producto queda en 0.

Ejemplo propio 1:tiene una biyección, conocimiento 0 debe tomar dificultad 0 y conocimiento 5 toma dificultad 5. En el 2 todos los tres estudiantes distintos resuelven los tres problemas distintos, aun con conocimientos iguales, dando 3!=6 módulo 10.

Cuando cᵢ−i deja de ser positivo, alcanza 0 antes de ser negativo:cᵢ no decrece e i aumenta 1. Las bases que siguen con factores negativos ya tienen ways=0 y lo conservan, sin contar opciones negativas. Si todo factor es positivo, conjuntos elegibles anidados dan ese número de extensiones de CADA asignación parcial. No hace falta división, p primo ni inversos factoriales. Un p compuesto puede dar residuo 0 aun existiendo asignaciones; todo producto posterior conserva 0.

I son bytes de entrada. Siete fuentes tienen peor tiempo completo O(I+n*log(n+1)). Java 8 llama dos veces Arrays.sort(long[]) primitivo; su recursión dual-pivot fijada carece de fallback heap/depth, por tanto la tabla da cota peor CONSERVADORA O(I+n²), sin afirmar que los casos actuales la alcancen. Tras ordenar el recorrido es lineal. Arreglos nativos básicos con pila/auxiliares de sort usan O(n); Python retiene tokens completos, dos arreglos y cortes/listas temporales:pico O(I+n) en el dominio acotado. Rust retiene String completo y dos vectores:O(I+n). Optimizado Python map/islice elimina cortes explícitos de la base pero el iterador vivo conserva tokens split completos:O(I+n), no flujo O(n). Búferes de eventos C++/Go se cuentan abajo.

Valores≤10⁹ codifican eventos≤2000000001 en 32 bits; hay≤2 n≤200000 eventos. Acumulador reducido tiene magnitud<p y factor magnitud≤n, producto<10¹⁴ cabe en 64 bits con signo; eventos usan uint64. Java StreamTokenizer representa exactamente cada token≤10⁹ antes de operar long. Ocho fuentes, comentarios y cinco sencillas permanecen intactos.

## Soluciones optimizadas

C++/Go optimizados codifican problema 2 b y estudiante 2 a+1 en UN arreglo de 2 n eventos uint32, frente a dos arreglos n-elementos 64 bits. A igualdad, el problema va antes, implementando b≤a. Problema aumenta free; estudiante multiplica ways por free, verifica ways==0 y SALE ANTES de free--, evitando subdesbordamiento sin opciones o con p=1. Terminar al residuo 0 también vale para p compuesto.

C++ sustituye scanf por su lector real fread de 16384 bytes; Go cambia Fscan por bufio.Scanner/ScanWords fijo 4096 bytes y conversión decimal directa, sort.Sort del tipo uint32 y búfer de salida 16 bytes. Datos de eventos 8 n bytes frente a 16 n básicos, más búferes/pila. Observaciones:C++#11328344 a 0.218 s/1740 KB →#11310444 a 0.031 s/924 KB; Go#11294962 a 0.203 s/5672 KB →#11310447 a 0.078 s/1740 KB. Son ejecuciones guardadas, no garantía universal.

Python optimizado#11328662 sigue con DOS ARREGLOS, no eventos. Construye arreglos ordenados con islice del map compartido y para al producto 0 módulo p. Tras imprimir main, el guard independiente vacía AMBOS stdout y stderr antes de os._exit(0). Cambia cierre del proceso, no complejidad matemática. Pareja:base#11328346 a 0.218 s/21620 KB →optimizado 0.203 s/20168 KB; se conserva sencilla. Java/Rust usan sus bases claras de dos arreglos, sin exigir copia o fuente optimizada aparte.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md):top 10 O top 15% ordinario para toda familia, empates compartidos y porcentajes redondeados arriba. Con 1–10 rivales del compilador EXACTO, referencia 1/2/3 más 15% y al menos un tick mostrado SUSTITUYE puestos. Memoria NUESTRA<1024 KB omite memoria; si no, AMBAS. Excluir nuestro autor y tiempos ajenos menores de 0.015 s ANTES de elegir cohorte; suelo solo para nuestros tiempos menores. Sin regla aparte de primer puesto,30% de mejora o ID/fecha.

C++ optimizado 924 KB cumple tiempo 1/62; base 1740 KB tiempo 48/62 y memoria 24/62 queda didáctica. Go:TRES rivales exactos 1.14, TERCERO#10061216,1.812 s/9116 KB, límites 2.08380 s/10483.40 KB; base 0.203 s/5672 KB y optimizado 0.078 s/1740 KB cumplen AMBAS. Java:NUEVE exactos 1.8, TERCERO#8715571,0.187 s/1900 KB, límites 0.21505 s/2185.00 KB; base 0.156 s/2112 KB cumple AMBAS, no por puestos ordinarios.

Python:DIEZ rivales CPython 3.12 exactos entre 17 actuales de la familia. TERCERO#11122468,0.187 s/24744 KB, límites 0.21505 s/28455.60 KB SUSTITUYEN puestos aunque base tenga 9/18 en ambos. Base 0.218 s FALLA tiempo pese a memoria 21620 KB válida; optimizado 0.203 s/20168 KB cumple AMBAS. Se elimina afirmación incondicional de cobertura Python básica. Rust:TRES exactos 1.75, TERCERO#11232399,0.046 s/7528 KB, límites 0.062 s/8657.20 KB; base 0.046 s/6260 KB cumple AMBAS. Bases Go/Java/Rust cubren rápidos sin copias; C++/Python tienen optimizados distintos válidos. Accepted-ID,compiladores y parejas tiempo/memoria conservados; sin cambio de estrellas o revisión manual.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting.cpp](2145_combinatorics_sorting.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.218 s | 1740 KB | 11328344 |
| [2145_combinatorics_sorting.go](2145_combinatorics_sorting.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 5672 KB | 11294962 |
| [2145_combinatorics_sorting.java](2145_combinatorics_sorting.java) | Java 1.8 | combinatorics, sorting | O(I+n²) | AC | 0.156 s | 2112 KB | 11328345 |
| [2145_combinatorics_sorting.py](2145_combinatorics_sorting.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.218 s | 21620 KB | 11328346 |
| [2145_combinatorics_sorting.rs](2145_combinatorics_sorting.rs) | Rust 1.75 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.046 s | 6260 KB | 11328347 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting_optimized.cpp](2145_combinatorics_sorting_optimized.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.031 s | 924 KB | 11310444 |
| [2145_combinatorics_sorting_optimized.go](2145_combinatorics_sorting_optimized.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.078 s | 1740 KB | 11310447 |
| [2145_combinatorics_sorting_optimized.py](2145_combinatorics_sorting_optimized.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 20168 KB | 11328662 |
