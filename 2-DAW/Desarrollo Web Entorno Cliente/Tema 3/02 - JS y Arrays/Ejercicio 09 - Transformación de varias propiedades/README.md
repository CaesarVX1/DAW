# Ejercicio 9. Transformación de varias propiedades

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1535699)

## Enunciado

Utiliza map() para generar un nuevo array de objetos a partir de los equipos proporcionados.

### Código de partida

```js
const equipos = [
  { nombre: "PC01", ram: 8, precio: 450 },
  { nombre: "PC02", ram: 16, precio: 700 },
  { nombre: "PC03", ram: 4, precio: 300 },
  { nombre: "PC04", ram: 32, precio: 1100 }
];
```

### Tareas y condiciones

1. Genera con map() objetos con nombre (identificador original), ram (memoria original), precioIVA (precio con 21 % de IVA) y categoria.
2. Categorias: "Básica" para 4 GB, "Media" para 8–16 GB y "Alta" para más de 16 GB.
3. Comprueba que los precios originales siguen intactos.
4. Explica por qué debes devolver un objeto en cada callback.

## Preguntas y respuestas

### ¿Por qué devolver un objeto en cada callback?
Porque cada posición del nuevo array debe guardar juntas las propiedades de un equipo. El objeto nuevo conserva nombre y ram y calcula precioIVA y categoria. No asignamos valores al objeto original, así que sus precios siguen siendo 450, 700, 300 y 1100.

Los precios con IVA son 544,50; 847; 363 y 1331 €. Las categorías son Media, Media, Básica y Alta.
