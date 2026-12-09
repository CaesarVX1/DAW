# Ejercicio 5. Factorial

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1546198)

## Enunciado

Devuelve el factorial mediante recursividad, sin bucles, con caso base y reducción del parámetro. Valida entero no negativo y lanza throw new Error si no lo es.

No se permiten variables globales. Las variables de prueba están dentro de probar().

## Preguntas y respuestas

El caso base es 0, cuyo factorial es 1. Cada llamada multiplica n por el factorial de n - 1. Las pruebas dan 1, 1 y 120. Los negativos y decimales lanzan un error que las pruebas capturan con try/catch para poder continuar.
