# 1795. Visitas antes de una marca en la cola

[Timus 1795](https://acm.timus.ru/problem.aspx?space=1&num=1795) · dificultad 253 · simulation

Problema original de Andrew Gein, del Concurso Regional de Programación por Equipos de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una cola contiene n clientes seguidos de una marca. La tienda tiene m productos. Cada visita al mostrador dura un minuto. Si hay suficiente, el cliente compra lo pedido y sale. Si no queda nada, sale sin comprar. Si queda algo pero no basta, anota la cantidad, deja pasar exactamente al elemento siguiente y llama para confirmarla. Al volver, compra todo el resto y sale si la cantidad no ha cambiado, sale si es cero o repite la llamada y el intercambio si ha disminuido pero sigue siendo positiva. ¿Cuántos minutos pasan hasta que la marca llega al frente?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB. La llamada de medio minuto se solapa con la visita siguiente. La cuenta termina en cuanto la marca llega al frente.

## Entrada

La primera línea contiene m (1≤m≤1000), seguida por m líneas `amount of name` con existencias iniciales. La siguiente línea contiene n (1≤n≤1000), seguida por n descripciones del mismo formato, en orden de cola antes de la marca. Cada cantidad es un entero entre 1 y 1000. Los nombres son cadenas no vacías de letras latinas minúsculas, de longitud máxima 20; los nombres iniciales de la tienda son distintos. Un cliente puede pedir un producto ausente.

## Salida

El número de minutos.

## Evaluación

Se comparan los tokens; los espacios adicionales no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
4 of pears
2 of plums
4
6 of pears
1 of pears
5 of plums
1 of dates
```

Salida:

```
7
```

## Solución

Guardar la petición original y el stock positivo comunicado en la última llamada, inicialmente−1. Cada visita suma un minuto. Si alcanza para la petición original, vender esa cantidad; si coincide con lo recordado, vender todo; con cero, el cliente se va. En otro caso recordar el stock y dejar pasar exactamente una persona. Sin otro cliente, la marca pasa al frente y termina la cuenta. El stock nunca aumenta, por lo que tras llamar no puede alcanzar de nuevo la petición original mayor. Cada transición conserva existencias y orden correctos, demostrando la simulación.

Hay como máximo2n visitas. Si A llama y B se va, asociar una llamada a una salida. Si B también llama, ninguna llamada cambió stock: A compra todo lo recordado y sale, y luego B sale (su producto quedó igual o A lo agotó). Dos llamadas se asocian a dos salidas. Las visitas sin llamada son salidas; la última llamada sin pareja puede hacer pasar la marca. No puede haber un número cuadrático de llamadas. Go sencillo copia la cola restante en cada llamada, O(n²) de copias en total, no O(n³). Las demás colas sencillas insertan en posición 1 en tiempo constante: simulación O(n), aparte del mapa.

Sean P=m, C=n, K=P+C e I bytes de entrada física; nombres≤20. C++ sencillo usa mapa ordenado, incluyendo entradas cero para desconocidos: O(K log(K+2)+I). Go sencillo tiene tiempo esperado O(C²+P+I); las otras bases hash, O(K+I) esperado. O(K²+I) es cota conservadora con colisiones para esas bases hash. Cola/mapas vivos ocupan O(K); tokens Python y ambos lectores Rust añaden O(I) para entrada completa. Go puede asignar O(C²) elementos de copias acumulados, sin afirmar que todos permanecen vivos simultáneamente.

## Soluciones optimizadas

Las cinco versiones compactas asignan identificadores mediante una tabla hash durante la lectura. Cero representa los productos ausentes. C++ usa un búfer fread de 4096 bytes. Java guarda el orden separado de los clientes. El índice del frente y los intercambios adyacentes dan tiempo constante por visita. Con nombres acotados el tiempo esperado es O(I+K) incluida la lectura, o bien O(I+KP) con búsquedas lineales por colisiones. El espacio es O(K) más los búferes de entrada. Rust conserva los I bytes de entrada para tomar prestadas las claves.

## Notas por lenguaje

C++, Go y Rust redujeron la memoria con el mismo tiempo. Java y Python mejoraron ambas medidas. En el ejemplo A llama por cuatro peras, B compra una, A llama por tres, C llama por dos ciruelas, A compra tres peras, C compra dos ciruelas y D se marcha sin dátiles. Son siete visitas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1795_simulation.cpp](1795_simulation.cpp) | G++ 13.2 x64 | simulation | O(K log(K+2)+I) | AC | 0.015 s | 556 KB | 11333869 |
| [1795_simulation.go](1795_simulation.go) | Go 1.14 x64 | simulation | Expected O(C²+P+I); worst O(K²+I) | AC | 0.031 s | 6256 KB | 11333234 |
| [1795_simulation.java](1795_simulation.java) | Java 1.8 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.125 s | 4616 KB | 11333871 |
| [1795_simulation.py](1795_simulation.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.093 s | 1016 KB | 11333866 |
| [1795_simulation.rs](1795_simulation.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.031 s | 632 KB | 11333951 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1795_hashing_simulation_optimized.cpp](1795_hashing_simulation_optimized.cpp) | G++ 13.2 x64 | hashing, simulation | Expected O(K+I); worst O(KP+I) | AC | 0.015 s | 264 KB | 11326987 |
| [1795_simulation_optimized.go](1795_simulation_optimized.go) | Go 1.14 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 1132 KB | 11308817 |
| [1795_simulation_optimized.java](1795_simulation_optimized.java) | Java 1.8 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.093 s | 1076 KB | 11308818 |
| [1795_simulation_optimized.py](1795_simulation_optimized.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.078 s | 612 KB | 11308814 |
| [1795_simulation_optimized.rs](1795_simulation_optimized.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 508 KB | 11308820 |
