# Ejercicio 1. Matrioskas

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1546198)

## Enunciado

Explica qué le ocurre al array del ejemplo que usa pop. Corrige la función sin copiar el array fuera de ella ni restaurarlo después. Prueba también Grande, Mediana, Pequeña y Diminuta.

No se permiten variables globales. Las variables de prueba están dentro de probar().

## Preguntas y respuestas

### ¿Qué le ocurre al array original?
El ejemplo de clase lo vacía porque pop elimina elementos del mismo array que recibe. Después de la recursión ya no quedan niveles.

### Corrección
La copia con slice se hace dentro de la función. Solo se modifica esa copia y se pasa a la siguiente llamada. El original conserva todos sus elementos.

### ¿Cambia algo al usar cadenas?
No, el caso base depende de length y no del tipo de los elementos. La prueba de texto muestra 4, 3, 2, 1 y 0 elementos restantes.
