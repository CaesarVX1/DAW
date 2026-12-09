# Ejercicio 9. Análisis de notas de un grupo

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1536681)

## Enunciado

Un profesor almacena las calificaciones de su grupo en un array y necesita generar un resumen de los resultados.

### Código de partida

```js
const notas = [4.5, 7, 8.25, 3.75, 9, 6.5, 5, 2.5];
```

### Tareas y condiciones

1. Implementa obtenerNotaMaxima, obtenerNotaMinima, calcularMedia y contarAprobados (>= 5).
2. Usa Math.max y Math.min adecuadamente y callbacks flecha.
3. Muestra los cuatro resultados y comprueba que no cambia el original.
4. Explica obtener una nota frente a agregar la colección.

## Preguntas y respuestas

### Obtener una nota frente a agregar
Obtener una nota es consultar un elemento concreto. Calcular un valor agregado es usar toda la colección para obtener un resumen, como la media.

La máxima es 9, la mínima 2,5, la media 5,8125 y hay 5 aprobados. Los puntos suspensivos pasan las notas como argumentos separados a Math.max y Math.min. Ninguna de estas funciones modifica el array.
