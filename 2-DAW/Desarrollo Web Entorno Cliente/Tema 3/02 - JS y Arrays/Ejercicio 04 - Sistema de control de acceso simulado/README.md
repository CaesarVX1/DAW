# Ejercicio 4. Sistema de control de acceso simulado

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1535699)

## Enunciado

Permite el acceso cuando el usuario exista en la lista, tenga al menos 18 años y la cuenta esté activa.

### Código de partida

```js
const usuarios = ["ana", "luis", "marta", "pedro"];
const usuarioIntroducido = "Marta";
const edad = 19;
const cuentaActiva = true;
```

### Tareas y condiciones

1. Normaliza el nombre para evitar diferencias entre mayúsculas y minúsculas.
2. Comprueba si el usuario está registrado.
3. Muestra un mensaje distinto para cada causa de denegación.
4. Declara una variable dentro de un bloque y comprueba su ámbito.
5. Modifica los datos para probar todos los resultados.
6. Condición: usa operadores lógicos, includes() y bloques if...else.

## Preguntas y respuestas

### 1. Declara una variable dentro de un bloque. ¿Desde dónde se puede utilizar?

Respuesta: Si creamos una variable dentro de un bloque, y luego la usamos fuera, da error porque las variables que se crean en bloque (la let y const, no hablemos de la var), solo existen ahí.

## Comprobaciones

Probados usuario no registrado (Carlos), menor de edad (15), cuenta inactiva y acceso correcto (Marta, 19, activa). Fuera del bloque, typeof mensajeBloque devuelve undefined.
