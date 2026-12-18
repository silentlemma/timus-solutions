# 2146. Menor periodo circular tras cambiar como mucho k letras

[Timus 2146](https://acm.timus.ru/problem.aspx?space=1&num=2146) · dificultad 641 · strings

Problema original de Valentin Zuev, del Concurso por Equipos de Programación de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un tambor tiene n sectores en círculo, cada uno con una letra minúscula.
Tiene periodo p cuando cada sector coincide con el que está p posiciones
más allá. Cambiar como mucho k letras para que el menor periodo sea lo
más pequeño posible, e imprimir ese periodo y el tambor nuevo. Se acepta
cualquier tambor óptimo. Los límites son 5 segundos y 256 MB.

## Entrada

Primera línea:enteros n,k,1≤n≤100000 y 0≤k≤n. Segunda:EXACTAMENTE n letras LATINAS minúsculas a..z. Se empieza por el sector marcado fijo y se recorre en sentido horario; las posiciones mantienen identidad al cambiar letras.

## Salida

Primera línea:menor periodo circular POSITIVO alcanzable. Segunda:exactamente n letras LATINAS minúsculas tras como mucho k cambios, desde el MISMO sector marcado y en el MISMO sentido horario de entrada. Rotar o invertir no es renumeración gratuita. No es obligatorio usar k cambios; cualquier reparación óptima vale.

## Evaluación

checker.py local lee dos tokens separados por blancos, compara periodo numérico con óptimo guardado/de referencia, verifica longitudn y a..z, cuenta cambios por POSICIÓN≤k y comprueba que el MENOR periodo circular del resultado sea el impreso. Admite reparaciones óptimas y empates distintos, no copia literal de referencia. El checker no calcula el óptimo de la entrada original:ese periodo guardado/de referencia debe validarse independientemente. Tokens de blancos son más permisivos que las dos líneas exigidas. Sin tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 3
axcybz
```

Salida:

```
3
abcabc
```

### Ejemplo 2

Entrada:

```
4 1
abaa
```

Salida:

```
1
aaaa
```

### Ejemplo 3

Entrada:

```
4 0
aaba
```

Salida:

```
4
aaba
```

## Solución

En un círculo, los periodos p y n dan el periodo gcd(p, n), así que el
menor periodo siempre divide a n y solo hay que probar los divisores de
n. Para un divisor d los sectores se reparten en d clases de posiciones
con el mismo resto módulo d, y el periodo d significa que cada clase
tiene una sola letra. Lo más barato es conservar la letra más frecuente
de cada clase, así que el número de cambios es n menos la suma de esas
frecuencias.

Los divisores se prueban desde el menor, y el primero que necesita como
mucho k cambios es la respuesta, rellenando cada clase con su letra más
frecuente. Ese tambor no puede tener un periodo menor d′: sería entonces
un tambor con periodo d′ a no más de k cambios, y d′ se habría aceptado
antes. Contar las letras cuesta O(n) por divisor, y n ≤ 10⁵ tiene a lo
sumo 128 divisores.

Ejemplo propio 1 usa clasesay,xb,cz para d=3;elegir a,b,c daabcabc con tres cambios. Seis letras distintas requieren cinco para d=1 y cuatro para d=2, así que 3 es óptimo. Ejemplo 2 abaa cambia una a aaaa; ejemplo 3 aaba con cero cambios conserva periodo circular 4.

τ(n) es el NÚMERO DE DIVISORES POSITIVOS (antesd(n)),I bytes de entrada. Tiempo completo O(I+n*τ(n)) para alfabeto FIJO 26, incluyendo enteros candidatos, reconstrucción y salida. Por divisor O(n+26 d); Python set/count puede recorrer cada clase hasta 26 veces, aún O(26 n). Criba completa independiente verifica max τ(n)=128 para TODOS n≤100000, incluyendo 83160, cota de trabajo sin garantía temporal del juez.

Bases C++/Go/Java/Rust retienen 26 d contadores enteros,d letras elegidas,n entrada/salida:espacio auxiliar vivo O(26 n+n), Rust además entrada completaO(I). Python básico no tiene matriz 26 d:entrada completa, segmentos por paso, conjuntos, d caracteres y repetición de salida, pico O(I+n). Go/Rust optimizados TAMBIÉN retienen entrada COMPLETA ReadAll/String, sin flujo, más patrónn/2 y búferes acotados:O(I+n+26). Java optimizado usa n bytes tambor,n/2 patrón,26 contadores y flujos acotados:O(n+26). Python optimizado retiene entrada byte completa,patrónn/2,segmento temporal y repetición, pico O(I+n) con temporales.

C++ optimizado reserva realmente drum[100001],pattern[50000],26 contadores:O(MAX_LENGTH+26) para MAX_LENGTH=100000 fijo, O(n) al escalar la cota, no asignación real O(d) por divisor pequeño. Todo divisor propio≤n/2 cabe; n=1 evita reparación e imprime original. Reutilizar contadores no da espacio constante al PROGRAMA completo. Diez fuentes Accepted, comentarios y cinco bases intactos.

## Soluciones optimizadas

Optimizada nativa reutiliza 26 contadores por clase en vez de 26 d juntos. Ediciones de clases terminadas son no negativas:descartar divisor si acumulado>k. Solo reparar divisores propios≤n/2; sin ninguno factible, n y cadena ORIGINAL siempre sirven. Reconstruir el primer divisor factible no puede tener menor periodo fundamental, pues ese divisor menor ya habría sido factible. Empates de letra más frecuente son válidos.

C++ imprime trozos del patrón directamente. Go usa ioutil.ReadAll,segmento de entrada,patrón reutilizable de media longitud y bufio.Writer; Rust mantiene String,segmentos byte,26 u 32 y BufWriter. Java usa BufferedInputStream,arreglos byte y BufferedOutputStream. Python optimizado usa segmentos BYTE por paso,atajo clase constante y byte-string count frente a Unicode básico; aún reserva la repetición de salida completa. Cambian memoria,constantes,rechazo temprano,no O(I+n*τ(n)).

Pares Accepted:C++0.046 s/10404 KB →0.031 s/264 KB; Go 0.203 s/51504 KB →0.031 s/1360 KB; Java 0.156 s/15172 KB →0.109 s/680 KB; Python 1.375 s/2528 KB →1.046 s/924 KB; Rust 0.109 s/20756 KB →0.031 s/368 KB. Cada ID de tabla conserva su pareja; las observaciones no prueban aceleración causal universal.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md):top 10 O top 15% ordinario en toda familia,empates compartidos,porcentajes arriba. Con 1–10 rivales del compilador EXACTO,referencia 1/2/3 más 15% y al menos un tick mostrado SUSTITUYE puestos. Memoria NUESTRA<1024 KB omite memoria; si no,AMBAS. Excluir nuestro autor y tiempos ajenos<0.015 s ANTES de elegir cohorte; suelo solo para nuestros tiempos menores. Sin regla aparte de primer puesto,30% de mejora,ID/fecha o muestra vacía.

Go SÍ tiene UN rival exacto 1.14,#10539065,0.156 s/2472 KB,límites 0.17940 s/2842.80 KB; optimizado 0.031 s/1360 KB cumple AMBAS,básico 0.203 s/51504 KB falla. Java:CINCO exactos 1.8,TERCERO#9358566,0.218 s/12248 KB,límites 0.25070 s/14085.20 KB;base 0.156 s/15172 KB falla memoria,optimizado 680 KB solo tiempo cumple. C++ optimizado 264 KB tiempo 2/42 cumple;base 10404 KB tiempo 8/42 cumple pero memoria 31/42 falla. Python optimizado 924 KB solo tiempo 3/21;base 2528 KB tiempo 5/21 y memoria 7/21 cumple AMBAS,ya cubre rápidos sin copia. Se elimina viejo segundo-puesto/ahorro de memoria.

Rust no tiene NINGÚN rival ni en compiladores antiguos:ranking numérico DESCONOCIDO,no fallo probado ni primer puesto inventado. Optimizado elegido tiene Accepted exacto#11317237,0.031 s/368 KB y aprobación cualitativa vinculada al código frente a C++ optimizado exacto#11317091; contrato completo actual revalidado individualmente en registro privado. Estrella existente se conserva por comparación numérica pendiente,sin afirmar incumplimiento de umbral conocido. Base Rust queda didáctica,código y pares métricos intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2146_strings.cpp](2146_strings.cpp) | G++ 13.2 x64 | strings | O(I+n*τ(n)) | AC | 0.046 s | 10404 KB | 11318161 |
| [2146_strings.go](2146_strings.go) | Go 1.14 x64 | strings | O(I+n*τ(n)) | AC | 0.203 s | 51504 KB | 11322045 |
| [2146_strings.java](2146_strings.java) | Java 1.8 | strings | O(I+n*τ(n)) | AC | 0.156 s | 15172 KB | 11318171 |
| [2146_strings.py](2146_strings.py) | Python 3.12 x64 | strings | O(I+n*τ(n)) | AC | 1.375 s | 2528 KB | 11322046 |
| [2146_strings.rs](2146_strings.rs) | Rust 1.75 x64 | strings | O(I+n*τ(n)) | AC | 0.109 s | 20756 KB | 11322048 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2146_strings_optimized.cpp](2146_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(I+n*τ(n)) | AC | 0.031 s | 264 KB | 11317091 |
| [2146_strings_optimized.go](2146_strings_optimized.go) | Go 1.14 x64 | strings | O(I+n*τ(n)) | AC | 0.031 s | 1360 KB | 11317238 |
| [2146_strings_optimized.java](2146_strings_optimized.java) | Java 1.8 | strings | O(I+n*τ(n)) | AC | 0.109 s | 680 KB | 11317242 |
| [2146_strings_optimized.py](2146_strings_optimized.py) | Python 3.12 x64 | strings | O(I+n*τ(n)) | AC | 1.046 s | 924 KB | 11317245 |
| [2146_strings_optimized.rs](2146_strings_optimized.rs) \* | Rust 1.75 x64 | strings | O(I+n*τ(n)) | AC | 0.031 s | 368 KB | 11317237 |

\* Rust no tiene muestra ajena:objetivo numérico desconocido. Optimizado con aprobación cualitativa vinculada al código; se conserva marca sin afirmar fallo numérico.
