# 1728. La maldición de Team.GOV

[Timus 1728](https://acm.timus.ru/problem.aspx?space=1&num=1728) · dificultad 524 · implementation

Problema original de Eugene Kurpilyansky (idea de Mikhail Rubinchik), del Concurso Regional de Programación por Equipos de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

Efremov y Kantorov eligen a un tercer miembro de una lista de
candidatos. La fuerza de un equipo es la suma de las puntuaciones de
sus miembros. Si el equipo elegido ya jugó en algún torneo anterior,
Efremov no acude; si el equipo sin él también jugó, queda
descalificado. Elegir al candidato que da el equipo más fuerte que
juega, o indicar que toda elección acaba en descalificación.

## Entrada

Primero entero n,1≤n≤100. Cada una de n líneas históricas indica tamaño entero1..3 y apellidos distintos ordenados alfabéticamente. Apellido no vacío de1..50 letras latinas mayúsculas/minúsculas, sensible al caso. Formaciones históricas distintas; todas incluyen Kantorov y ternas también Efremov. Después ratings enteros re,rk en1..666, entero m en1..100, luego m pares apellido/rating1..666. Candidatos distintos, excluyen Efremov/Kantorov y pueden aparecer en historia.

## Salida

`Win` y un candidato que da el equipo más fuerte, o `Fail`. Se acepta
cualquier candidato óptimo.

## Evaluación

Comprobador semántico calcula óptimos desde entrada, sin leer salida esperada. Sin elegibles, exactamente token Fail; si no, exactamente Win y apellido de máxima fuerza final. Distingue caso, acepta empates y blancos/saltos arbitrarios, rechaza tokens extra/ausentes, sin tolerancia numérica. Primer ejemplo descalifica Alba, Brin queda150+10=160 y Cato/Dara100+10+60=170, ambos válidos. Segundo descalifica único candidato.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
3 Alba Efremov Kantorov
2 Alba Kantorov
3 Brin Efremov Kantorov
1 Kantorov
100 10
4
Alba 666
Brin 150
Cato 60
Dara 60
```

Salida:

```
Win
Cato
```

### Ejemplo 2

Entrada:

```
2
3 Efremov Kantorov Zed
2 Kantorov Zed
99 2
1
Zed 1
```

Salida:

```
Fail
```

## Solución

Primero formar{Efremov,Kantorov,c}. Sin terna histórica nadie se retira, fuerza re+rk+r aunque pareja apareciera. Solo una terna repetida retira Efremov; entonces repetir{Kantorov,c} descalifica, si no fuerza rk+r. Escanear máximos, fuerza≤1998. Kantorov solo y pareja Efremov/Kantorov no importan, candidatos excluyen ambos permanentes.

C++/Go/Rust de dos conjuntos aprovechan Kantorov en toda historia y Efremov en ternas: cada registro relevante aporta un apellido a full o pairs. Claves completas antiguas difieren: C++ set ordenado de vectores de nombres ordenados; Go/Java cadenas ordenadas unidas por espacios como hash keys; Rust HashSet de vectores ordenados de strings propios. Python set de frozensets sin ordenar; variante exit conserva algoritmo. Java rápido cambia a mapa apellido→bits pareja/terna, no solo parser más rápido de claves completas.

L≤50 longitud, I bytes físicos, U≤n nombres no permanentes retenidos. Hash esperadoO((n+m)L) incluye hash/comparación;O(n+m) tomaL/clave hasta tres nombres constantes. Sin garantía contra colisiones, cota conservadoraO(n(n+m)L). C++ ordenado peorO((n+m)L log(n+1)) de comparación. HistoriaO(nL); Python/Rust de lectura completa retienen entrada/tokens candidatos, totalO(I+nL). Otros lectores procesan candidatos uno a uno con scratchO(L), más contenedores/búferes. Apellido de salida≤L letras.

## Soluciones optimizadas

Go rápido conserva dos maps, entrada recargable512bytes, token50 y salida55(Win
+nombre+
). Nombre legal50 cabe exacto, copias String inmutables; candidatos streaming, completa escrituras parciales y reintenta EINTR. Rust rápido flags en256slots abiertos, como máximo100apellidos históricos, siempre hay libre. Con hashFNV igual compara longitud/bytes completos, colisiones no confunden identidad. C=256 da cota deterministaO(CL), no constante sin colisiones; tablaO(CL) fija incluso entrada mínima. Solo candidatos se consultan, no insertan.

Java rápido flags por apellido, entrada256bytes, scratchASCII bytes/chars reutilizado y String keys copiados inmutables. Pareja Efremov/Kantorov puede crear flag irrelevanteEfremov, no afecta al excluirlo de candidatos. UTF-8 noASCII fuera del dominio legal latino. Python rápido conserva núcleo frozenset, flushstdout/stderr y os._exit en proceso independiente: cierre cambia, no matemática/asintótica, sin promesa portable de rapidez.

Pares Accepted intactos:C++original0.015 s/460KB frente conjuntos0.015 s/204KB,256KBmenos/tiempoempatado. Go completo0.031 s/1156KB→conjuntos0.031 s/952KB→rápido0.031 s/320KB,tiemposidénticos. Java base0.140 s/2172KB→#11327746a0.093 s/508KB,1664KBmenos; anterior#11324823a0.125 s/928KB es parhistórico separado. Java actual0.093/508 tiene tiempo2/19/memoria3/19; bajo1024KB solo tiempo, sin estrella de primerpuesto. Python0.109 s/548KB→0.078 s/824KB usa276KBmás con tiempo medido menor. Rust conjuntos0.031 s/420KB→rápido0.031 s/60KB,360KBmenos/tiempoidéntico. Bases y otros Accepted distintos quedan.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md),sin primerpuesto ni30%ganancia para admisión; ajenos<0.015 s excluidos,no recortados. C++ambos<1024KB solo tiempo1/37 cumplen. Java base2172KB ambas15/19 falla top10/15%,rápido508KB solo tiempo2/19 cumple. CPython4exactos(10familiaactual),tercero#11152258(.078s/944KB) límite.093s;ambos<1024KB solo tiempo:base.109falla,rápido.078cumple. Bases quedan por claridad,distintosrápidos cubrenJava/Python,no bases. Rust0actual recurre a unoRust1.45,todos top10ordinarios cumplen/todos<1024KB solo tiempo. Go sin rivales aun fallback es numéricamente desconocido; su rápidoAcceptedexacto intacto tiene aprobación cualitativa individual revalidada contra C++ intacto en registroprivado. Conservar estrellaGo por desconocido,no fallomedido. Fuentes/pares intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1728_hashing.cpp](1728_hashing.cpp) | G++ 13.2 x64 | hashing | Expected O((n + m)L) | AC | 0.015 s | 204 KB | 11315520 |
| [1728_hashing.go](1728_hashing.go) | Go 1.14 x64 | hashing | Expected O((n + m)L) | AC | 0.031 s | 952 KB | 11315664 |
| [1728_implementation.java](1728_implementation.java) | Java 1.8 | implementation | Expected O((n + m)L) | AC | 0.140 s | 2172 KB | 11289394 |
| [1728_implementation.py](1728_implementation.py) | Python 3.12 x64 | implementation | Expected O((n + m)L) | AC | 0.109 s | 548 KB | 11289392 |
| [1728_hashing.rs](1728_hashing.rs) | Rust 1.75 x64 | hashing | Expected O((n + m)L) | AC | 0.031 s | 420 KB | 11315666 |

### Otros enfoques Accepted

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1728_implementation.cpp](1728_implementation.cpp) | G++ 13.2 x64 | implementation | O((n + m)L log(n+1)) | AC | 0.015 s | 460 KB | 11325579 |
| [1728_implementation.go](1728_implementation.go) | Go 1.14 x64 | implementation | Expected O((n + m)L) | AC | 0.031 s | 1156 KB | 11289390 |
| [1728_implementation.rs](1728_implementation.rs) | Rust 1.75 x64 | implementation | Expected O((n + m)L) | AC | 0.046 s | 464 KB | 11289397 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1728_hashing_optimized.go](1728_hashing_optimized.go) \* | Go 1.14 x64 | hashing | Expected O((n + m)L) | AC | 0.031 s | 320 KB | 11315884 |
| [1728_hashing_optimized.rs](1728_hashing_optimized.rs) | Rust 1.75 x64 | hashing | O((n + m)CL), C=256 | AC | 0.031 s | 60 KB | 11315888 |
| [1728_implementation_optimized.java](1728_implementation_optimized.java) | Java 1.8 | implementation | Expected O((n + m)L) | AC | 0.093 s | 508 KB | 11327746 |
| [1728_implementation_optimized.py](1728_implementation_optimized.py) | Python 3.12 x64 | implementation | Expected O((n + m)L) | AC | 0.078 s | 824 KB | 11328591 |

\* Accepted; Go sin referencia numérica apta. Aprobación cualitativa vinculada a fuente aparte; marcaGo previa conservada.
