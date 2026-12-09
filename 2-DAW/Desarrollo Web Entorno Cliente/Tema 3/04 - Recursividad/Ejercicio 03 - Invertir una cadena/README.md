# Ejercicio 3. Invertir una cadena

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1546198)

## Enunciado

Devuelve la cadena de prueba invertida mediante recursividad, subcadenas y concatenación. Sin bucles, reverse, split ni join. Contempla texto vacío y de un carácter. Justifica substring si lo usas.

No se permiten variables globales. Las variables de prueba están dentro de probar().

## Preguntas y respuestas

### ¿Por qué usar substring?
substring(1) permite reducir el texto quitando el primer carácter sin modificar la cadena original. La llamada recursiva invierte el resto y al volver añade el primer carácter al final.

Si la longitud es cero o uno se devuelve la misma cadena. El resultado se devuelve mediante return y solo se imprime al llamar a la función.
