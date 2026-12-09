# Ejercicio 6. Fibonacci

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1546198)

## Enunciado

Devuelve Fibonacci con casos base 0 y 1 y dos llamadas recursivas. Sin bucles; valida entero no negativo. Implementa también una versión con caché como la vista en clase.

No se permiten variables globales. Las variables de prueba están dentro de probar().

## Preguntas y respuestas

Los casos base son fibonacci(0) = 0 y fibonacci(1) = 1. El caso recursivo suma dos llamadas. Para 10 ambas versiones dan 55. La versión normal repite cálculos; la caché guarda los resultados y los reutiliza. Se sigue el ejemplo de clase fibonacciMemo: devuelve una función que conserva su caché local. Para 50 devuelve 12586269025 sin repetir todos los subproblemas. Se rechazan negativos y números no enteros.
