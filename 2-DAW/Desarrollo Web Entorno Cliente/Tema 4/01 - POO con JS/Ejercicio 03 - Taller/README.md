# Ejercicio 3. Taller

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1550274)

## Enunciado

Crea una clase `Taller` que herede de `Aula`. Reutiliza los atributos y métodos heredados sin duplicar su implementación. El constructor debe llamar a `super` y dejar el taller vacío y sin preparar, sin herramientas, materiales ni responsable asignado, y con `enFuncionamiento` a `false`.

Añade un array de herramientas, otro de materiales, una persona responsable (puede ser el profesor) y `limpio` para saber si el taller está recogido.

- `añadirHerramienta` recibe un array.
- `retirarHerramienta` recibe un array con los elementos que se deben retirar.
- `prepararTaller` trabaja con la persona responsable y las herramientas disponibles.
- `finalizarTaller` devuelve `false` mientras el taller no esté recogido e informa de quién está a cargo.

Encapsula los atributos. Ofrece métodos públicos para consultar o modificar el estado y evita acceder a los atributos directamente desde otras clases.

- Respuesta:
