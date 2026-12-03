# 1404. Descifrar desplazamientos acumulados de letras

[Timus 1404](https://acm.timus.ru/problem.aspx?space=1&num=1404) · dificultad 80 · implementation

Problema original de Vladimir Yakovlev, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1404_implementation_optimized.py` — #11335767, 0.062 s / 624 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Una palabra de a lo sumo 100 letras minúsculas se cifra así: las letras
se convierten en números de 0 a 25, al primero se le suma 5, a cada
siguiente se le suma el nuevo valor del anterior, y todos los valores se
toman módulo 26 y vuelven a ser letras. Dada la palabra cifrada, hay que
imprimir la original.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La palabra cifrada.

## Salida

La palabra original.

## Comprobación

Las pruebas comparan exactamente la salida completa después de quitar el espacio en blanco final. El espacio inicial e interior, mayúsculas y todos los caracteres descifrados siguen siendo significativos; no es comparación de tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
mqbma
```

Salida:

```
hello
```

## Solución

El k-ésimo valor cifrado es el (k − 1)-ésimo más la k-ésima letra, y
tomar módulo 26 no estropea esa relación. Así que cada letra es la
diferencia entre su código y el código anterior, módulo 26, con un 5
delante del primer código. `O(n)`.

Detalles a tener en cuenta:

- la diferencia puede ser negativa, así que se devuelve a 0 … 25 (prueba
  03, donde la z se cifra como e y vuelve);
- las sumas del cifrado pasan de 25 antes del módulo, pero los códigos de
  la entrada ya están reducidos, y con eso basta.

Los casos basados en texto claro se construyen cifrándolo. El caso generado 13 elige directamente rachas de texto cifrado; el decodificador C++ de referencia declarado produce su texto claro esperado. Se comparan las salidas completas exactamente tras quitar los blancos finales.

## Soluciones optimizadas

`1404_implementation_optimized.py`. Python conserva las primeras diferencias inversas in situ. Recorre desde el último byte cifrado hacia el primero para no sobrescribir el anterior; reduce diferencias módulo 26 y deshace el desplazamiento inicial de cinco en la primera letra. Entrada binaria y bytearray sustituyen Unicode y recodificación; añade salto de línea, escribe una vez y sale dentro de main sin impresión TextIO. Tiempo y espacio O(N). Sin listas de enteros de zip ni tablas de respuestas; conserva la base didáctica.

**Mediciones históricas anteriores al reenvío de comentarios.** Accepted exacto Python 3.12 x64 #11327543: 0.062 s / 648 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 1/66, memoria 47/66. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. El puesto de tiempo 1/66 cumple el criterio común de sólo tiempo; la fila sin asterisco es correcta, sin meta separada de primer puesto en ambas métricas. El registro optimizado documentado antes #11324337 (Python 3.12 x64) era 0.078 s / 316 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

**Mediciones históricas anteriores al reenvío de comentarios.** - `1404_implementation_optimized.py`: 0.062 s / 648 KB; base didáctica conservada `1404_implementation.py`: 0.078 s / 352 KB.

Las soluciones optimizadas (C++, Java) descifran las letras una a una a
medida que las leen con `getchar` y `System.in.read` en lugar de
`iostream` y `Scanner`, sin guardar la palabra como cadena: C++ imprime
cada letra enseguida con `putchar`, Java las reúne en un arreglo de
101 bytes y lo escribe de una vez. La diferencia módulo 26 se toma como
`(code − previous + 26) % 26`, que nunca es negativa. C++ ocupa 84 KB en
lugar de 360 KB y Java 328 KB en lugar de 1612 KB, ambas con el mismo
tiempo.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1404_implementation_parsing_optimized.go`. Se lee un token de cadena y se escribe la cadena descifrada mediante ramas de sólo cadenas de fastScan/fastPrint, eliminando conversiones generales no usadas. El decodificador mantiene las primeras diferencias módulo 26; no hay salida numérica.

Accepted #11328873 (Go 1.14 x64): **0.015 s / 908 KB**. Comparación archivada: `1404_implementation.go` (Go 1.14 x64) — 0.031 s / 1068 KB (#11286039).

## Notas por lenguaje

Descifrar tarda O(n). Las bases conservan palabra y/o respuesta en O(n) espacio; Rust con lectura completa y Go optimizado conservan además I bytes de entrada. C++ optimizado transmite con estado O(1), Java usa su arreglo acotado de 101 bytes y Python optimizado mantiene un bytearray O(n), con un os.write antes de os._exit(0). La E/S rápida Go sólo admite cadenas aquí, no campos decimales.

Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB, excluyen rivales menores de 0.015 s y sólo aplican suelo a nuestro tiempo. Ambas versiones C++ cumplen tiempo 1/295. Java optimizada cumple tiempo 8/122 sin comparar memoria; la base incumple memoria 75/122. Python optimizada cumple tiempo 1/66; la sencilla 16/66 no cumple los diez primeros ni el corte del 15%, igual a 10. Rust cumple el límite efectivo 0.046 s de tres rivales. Go tiene seis rivales exactos: la base cumple 0.031 s / 1113.20 KB; la optimizada de 912 KB sólo compara tiempo y cumple 0.031 s. Los pares históricos siguen siendo observaciones separadas.

La reubicación anterior del comentario Go ya está verificada para el código exacto por Accepted #11330992 (0.015 s / 912 KB). El comentario existente “added to the first letter” se movió del bloque de importación a justo antes de `shift`, sin cambiar la ejecución. El envío anterior #11328873 (0.015 s / 908 KB) es histórico; cada par corresponde a su propio envío.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1404_implementation.cpp](1404_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 360 KB | 11286038 |
| [1404_implementation.go](1404_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1068 KB | 11286039 |
| [1404_implementation.java](1404_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 1612 KB | 11286041 |
| [1404_implementation.py](1404_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 352 KB | 11286040 |
| [1404_implementation.rs](1404_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 208 KB | 11286042 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1404_implementation_optimized.cpp](1404_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 84 KB | 11303604 |
| [1404_implementation_optimized.java](1404_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 328 KB | 11303464 |
| [1404_implementation_optimized.py](1404_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) time; O(N) storage | AC | 0.062 s | 624 KB | 11335767 |
| [1404_implementation_parsing_optimized.go](1404_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n) | AC | 0.015 s | 912 KB | 11330992 |
