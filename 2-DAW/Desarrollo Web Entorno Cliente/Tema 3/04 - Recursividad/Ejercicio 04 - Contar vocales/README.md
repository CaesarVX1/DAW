# Ejercicio 4. Contar vocales

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1546198)

## Enunciado

Cuenta recursivamente las vocales del texto de prueba, también mayúsculas y acentuadas. Reduce la cadena en un carácter por llamada. Sin bucles ni expresiones regulares ni métodos que cuenten o filtren vocales directamente.

No se permiten variables globales. Las variables de prueba están dentro de probar().

## Preguntas y respuestas

toLowerCase sirve para comparar mayúsculas y minúsculas con las mismas condiciones. substring(1) pasa el texto restante a la siguiente llamada. Por cada vocal sumamos 1; los demás caracteres suman 0. La cadena vacía devuelve 0 y la prueba con todas las vocales devuelve 20.
