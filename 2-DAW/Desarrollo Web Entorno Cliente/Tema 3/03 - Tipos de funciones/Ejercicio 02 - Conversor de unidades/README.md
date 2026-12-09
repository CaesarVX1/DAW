# Ejercicio 2. Conversor de unidades

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1536681)

## Enunciado

Un programa de una tienda de electrónica debe convertir temperaturas entre grados Celsius y Fahrenheit.

### Tareas y condiciones

1. Crea celsiusAFahrenheit y fahrenheitACelsius como funciones flecha con retorno implícito cuando sea posible.
2. Prueba 0 °C, 100 °C y 32 °F.
3. Explica qué ocurre al quitar return en una versión con llaves.

## Preguntas y respuestas

### ¿Qué ocurre si quitamos return en una función con llaves?
La operación se puede calcular, pero la función no devuelve su resultado y obtenemos undefined. Sin llaves, la expresión de la función flecha se devuelve de forma implícita.

0 °C son 32 °F, 100 °C son 212 °F y 32 °F son 0 °C.
