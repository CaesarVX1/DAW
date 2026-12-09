// Ejercicio 10 - Informe de productos de una tienda
// ENUNCIADO
// Una tienda almacena precios en un array y necesita generar información para su página web. El enunciado indica reutilizar el array del ejercicio anterior.
// Apartados y condiciones:
// 1. El enunciado pide reutilizar el array del ejercicio anterior aunque aquel contiene notas. Reutiliza esos datos según indica Moodle y consulta al profesor si desea otros precios.
// 2. Crea funciones para incrementar precios 10 %, seleccionar > 30, total, media y cantidad >= 20.
// 3. Utiliza map, filter, reduce y callbacks flecha. Evita repetir cálculos.
// 4. Muestra resultados, comprueba original intacto y explica transformar, seleccionar y agregar.
// Las respuestas teóricas están en README.md.

// El enunciado pide reutilizar el array anterior, aunque allí eran notas.
const precios = [4.5, 7, 8.25, 3.75, 9, 6.5, 5, 2.5];
// APARTADO: 1. Devuelve un nuevo array con los precios incrementados un 10 % mediante map().
function incrementarPrecios(precios) { return precios.map(precio => precio * 1.10); }
// APARTADO: 2. Devuelve solo los precios superiores a 30 € mediante filter().
function seleccionarPrecios(precios) { return precios.filter(precio => precio > 30); }
// APARTADO: 3. Calcula el importe total mediante reduce().
function calcularTotal(precios) { return precios.reduce((suma, precio) => suma + precio, 0); }
// APARTADO: 4. Calcula el precio medio sin repetir el cálculo del total.
function calcularPrecioMedio(precios) { return calcularTotal(precios) / precios.length; }
// APARTADO: 5. Cuenta los productos que cuestan al menos 20 €.
function contarProductos(precios) { return precios.filter(precio => precio >= 20).length; }
const copia = [...precios];
// APARTADO: 6. Muestra los resultados con console.log().
console.log("Incrementados:", incrementarPrecios(precios));
console.log("Superiores a 30:", seleccionarPrecios(precios));
console.log("Total:", calcularTotal(precios));
console.log("Media:", calcularPrecioMedio(precios));
console.log("Al menos 20:", contarProductos(precios));
// APARTADO: 7. Comprueba que las operaciones no modifican el array original.
let iguales = true;
for (let i = 0; i < precios.length; i++) if (precios[i] !== copia[i]) iguales = false;
console.log("Original intacto:", iguales, precios);
