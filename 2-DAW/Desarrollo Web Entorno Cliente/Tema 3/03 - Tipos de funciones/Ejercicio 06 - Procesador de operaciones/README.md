# Ejercicio 6. Procesador de operaciones

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1536681)

## Enunciado

Una aplicación debe ejecutar distintas operaciones matemáticas utilizando una única función de procesamiento.

### Tareas y condiciones

1. Define sumar, restar, multiplicar y procesarOperacion mediante funciones flecha.
2. procesarOperacion recibe dos números y una función, la ejecuta y devuelve el resultado.
3. Prueba las operaciones con los mismos números y añade potencia con Math.pow.
4. El enunciado dice "cuatro operaciones" pero inicialmente enumera tres; conserva esta observación y consulta al profesor si hace falta otra.
5. Explica función como argumento frente al resultado de llamarla.

## Preguntas y respuestas

### ¿Por qué recibe una función?
Para poder decidir qué operación ejecutar con los dos números. Si pasamos sumar(4, 2), estaríamos pasando el número 6 y no una función que procesarOperacion pueda llamar.

Con 4 y 2 los resultados son 6, 2, 8 y 16. El enunciado nombra inicialmente tres operaciones matemáticas; la cuarta probada es la potencia que pide añadir.
