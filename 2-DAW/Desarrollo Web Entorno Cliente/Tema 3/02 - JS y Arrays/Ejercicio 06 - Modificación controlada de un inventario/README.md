# Ejercicio 6. Modificación controlada de un inventario

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1535699)

## Enunciado

Trabaja con el inventario proporcionado conservando intacto el array original.

### Código de partida

```js
const stock = [12, 0, 5, 3, 0, 18, 2];
```

### Tareas y condiciones

1. Muestra las posiciones con stock cero.
2. Cuenta cuántos productos están agotados.
3. Crea una copia y aumenta en 5 el stock de los agotados.
4. Sustituye por cero los valores negativos de una segunda copia.
5. Comprueba que el original no ha cambiado.
6. Explica modificar stock[i] frente a const copia = stock.

## Preguntas y respuestas

### 1. ¿Qué diferencia hay entre modificar stock[i] y asignar const copia = stock?

**Respuesta**: 
- **Modificar stock[i] = valor**: cambia directamente el dato dentro del array original, aunque el array esté declarado con "const" (impide reasignar la variable entera, pero no impide modificar los elementos de dentro).
- **Asignar const copia** = stock: NO crea un array nuevo, solo copia la referencia. Ambas variables apuntan al mismo array, por lo que si cambias algo en "copia", también cambia en "stock". Para hacer una copia real hay que usar [...stock]