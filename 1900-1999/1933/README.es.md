# 1933. Una matriz de emparejamientos con participantes impares

[Timus 1933](https://acm.timus.ru/problem.aspx?space=1&num=1933) · difficulty 408 · constructive

Original problem from Open Ural FU Championship 2012 | by Alexander Ipatov (prepared by Oleg Dolgorukov).

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Hay R=2n+1 participantes y R rondas. Cada ronda asigna n parejas disjuntas
y una persona sin pareja como responsable. No se repite ninguna pareja
y cada participante dirige exactamente una vez. Construir una matriz
simétrica que indique la ronda asignada a cada pareja.
Límites: 1 segundo, 64 MB.

## Entrada

Un entero n, 1≤n≤100.

## Salida

R líneas de R enteros entre 0 y R. La diagonal es cero. La entrada
fuera de diagonal (i,j) indica la ronda 1..R en que i y j colaboran.
Hay nR=C(R,2) plazas totales; sin repeticiones, cada pareja aparece
exactamente una vez. Sirve cualquier calendario con todas las propiedades.

## Evaluación

checker.py lee R² enteros y verifica diagonal, rangos, simetría, n parejas
disjuntas por ronda, una única persona responsable por ronda y responsables
distintos. Acepta otros calendarios válidos, incluidos cambios de etiquetas
de rondas y permutaciones de participantes.

## Ejemplos

```
2
```

```
0 2 4 1 3
2 0 1 3 5
4 1 0 5 2
1 3 5 0 4
3 5 2 4 0
```

## Solución

Usar índices i,j desde cero. Poner 0 en la diagonal y
A[i][j]=((i+j+R−1) mod R)+1 fuera de ella. Sumar R mantiene la expresión
no negativa en todos los lenguajes. Simetría y rango son inmediatos.

Fijar participante i. Al recorrer todos los R valores de j, la fórmula
da cada etiqueta de ronda una vez. Excluir j=i deja etiquetas distintas
para todos los acompañantes reales y omite solo
L_i=((2 i+R−1) mod R)+1. Como R es impar, multiplicar por 2 es invertible
módulo R. Las etiquetas omitidas L_i son, por tanto, distintas, también
si R es compuesto. Cada ronda tiene una sola persona ausente; todas
las demás aparecen una vez, y la simetría las agrupa en n parejas.
La ausente dirige. Cada persona falta en una ronda y estas rondas son
distintas, así que cada una dirige exactamente una vez. Cada pareja
sin orden recibe una sola etiqueta y no puede repetirse.
Esto demuestra toda la construcción.

O(n²) tiempo, igual al número de entradas que se deben imprimir.
Estas implementaciones guardan la matriz completa, con O(n²) espacio
incluido el posible búfer de salida.

Basta que R sea impar, no tiene que ser primo. Solo la diagonal lleva
ceros; ambas entradas simétricas deben dar la misma ronda. Tener una
persona responsable por ronda no basta sin que cada participante dirija
una vez. Reetiquetar rondas o participantes cambia la matriz manteniendo
su validez; comprobar propiedades en vez de igualdad textual.

## Soluciones optimizadas

C++/Go/Rust emiten la construcción modular sin matriz. Fila i empieza en i (0 pasaR), incrementa con vuelta tras CADAcolumna, incluso diagonal 0. Trabajo de salida Theta(n^2). C++ reutiliza buffer FIJO 804 bytes;Go misma capacidad 804/bufio y tokenScannerB;Rust BufWriter acotado pero conserva TODOString de entradaL. Con n canónico 1..3 dígitos/n<=100 estadoO(1), texto general C++O(1),GoO(B),RustO(L). Parejas históricas:C++ 0.015 s/492 KB→0.015 s/104 KB;Go 0.031 s/1836 KB→0.031 s/912 KB;Rust 0.031 s/640 KB→0.031 s/232 KB. Tiempos mostrados iguales, memoria menor: no prueba aceleración. BaseGo histórica antes de corrección de entrada abajo.

Los MISMOS archivos simples Java/Python cubren rápido sin copias. Java 32 actuales:tiempo 10/33 y memoria 8/33 pasan TOP 10 AMBAS;top 15%corte 5 solo fallaría. Python seisEXACTOSCPython 3.12 entre 11 actuales(cincoPyPy),TERCERO #11044619,0.093 s/2680 KB,límite 0.109 s. Propia 0.093 s/700 KBpasa SOLOtiempo por memoria estrictamente bajo 1024 KB,no por puestos ordinarios 2/12 y 1/12. Bases Java/Python no se marcan como objetivos de optimización. RápidasGo/Rustconservan estrellas numéricas DESCONOCIDAS y aprobaciones cualitativas aparte,no fallo numérico.

## Notas por lenguaje

Todas bases guardan matrizR=2 n+1;Java/Rustademás String completo de salida. Python une una fila pero conserva matriz y entrada completa. Etiquetas<=201 hasta 3 dígitos,matriz/salidaO(n^2). Lbytes/Btokenmáximo:baseC++O(n^2),Go revisadoO(n^2+B),Java conservadorO(L+n^2),Python/RustO(L+n^2). TiempoO(L+n^2). Rápidasreducen almacenamiento,no elementos necesarios. R<=201,i+j+R-1<=600 seguros.

Fila<=3 Rdígitos+(R-1)espacios+salto=4 R<=804 bytes. C++to_chars tiene capacidad para campo/salto final,sin NUL para fwrite;Goappendincluyendo salto cabe en 804 bytes. Cota conservadora,diagonal una cifra. Buffer fijo no elimina StringL deRustread_to_string;ScannerGo guardaB y usaAtoidecimal.

Go simple ahora lee cadena y strconv.Atoi decimal. fmt.Fscan entero infería octal:9 como 0009 dejaba 0 y emitía 1 x 1 en vez 19 x 19. Soloentrada cambiada,matriz sencilla conservada. #11291741 ymétricas Accepted HISTÓRICO;bytes nuevos necesitan nuevoAC. Otros siete fuentes,pares compilador/ID/tiempo/memoria y ambas marcas rápidasDESCONOCIDASintactos.

[Criterio común](../../RATING_CRITERIA.md):topdiez/top 15%todas;1..10 EXACTOSsustituyen puestos por referencia y paso;ajenos estrictamente bajo 0.015 sEXCLUIDOS,solo propio menor acotado;memoria estrictamente bajo 1024 KBsolo tiempo. Sin primera posición aparte/30%exención/rango vacío automático. C++ 31 actuales tras 2 exclusiones,ambos 1/32 solo tiempo pasan. Java/Pythonexactoarriba. Go/RustCEROajenos todasversiones,numéricamente desconocido y cualitativamente aprobado;no cambiar automáticamente estrellas rápidas. Didácticos y alternativas distintas conservados.

Ejemplo propion 2 usa rotación con participante ficticio para descanso,matriz diferente de fórmula de fuentes. Dominio finiton 1..100 aún íntegro,incluido límite 1 necesario,sin copia extra de ejemplo. Checkerlee enteros(ceros/pluspermitidos,decimalesrechazados),ignora archivo referencia. Verificación independiente:filas conR-1 etiquetas válidas distintas,ausenciasformanpermutación y simetría;implica un líder y nparesporronda. Rotación de ficticio genera alternativas sin i+jmodR.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1933_constructive.cpp](1933_constructive.cpp) | G++ 13.2 x64 | constructive | O(L+n^2) time; O(n^2) space | AC | 0.015 s | 492 KB | 11291736 |
| [1933_constructive.go](1933_constructive.go) | Go 1.14 x64 | constructive | O(L+n^2) time; O(n^2+B) space | AC | 0.031 s | 1788 KB | 11333315 |
| [1933_constructive.java](1933_constructive.java) | Java 1.8 | constructive | O(L+n^2) time; O(L+n^2) space | AC | 0.125 s | 2592 KB | 11291752 |
| [1933_constructive.py](1933_constructive.py) | Python 3.12 x64 | constructive | O(L+n^2) time; O(L+n^2) space | AC | 0.093 s | 700 KB | 11328323 |
| [1933_constructive.rs](1933_constructive.rs) | Rust 1.75 x64 | constructive | O(L+n^2) time; O(L+n^2) space | AC | 0.031 s | 640 KB | 11291760 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1933_constructive_optimized.cpp](1933_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(L+n^2) time; O(1) space | AC | 0.015 s | 104 KB | 11310472 |
| [1933_constructive_optimized.go](1933_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(L+n^2) time; O(B) space | AC | 0.031 s | 912 KB | 11310477 |
| [1933_constructive_optimized.rs](1933_constructive_optimized.rs) \* | Rust 1.75 x64 | constructive | O(L+n^2) time; O(L) space | AC | 0.031 s | 232 KB | 11310484 |

\* Accepted; tablas completasGo/Rustsin rivales ajenos en todasversiones. Puestos numéricos DESCONOCIDOS. Revisiones cualitativas ligadas a fuentes aprueban algoritmos rápidos intactos frente alC++Accepted,sin inventar rango ni fallo.
