# 2209. La M-ésima fracción del nivel N del árbol de Stern–Brocot

[Timus 2209](https://acm.timus.ru/problem.aspx?space=1&num=2209) · dificultad 651 · math

Problema original de Vadim Barinov, de la Olimpiada Universitario-Académica de Informática 2023.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

El árbol de Stern–Brocot tiene 1/1 en la raíz y las cotas 0/1 y 1/0, y
cada nodo es la mediante de sus ancestros izquierdo y derecho más
cercanos. Hallar la M-ésima fracción desde la izquierda en la
profundidad N. Los límites son 0.5 segundos y 256 MB.

## Entrada

Una sola línea con enterosN,M,1≤N≤10⁹,1≤M≤min(2^(N−1),10⁹). La raíz1/1 tiene profundidad1,no0; nivelN incluye fracciones insertadas POR PRIMERA VEZ en iteraciónN,no niveles previos juntos. Imprimir numerador seguido de denominador separados por un espacio.

## Salida

El numerador y el denominador.

## Evaluación

Manifiesto exact:run_tests.py compara cadenas completas tras rstrip() en ambas. Solo blancos finales ignorados,no iniciales,espacios internos adicionales,ceros iniciales,signo más,fracción con barra ni tokens extra. El par reducido numerador/denominador es único.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 3
```

Salida:

```
3 5
```

### Ejemplo 2

Entrada:

```
4 7
```

Salida:

```
5 2
```

### Ejemplo 3

Entrada:

```
6 12
```

Salida:

```
7 11
```

## Solución

La profundidad N tiene 2^(N−1) nodos, y el camino de la raíz al
M-ésimo es M − 1 escrito con N − 1 dígitos binarios, 0 para un paso a la
izquierda y 1 para uno a la derecha. Al bajar se guardan las dos cotas
a/b y c/d del nodo actual, que es (a + c)/(b + d): un paso a la
izquierda convierte el nodo en la nueva cota derecha, y uno a la derecha
en la nueva cota izquierda.

Sea x=M−1,k=bit_length(x),z=N−1−k≥0. ParaM=1,k=0,resultado1/N sin bucle. El sufijo binario completo no nulo tiene longitud≤30,no solo cantidad de unos:incluye ceros intermedios. Plegar z pasos iniciales izquierdos en límites0/1 y1/z,con1/0 infinito si z=0. Procesar k bits de mayor a menor,cambiando un límite por la medianta. Determinante de límites adyacentes permanece1,así resultado reducido.

La cota debe cubrir z=0. Valores iniciales≤B=max(z,1);cada una de k sumas a lo sumo duplica el máximo. Suma final de límites≤2^(k+1)B≤2^31·10⁹=2147483648000000000<2^63. Cota holgada cubre TODOS los intermedios/resultados64bits,incluida raízN=M=1. Coeficientes inversos empiezan1,1 y≤2^k;producto z·right y suma left+z·right≤(z+1)2^k≤10⁹·2^30<2^63. También la multiplicación previa es segura.

I bytes entrada,tiempo completoO(I+1+log M),incluidoM=1. Estado numéricoO(1)palabras. Python/Rust básicos conservan entrada completa,optimizados una línea:memoria realO(I). C++/Go/Java usan lectores de biblioteca acotados,O(1)+búferes fijos. Dos enteros acotados con espacios ordinarios acotan tambiénI. Aritmética fija64bits,no complejidad de bits constante con restricciones arbitrariamente mayores.

Ejemplos propios:ruta010 a profundidad4 produce3/5,110 a profundidad4 produce5/2,01011 a profundidad6 produce7/11. Derivados por inserción literal de mediantas,reemplazan originales.

## Soluciones optimizadas

Los cuatro optimizados leen x=M−1 desde bit MENOR,inverso al camino raíz-hoja. Expresar medianta final como α veces límite izquierdo inicial más β veces derecho,por componentes. Inicialmenteα=β=1;deshacer paso izquierdoα←α+β,derechoβ←α+β. Así left=α,right=β,y límites0/1,1/z dan β/(α+zβ). Es cálculo de coeficientes,no recorrido incorrecto inverso. C++/Go/Rust decrementan leadingLeft desdeN−1 por bit;Python resta bit_length antes,ambosz≥0.

AritméticaO(1+log M),estadoO(1). C++ cambiaiostream porscanf/printf. Go cambia bufio/fmt por búfer64bytes con recarga/dosuint64;strconv.AppendUint escribe en48bytes,suficientes incluso para dosuint64 de20dígitos con espacio/salto. Python input().split() y Rust read_line leen solo la única línea del contrato,no registros arbitrarios multilínea. Cinco bases/comentarios preservados.

Observaciones emparejadas intactas:Python#11322446 0.093s/456KB frente#11317193 0.093s/428KB;C++#11321834 0.015s/424KB frente#11322447 0.015s/112KB;Go#11321835 0.031s/1112KB frente#11322448 0.031s/796KB;Rust#11321837 0.062s/224KB frente#11322449 0.046s/212KB. Son observaciones de representación/E/S,no prueba de aceleración portable por un tick.

## Notas por lenguaje

Java usa nextLong propio para no negativos sobre BufferedInputStream (8192bytes predeterminados),no Scanner;println concatena dos long con un espacio. Go base usa bufio.Reader predeterminado4096bytes/fmt.Fscan. C++/Go/Java tienen64bits con signo,Rust64sin signo,Python enteros dinámicos;la cota probada cabe en64con signo. El contrato solo contiene enteros positivos. Java básica ya cumple,sin copia optimizada.

[Criterios comunes](../../RATING_CRITERIA.md):top10 O top15%,empates/porcentaje arriba;1–10 rivales compiladorEXACTO sustituyen puestos por referencia primera/segunda/tercera,15% y mínimo un tick mostrado. Memoria nuestra<1024KB omitida,si no AMBAS. Excluir autor propio/tiempos ajenos<0.015s antes de cohorte;suelo solo tiempos nuestros menores. Sin primer puesto/ganancia30%.

Nueve Accepted actuales cumplen. AmbosC++<1024KB,solo TIEMPO1/23. Python21exactosCPython3.12+3PyPyactuales:ambos TIEMPO10/25 ordinario,memoria456/428KB omitida. Go UN exacto1.14,#11235405,límites0.046s/1255.80KB:base0.031s/1112KB AMBAS,opt0.031s/796KB soloTIEMPO. Java UN exacto1.8,#11175774,límite0.14375s,nuestro0.109s/368KB soloTIEMPO. Rust UN exacto1.75,#11246646 a0.046s,límite tick0.062s:base0.062s/224KB yopt0.046s/212KB soloTIEMPO. Base apta no necesita copia;variantes distintas aceptadas conservadas. Comparación del caché,no puesto nuevo en vivo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2209_math.cpp](2209_math.cpp) | G++ 13.2 x64 | math | O(I+1+log M) | AC | 0.015 s | 424 KB | 11321834 |
| [2209_math.go](2209_math.go) | Go 1.14 x64 | math | O(I+1+log M) | AC | 0.031 s | 1112 KB | 11321835 |
| [2209_math.java](2209_math.java) | Java 1.8 | math | O(I+1+log M) | AC | 0.109 s | 368 KB | 11322409 |
| [2209_math.py](2209_math.py) | Python 3.12 x64 | math | O(I+1+log M) | AC | 0.093 s | 456 KB | 11322446 |
| [2209_math.rs](2209_math.rs) | Rust 1.75 x64 | math | O(I+1+log M) | AC | 0.062 s | 224 KB | 11321837 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2209_math_optimized.py](2209_math_optimized.py) | Python 3.12 x64 | math | O(I+1+log M) | AC | 0.093 s | 428 KB | 11317193 |
| [2209_math_optimized.cpp](2209_math_optimized.cpp) | G++ 13.2 x64 | math | O(I+1+log M) | AC | 0.015 s | 112 KB | 11322447 |
| [2209_math_optimized.go](2209_math_optimized.go) | Go 1.14 x64 | math | O(I+1+log M) | AC | 0.031 s | 796 KB | 11322448 |
| [2209_math_optimized.rs](2209_math_optimized.rs) | Rust 1.75 x64 | math | O(I+1+log M) | AC | 0.046 s | 212 KB | 11322449 |
