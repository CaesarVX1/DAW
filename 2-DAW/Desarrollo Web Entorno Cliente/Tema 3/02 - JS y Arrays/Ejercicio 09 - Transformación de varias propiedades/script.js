// Ejercicio 09 - Transformación de varias propiedades
// ENUNCIADO
// Utiliza map() para generar un nuevo array de objetos a partir de los equipos proporcionados.
// Apartados y condiciones:
// 1. Genera con map() objetos con nombre (identificador original), ram (memoria original), precioIVA (precio con 21 % de IVA) y categoria.
// 2. Categorias: "Básica" para 4 GB, "Media" para 8–16 GB y "Alta" para más de 16 GB.
// 3. Comprueba que los precios originales siguen intactos.
// 4. Explica por qué debes devolver un objeto en cada callback.
// Las respuestas teóricas están en README.md.

const equipos = [
    { nombre: "PC01", ram: 8, precio: 450 },
    { nombre: "PC02", ram: 16, precio: 700 },
    { nombre: "PC03", ram: 4, precio: 300 },
    { nombre: "PC04", ram: 32, precio: 1100 }
];
// APARTADO: 1. Usa map() para generar objetos con nombre, ram, precioIVA y categoria.
const nuevosEquipos = equipos.map(equipo => {
    let categoria;
    if (equipo.ram === 4) categoria = "Básica";
    else if (equipo.ram <= 16) categoria = "Media";
    else categoria = "Alta";
    // Devolvemos un objeto nuevo sin cambiar el equipo original.
    return { nombre: equipo.nombre, ram: equipo.ram, precioIVA: equipo.precio * 1.21, categoria: categoria };
});
console.log("Con IVA y categoría:", nuevosEquipos);
// APARTADO: 2. Comprueba que los precios originales siguen intactos.
console.log("Originales:", equipos);
