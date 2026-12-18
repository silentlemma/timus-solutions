# 1404. Descifrar desplazamientos acumulados de letras

[Timus 1404](https://acm.timus.ru/problem.aspx?space=1&num=1404) · dificultad 80 · implementation

Problema original de Vladimir Yakovlev, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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

El ejecutor exact normaliza CRLF y CR a LF al leer salida esperada y real, aplica rstrip() a cada texto completo y compara el resto. Importan blancos iniciales/internos, mayúsculas y todos los caracteres decodificados; no es comparación por tokens.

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

versión optimizada en Python. Python conserva las primeras diferencias inversas in situ. Recorre desde el último byte cifrado hacia el primero para no sobrescribir el anterior; reduce diferencias módulo 26 y deshace el desplazamiento inicial de cinco en la primera letra. Entrada binaria y bytearray sustituyen Unicode y recodificación; añade salto de línea, escribe una vez y sale dentro de main sin impresión TextIO. Tiempo y espacio O(N). Sin listas de enteros de zip ni tablas de respuestas; conserva la base didáctica.

Las alternativas C++ y Java decodifican al leer getchar y System.in.read, sin guardar el cifrado. C++ emite letras con putchar; Java reúne el resultado en101 bytes y escribe una vez. La diferencia ajustada módulo26 no es negativa y conserva el algoritmo.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se lee un token de cadena y se escribe la cadena descifrada mediante ramas de sólo cadenas de fastScan/fastPrint, eliminando conversiones generales no usadas. El decodificador mantiene las primeras diferencias módulo 26; no hay salida numérica.

## Notas por lenguaje

Descifrar tarda O(n). Las bases conservan palabra y/o respuesta en O(n) espacio; Rust con lectura completa y Go optimizado conservan además I bytes de entrada. C++ optimizado transmite con estado O(1), Java usa su arreglo acotado de 101 bytes y Python optimizado mantiene un bytearray O(n), con un os.write antes de os._exit(0). La E/S rápida Go sólo admite cadenas aquí, no campos decimales.

Se aplican los [criterios comunes](../../RATING_CRITERIA.md). Cumplen ambos C++; Java y Python usan alternativas distintas y conservan bases legibles. Rust y ambos Go cumplen sus grupos pequeños; Go básico compara ambas métricas y el compacto está bajo la exención de memoria. Las mediciones pareadas quedan en tablas.

Los pares de las tablas registran menos tiempo y más memoria para Python optimizado. Una observación favorable no demuestra una aceleración general.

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
