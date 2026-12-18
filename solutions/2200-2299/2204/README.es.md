# 2204. Elegir fechas de examen que bloqueen el menor número de viajes

[Timus 2204](https://acm.timus.ru/problem.aspx?space=1&num=2204) · dificultad 640 · dp, two_pointers

Problema original de Ivan Kogut, de la Olimpiada Universitario-Académica de Informática 2022.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada uno de n exámenes se puede hacer en uno de dos rangos de días, y
los exámenes van en orden sin solaparse. Hay m viajes disjuntos, también
en orden. Un viaje se pierde si comparte un día con un rango de examen
elegido. Elegir los rangos para conservar el mayor número de viajes. Los
límites son 1 segundo y 256 MB.

## Entrada

Primera línea enterosn,m,1≤n,m≤100000; n líneas flᵢ frᵢ slᵢ srᵢ,1≤flᵢ≤frᵢ<slᵢ≤srᵢ≤10⁹ y srᵢ<flᵢ₊₁. AMBAS opciones de todo examen están globalmente ordenadas/disjuntas,primera antes de segunda. Luego m líneas lⱼ rⱼ,1≤lⱼ≤rⱼ≤10⁹ y rⱼ<lⱼ₊₁. Extremos INCLUSIVOS,un día común cancela viaje. Elegir exactamente una alternativa completa por examen;orden/compatibilidad ya garantizados,sin ordenar.

## Salida

El mayor número de viajes conservados.

## Evaluación

Manifiesto exact:run_tests.py compara cadenas completas tras rstrip() en ambas. Solo blancos finales ignorados,no iniciales,ceros iniciales,signo más,fracciones ni tokens extra. Imprimir máximo único de viajes conservados como entero.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 5
2 2 4 4
10 10 12 12
1 1
3 3
10 10
12 12
20 20
```

Salida:

```
4
```

## Solución

Se minimiza en su lugar el número de viajes perdidos. Los viajes que
tocan un rango de días forman un bloque contiguo de los viajes
ordenados, hallado con dos punteros que solo avanzan, porque los rangos
vienen en orden creciente.

La DP guarda, para cada opción del examen actual, el menor número de
viajes perdidos hasta ahora y el índice del último viaje que bloquea esa
opción. El único solapamiento entre exámenes consecutivos es un viaje
largo que toca ambos rangos elegidos: solo puede ser el último viaje
bloqueado por el rango anterior y el primero bloqueado por el
siguiente. Así, si una opción bloquea c viajes, su coste es c más el
mejor de los dos costes anteriores, cada uno reducido en uno si su
último viaje bloqueado es el primero de esta opción. Un viaje que abarca
tres exámenes también toca el del medio, así que se resta en cada paso y
se cuenta una sola vez.

Desigualdades permiten avanzar los MISMOS dos punteros por ambas opciones,aunque se elija una. Omitir viaje solo si extremo derecho<izquierdo del examen;extender bloque mientras izquierdo del viaje≤derecho del examen,conservando contacto de extremos.

Dos exámenes separados comparten como máximo un viaje disjunto,último del anterior/primero del actual. Si viene de examen aún más antiguo,cubre toda opción intermedia elegida:el examen previo no puede tener bloque vacío para ese viaje. Bastan dos costes previos e identidad del último viaje;vacío reinicia identidad con seguridad. Las ocho versiones YA conservan dos opciones,no una tablaDP grande. Compartido implica al menos una cancelación previa,restar1 seguro también con unsignedRust;respuesta[0,m].

I bytes entrada,tiempo completoO(I+n+m),DP O(1),extremosO(n+m). C++ flujo en paresint,Java ya cuatro arreglosint compactos/lector65536 bytes,ambosO(n+m)+búferes. Go base conserva ioutil.ReadAll y paresint de máquina,Rust bytes completos/cuatrousize,Python enteros completos/copias de extremos:estos tresO(I+n+m). Única salida longitud acotada.

Ejemplo propio:primer examen día2o4,segundo10o12. Viajes1,3,20 siempre libres,segundo cancela exactamente uno de10/12,quedan cuatro de cinco. Datos distintos al original,prueba extremos inclusivos.

## Soluciones optimizadas

Todas versiones MISMO algoritmo lineal dos punteros yDP doble. Optimizadas cambian retención de entrada/tipos de extremos,no cantidad de estados.

Go sustituye ioutil.ReadAll y paresint64 en x64 aceptado por lectura de bytes con búfer/paresuint32. Rust sustituye Vec<u8> completo/cuatrousize por lector16384 bytes/Vec<(u32,u32)>. Días≤10⁹ caben32 bits,2n≤200000 seguro. Ambas retienen2n alternativas y m viajes,O(n+m)+lectores,no memoria total constante.

Python array("I") para4n campos y dos arreglosm de viajes,en lugar de listas enteras. main itera tokens POR LÍNEA,no read().split() completo. W bytes de línea máxima,picoO(n+m+W) incluye línea/split;líneas canónicas tienen cuatro/dos enteros acotados. Línea reformateada arbitraria podría darW=I,no búfer constante independiente de entrada. Ambos advance leen costesDP VIEJOS;segundo RHS termina antes de asignar cost_b,luego se asigna cost_a. Orden global justifica punteros entre opciones.

ParesAccepted intactos:Python base#11322486 0.562s/62936KB,optimizado#11318457 0.578s/5308KB;Rust base#11322492 0.031s/13984KB,optimizado#11318466 0.046s/2416KB;Go base#11322481 0.031s/20324KB,optimizado#11322475 0.078s/3348KB. Ahorro medido acompaña tiempos mayores,no aceleración portable probada. Cinco bases,comentarios y ocho fuentes preservados.

## Notas por lenguaje

[Criterios compartidos](../../RATING_CRITERIA.md):top10 O top15%,empates/porcentaje arriba;1–10 rivales del compiladorEXACTO sustituyen puestos con referencia primera/segunda/tercera,15% y mínimo un tick mostrado. Memoria propia<1024KB omitida;si no,AMBAS. Excluir autor propio/tiempos ajenos<0.015s antes de cohorte,suelo solo a nuestros tiempos menores. Sin primer puesto,mejora30% ni admisión sin rivales.

C++ base2280KB cumple AMBAS tiempo3/44/memoria1/44. Java DOS exactos1.8,SEGUNDO#11176948,límites0.89815s/78558.80KB,base0.125s/2916KB cumple AMBAS. Python UN exactoCPython3.12,#11205137,límites0.96945s/42113.00KB:base0.562s/62936KB falla memoria,optimizado0.578s/5308KB cumple AMBAS. Rust UN exacto1.75,#11146531,límites0.17940s/4880.60KB:base0.031s/13984KB falla memoria,optimizado0.046s/2416KB cumple AMBAS.

Go CERO rivales en todas versiones del caché completo,numérico DESCONOCIDO. BaseGo#11322481 intacta tiene revalidación cualitativa individual independiente frente a C++base#11322394 intacta bajo contrato actual completo. La revisión anterior asistida por modelo se conserva literalmente como evidencia histórica. EstrellaGo optimizada permanece como numérico desconocido,no fallo conocido ni puesto inventado. Base apta no necesita copia. ParesAcceptedID/compilador/tiempo/memoria intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2204_dp_two_pointers.cpp](2204_dp_two_pointers.cpp) | G++ 13.2 x64 | dp, two_pointers | O(I+n+m) | AC | 0.109 s | 2280 KB | 11322394 |
| [2204_dp_two_pointers.go](2204_dp_two_pointers.go) | Go 1.14 x64 | dp, two_pointers | O(I+n+m) | AC | 0.031 s | 20324 KB | 11322481 |
| [2204_dp_two_pointers.java](2204_dp_two_pointers.java) | Java 1.8 | dp, two_pointers | O(I+n+m) | AC | 0.125 s | 2916 KB | 11322461 |
| [2204_dp_two_pointers.py](2204_dp_two_pointers.py) | Python 3.12 x64 | dp, two_pointers | O(I+n+m) | AC | 0.562 s | 62936 KB | 11322486 |
| [2204_dp_two_pointers.rs](2204_dp_two_pointers.rs) | Rust 1.75 x64 | dp, two_pointers | O(I+n+m) | AC | 0.031 s | 13984 KB | 11322492 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2204_dp_two_pointers_optimized.py](2204_dp_two_pointers_optimized.py) | Python 3.12 x64 | dp, two_pointers | O(I+n+m) | AC | 0.578 s | 5308 KB | 11318457 |
| [2204_dp_two_pointers_optimized.rs](2204_dp_two_pointers_optimized.rs) | Rust 1.75 x64 | dp, two_pointers | O(I+n+m) | AC | 0.046 s | 2416 KB | 11318466 |
| [2204_dp_two_pointers_optimized.go](2204_dp_two_pointers_optimized.go) \* | Go 1.14 x64 | dp, two_pointers | O(I+n+m) | AC | 0.078 s | 3348 KB | 11322475 |

\* Go optimizado tiene Accepted pero clasificación numérica desconocida por falta de rivales en caché completo. Marcador conservado; base Go revisada por separado cubre evaluación cualitativa.
