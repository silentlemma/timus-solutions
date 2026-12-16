# 2105. Encuentros de dos ciclistas en sentidos opuestos

[Timus 2105](https://acm.timus.ru/problem.aspx?space=1&num=2105) · dificultad 206 · math

Problema original de Nikita Sivukhin, del Campeonato Juvenil de la UrFU 2016.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos niños recorren un camino circular de longitud L en sentidos
opuestos con velocidades v_A y v_B, saliendo juntos, durante T segundos;
a veces uno de ellos se detiene un rato. Un encuentro es un momento en
que están en el mismo punto sin haberlo estado justo antes. Contar los
encuentros. Los límites son 1 segundo y 64 MB.

## Entrada

La primera línea contiene cuatro enteros L, T, v_A, v_B con 1 ≤ L ≤ 10⁹, 1 ≤ T ≤ 10⁶ y 1 ≤ v_A, v_B ≤ 1000. Sigue el entero n entre 0 y 10⁵. Cada una de las n líneas siguientes contiene tres enteros, el ciclista (1 para v_A, 2 para v_B), el inicio y la duración de la parada. Ambos tiempos son no negativos y su suma no supera T. Las paradas se ordenan por inicio no decreciente. Dos paradas del mismo ciclista se intersecan a lo sumo en un punto. Se permiten extremos comunes, duración nula y paradas simultáneas de ambos ciclistas.

## Salida

El número de encuentros.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

### Ejemplo 1

Entrada:

```
8 9 3 1
4
1 1 2
1 3 2
2 4 1
1 9 0
```

Salida:

```
2
```

## Solución

La distancia conjunta es continua y no decrece. Por circular en sentidos opuestos, coinciden exactamente en los múltiplos de L. Se cuenta la primera llegada a cada múltiplo positivo, incluso en T. Una pausa juntos no añade encuentros y la salida no cuenta.

Se suman las duraciones de cada ciclista. Los extremos comunes no añaden tiempo y las paradas de duración nula tampoco. Con totales A y B se obtiene ⌊(v_A(T−A) + v_B(T−B)) / L⌋. En el ejemplo recorren 3·5 + 1·8 = 23, lo que da dos encuentros.

La distancia conjunta no supera 2·10⁹.

## Notas por lenguaje

Con I bytes el tiempo es O(I+n+1). C++, Go y Java leen los registros con espacio de trabajo constante. Rust guarda la entrada y Python conserva además los valores analizados. Sin rivales válidos de Rust en la muestra, la aprobación se basa en la revisión manual del algoritmo sin asignar un puesto numérico.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2105_math.cpp](2105_math.cpp) | G++ 13.2 x64 | math | O(I+n+1) time; O(1) space | AC | 0.015 s | 136 KB | 11294747 |
| [2105_math.go](2105_math.go) | Go 1.14 x64 | math | O(I+n+1) time; O(1) space | AC | 0.015 s | 1084 KB | 11294750 |
| [2105_math.java](2105_math.java) | Java 1.8 | math | O(I+n+1) time; O(1) space | AC | 0.093 s | 388 KB | 11309241 |
| [2105_math.py](2105_math.py) | Python 3.12 x64 | math | O(I+n+1) time; O(I+n) space | AC | 0.062 s | 440 KB | 11294751 |
| [2105_math.rs](2105_math.rs) | Rust 1.75 x64 | math | O(I+n+1) time; O(I) space | AC | 0.015 s | 196 KB | 11309404 |
