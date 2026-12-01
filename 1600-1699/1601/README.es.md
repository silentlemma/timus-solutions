# 1601. AntiMAYÚSCULAS

[Timus 1601](https://acm.timus.ru/problem.aspx?space=1&num=1601) · dificultad 92 · implementation

Problema original de Denis Musin, del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Convertir un mensaje en mayúsculas de como máximo 10000 caracteres a mayúscula inicial por oración. El alfabeto permitido es exactamente letras latinas mayúsculas `A`–`Z`, espacios, saltos de línea y puntuación `. , - : ! ?`. Una oración termina con `.`, `!` o `?`: conservar su primera letra mayúscula y pasar el resto a minúscula, copiando los no-letras sin cambios. La puntuación o espacios iniciales no consumen la primera letra pendiente, y un salto no empieza oración.

Límite de tiempo:0.5 segundos. Límite de memoria:64 MB.

## Entrada

Leer todo hasta fin de archivo, incluidos espacios y saltos, con longitud total como máximo 10000 caracteres. Dígitos, minúsculas de entrada y otros alfabetos quedan fuera del contrato.

## Salida

Imprimir el mensaje transformado conservando puntuación, espacios y saltos de línea originales.

## Comprobación

El modo `exact` compara toda la salida tras quitar solo blancos finales. Blancos iniciales/internos, puntuación y mayúsculas son significativos. Las implementaciones conservan todos los bytes no alfabéticos; la validación independiente además compara bytes crudos, incluidos espacios finales y presencia del último salto de línea.

## Ejemplos

### Ejemplo 1

Entrada:

```
READY,
SET?  GO-GO: NOW!
```

Salida:

```
Ready,
set?  Go-go: now!
```

El salto continúa la primera oración; `?` comienza otra, mientras guion y dos puntos no. El ejemplo publicado anterior permanece como prueba 08.

## Solución

Basta un booleano: si aún se espera la primera letra de la oración, inicialmente verdadero. Para cada mayúscula, conservarla si está activo, o sumar la diferencia ASCII entre minúscula y mayúscula; después desactivarlo. Un signo final lo activa; los demás bytes no lo cambian. Copiar o emitir cada byte. Por inducción sobre el prefijo, el estado indica exactamente si apareció una letra desde el último signo final, de modo que solo la primera queda mayúscula. Una serie de signos finales no requiere contador: mantiene pendiente el estado.

Sea n el número de bytes; el alfabeto ASCII permite identificarlo con caracteres. Tiempo O(n), óptimo para leer y escribir el mensaje. La máquina de estados usa O(1) espacio. C++ procesa en flujo con `getchar`/`putchar` y búferes stdio fijos, O(1) auxiliar. Go y Rust leen y modifican su slice/vector completo, O(n). Java retiene el `ByteArrayOutputStream` creciente, su copia final y un bloque fijo de 16384 bytes, O(n). Python guarda bytearray y copias temporales de entrada/salida, también O(n). Nadie divide en palabras ni guarda una lista de oraciones.

Detalles: un salto no restablece estado; comas, guiones y dos puntos no terminan oración; un signo final puede tocar una letra; conservar puntuación y líneas vacías antes de la primera palabra. Prueba 10 alcanza el máximo sin añadir salto final.

## Notas de lenguaje

Los cinco archivos distintos implementan esta máquina lineal y ya cumplen los [criterios compartidos](../../RATING_CRITERIA.md); basta un archivo didáctico/rápido combinado por lenguaje. Sus propios Accepted se verificaron contra bytes descargados. Todos usan menos de 1024 KB, así que la evaluación numérica actual compara solo tiempo. Entrada en bytes evita convertir Unicode o reconstruir espacios. El flujo C++ y los otros cuatro búferes completos tienen las diferencias de almacenamiento explicadas. Comentarios significativos y todos los bytes de soluciones permanecen intactos.

## Soluciones

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------| --- |
| [1601_implementation.cpp](1601_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 88 KB | 11288110 |
| [1601_implementation.go](1601_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 936 KB | 11288111 |
| [1601_implementation.java](1601_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 432 KB | 11288114 |
| [1601_implementation.py](1601_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 436 KB | 11288112 |
| [1601_implementation.rs](1601_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 236 KB | 11288115 |
