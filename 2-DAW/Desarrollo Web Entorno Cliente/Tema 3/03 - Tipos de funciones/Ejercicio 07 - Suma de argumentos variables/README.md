# Ejercicio 7. Suma de argumentos variables

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1536681)

## Enunciado

Se necesita una función capaz de sumar cualquier cantidad de números sin definir un parámetro para cada uno.

### Tareas y condiciones

1. Implementa sumarNumeros con parámetros resto y devuelve la suma.
2. Prueba sin argumentos, con uno y con cinco.
3. Crea versión tradicional con arguments; explica su diferencia en flechas y compara ventajas.

## Preguntas y respuestas

### ¿Por qué arguments es diferente en una flecha?
Las funciones flecha no tienen su propio arguments. Si existe uno en una función exterior, lo heredan. Los parámetros resto sí pueden usarse en flechas.

### Ventajas
Los parámetros resto tienen nombre y son un array, por lo que resultan más claros. arguments permite consultar los argumentos en una función tradicional, pero no es un array completo. Ambas versiones devuelven 0, 7 y 15 en las pruebas.
