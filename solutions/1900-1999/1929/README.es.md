# 1929. Un trío distinguido y equipos restantes factibles

[Timus 1929](https://acm.timus.ru/problem.aspx?space=1&num=1929) · dificultad 385 · combinatorics

Problema de Olga Soboleva, preparado por Kirill Devyatkin; concurso regional por equipos de programación de los Urales 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

De n personas, m son especiales. Cada equipo debe tener tres personas
y al menos una especial. Contar los equipos sin orden que contienen
a la persona 1 y permiten dividir a TODAS las demás en equipos válidos.
Cada equipo elegido cuenta una vez, sin importar cuántas particiones
restantes existan. Límites: 1 segundo, 64 MB.

## Entrada

Primera línea: n,m, con 6≤n≤999, n divisible por 3 y 1≤m≤n.
La segunda enumera los m identificadores especiales distintos, entre
1 y n, en cualquier orden. La persona 1 puede ser especial o no.

## Salida

Un entero: número de equipos factibles que contienen a la persona 1.

## Evaluación

Comparación exacta de un token entero.

## Ejemplos

```
9 3
9 1 4
```

```
15
```

## Solución

Sea h=1 si la persona 1 es especial, y h=0 en caso contrario. Entre
posibles acompañantes hay S=m−h especiales y U=n−m−(1−h) ordinarios.
Enumerar r=0,1,2, el número de acompañantes especiales. Se retiran
h+r especiales y el equipo elegido exige h+r≥1. Quedan t=n/3−1
equipos, que pueden formarse exactamente cuando m−h−r≥t.

La condición es necesaria porque cada equipo restante necesita una
persona especial distinta. Para suficiencia, asignar una distinta a
cada equipo. Quedan exactamente 2 t personas para 2 t plazas vacías;
llenarlas arbitrariamente, incluso con especiales adicionales.
No existen otras restricciones.

Un r factible contribuye C(S,r)·C(U,2−r). Las selecciones imposibles
aportan cero; C(a,0)=1, C(a,1)=a, C(a,2)=a(a−1)/2. Los tres casos
son disjuntos y cubren cada pareja sin orden exactamente una vez.
Su suma es, por tanto, la cantidad solicitada.

Con números canónicos de longitud acotada, lecturaO(m) y cálculoO(1).
Las cotas precisas de L bytes/token B aparecen abajo; Python y Rust básico
retienen entrada, a diferencia de las alternativas incrementales.

El equipo seleccionado también necesita alguien especial. Restar a la
persona 1 de la categoría correcta; no contar orden ni asignaciones de
roles. Los equipos restantes necesitan al menos una especial, no
exactamente una. Si m<n/3, el resultado es cero; con m=n/3 cada equipo
tiene exactamente una, ya cubierto por la fórmula. C(0,0)=1.
Solo importa si 1 es especial. Sin campos posteriores relevantes se puede dejar de analizar al encontrarlo. Bases C++/Go/Java aún leen toda la lista; Rust básico guarda la entrada completa antes de buscar tokens.

## Soluciones optimizadas

Java optimizado. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a Java básico: tiempo 0.125 s → 0.093 s; memoria 2 368 KB → 492 KB.

Go y Rust leen los identificadores especiales hasta encontrar a la persona uno o terminar la lista. Conservan solo esa bandera y suman directamente los casos factibles con cero, uno o dos compañeros especiales. La terna debe contener alguien especial y dejar uno por cada equipo restante. No se guarda un conjunto de identificadores ni una lista de ternas. Go usa búferes fijos y los descriptores estándar directamente, reintenta llamadas interrumpidas y completa las escrituras parciales.

Bases legibles C++/Python cubren también rápido sin copias: C++ solo tiempo, Python comparación pequeña del intérprete exacto también solo tiempo. Java sencillo falla métricas y queda didáctico; Java optimizado DISTINTO aporta cobertura rápida. Bases Java/Python no son objetivos de optimización y no llevan asteriscos. Rust optimizado tiene clasificación numérica desconocida y una aprobación cualitativa separada ligada al código exacto.

## Notas por lenguaje

Tres clases disjuntas cuentan ternas sin orden, no roles ni particiones restantes. Reservar un especial por equipo y llenar arbitrariamente otras 2 t plazas prueba suficiencia. n<=999 implica respuesta≤C(998,2)=497503, numerador≤995006 y producto mixto≤249001, seguros 32 bits. Categoría vacía aporta 0;C(0,0)=1 es necesario.

Con L bytes tiempo peor O(L), aritméticaO(1). C++ base incremental, Go revisado guarda tokenB y bufio fijo, no mIDs; Scanner Java cota conservadora O(L). Python tokens/valoresO(L+m), Rust básicoString completoO(L). Go rápido 64 bytesentrada/8 salida/6 dígitos:497503+salto necesita 7 bytes. Java rápido 1024 bytes/nextLong-nextInt activo sin token, auxiliarescached/string/locale retenidos no llamados. Rust rápido lockstdin/bytes, termina análisis al 1;take_while consume separador. RápidasO(1)estado y parada anticipada segura sin campos posteriores. Rust básico busca temprano DESPUÉS de almacenar toda entrada, no es lectura incremental.

La versión legible de Go analiza cadenas numéricas con strconv.Atoi para conservar la interpretación decimal de los ceros iniciales. La lectura entera anterior con fmt.Fscan podía inferir octal: el ejemplo propio de 9 personas, 3 especiales e identificadores 9, 1, 4 daba 0 en vez de 15 al añadir ceros iniciales. Se conserva el algoritmo combinatorio de tres casos. La tabla contiene el Accepted ligado al código actual; la implementación corregida ya se ha reenviado.

[Política común](../../../docs/RATING_CRITERIA.md): top diez/top 15% todas;1..10 rivales EXACTOS cambian puestos por referencia y paso. Ajenos ESTRICTAMENTE bajo 0.015 s EXCLUIDOS ANTES de grupos; solo propio menor se fija en 0.015. Empates comparten rango; memoria propia estrictamente bajo 1024 KB solo tiempo. Discusión 18 noviembre histórica; abajo grupos completos guardados. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md). La memoria estrictamente inferior a 1024 KB queda exenta; en otro caso se comparan ambas métricas. Las muestras pequeñas del mismo compilador usan la referencia designada y el límite temporal con tick. Una base admisible cubre su familia sin duplicados.

C++ 18 actuales tras 35 exclusiones, base 1/19 solo tiempo 392 KB cubre ambosroles. Java 24, base 15/25 y memoria 17/25 fallan, optimizado 2/25 pasa solo tiempo 492 KB. Python 14 actuales(5 CPython 3.12/9 PyPy): CINCOEXACTOS CPython eligen TERCERO ,0.093 s/408 KB, límite 0.109 s; propia 0.078 s/492 KBpasa SOLOtiempo. Descriptivos 1/15 y 4/15 no sustituyen referencia. Go CEROactuales 1.14 recurre explícitamente a ÚNICOANTIGUOGo 1.3:base 2/2 ambas métricas pasa top diez ordinario, rápido 1/2 solo tiempo 284 KB; no es grupo exacto pequeño. Rust CEROajenos todasversiones, numéricamente desconocido; rápido intacto aprobado cualitativamente. Versiones didácticas y parejas medidas conservadas, sin rangos inventados.

Ejemplo propio 9/3 IDs 9,1,4 tiene 15 equipos:1 elige dos de seis ordinarios, dejando dos especiales para otros dos equipos. Oráculo enumera parejas reales y en pequeño particiona recursivamente TODAS las personas restantes en ternas. El caso máximo contiene cadaID 1..999 una vez y 497503 equipos factibles. Nuevo 32 prueba cerosdecimales/ID 1último. Tokens textuales con espacios flexibles, otras grafías numéricas/extra no coinciden.

Accepted; sin envíos ajenos Rust en ninguna versión antigua o actual. Meta numérica DESCONOCIDA, no fallo confirmado. Revisión cualitativa ligada a fuentes aprueba Rust incremental intacto frente a C++ Accepted, sin asignar rango numérico.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1929_combinatorics.cpp](1929_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(L) input time, O(1) counting; O(1) space | AC | 0.015 s | 392 KB | 11291652 |
| [1929_combinatorics.go](1929_combinatorics.go) | Go 1.14 x64 | combinatorics | O(L) input time, O(1) counting; O(B) space | AC | 0.031 s | 1096 KB | 11333303 |
| [1929_combinatorics.java](1929_combinatorics.java) | Java 1.8 | combinatorics | O(L) input time, O(1) counting; O(L) space | AC | 0.125 s | 2368 KB | 11325555 |
| [1929_combinatorics.py](1929_combinatorics.py) | Python 3.12 x64 | combinatorics | O(L) input time, O(1) counting; O(L+m) space | AC | 0.078 s | 492 KB | 11291667 |
| [1929_combinatorics.rs](1929_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(L) input time, O(1) counting; O(L) space | AC | 0.046 s | 240 KB | 11291675 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1929_combinatorics_optimized.go](1929_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(L) input time, O(1) counting; O(1) space | AC | 0.015 s | 284 KB | 11311216 |
| [1929_combinatorics_optimized.rs](1929_combinatorics_optimized.rs) | Rust 1.75 x64 | combinatorics | O(L) input time, O(1) counting; O(1) space | AC | 0.015 s | 216 KB | 11310802 |
| [1929_combinatorics_optimized.java](1929_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(L) input time, O(1) counting; O(1) space | AC | 0.093 s | 492 KB | 11324810 |
