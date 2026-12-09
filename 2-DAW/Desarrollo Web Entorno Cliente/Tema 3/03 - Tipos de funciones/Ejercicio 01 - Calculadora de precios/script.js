// Ejercicio 01 - Calculadora de precios
// ENUNCIADO
// Una tienda en línea necesita calcular el precio final de sus productos aplicando un descuento porcentual.
// Apartados y condiciones:
// 1. Declara calcularPrecioFinal(precio, descuento) y devuelve el precio con descuento porcentual.
// 2. Prueba tres productos; crea otra versión flecha y compara.
// 3. No escribas directamente el resultado ni guardes los parámetros en variables globales.
// Las respuestas teóricas están en README.md.

// APARTADO: 1. Define calcularPrecioFinal mediante una declaración de función.
function calcularPrecioFinal(precio, descuento) {
    return precio - precio * descuento / 100;
}
// APARTADO: 3. Crea una segunda versión mediante una función flecha.
const calcularPrecioFinalFlecha = (precio, descuento) => precio - precio * descuento / 100;
// APARTADO: 2. Prueba la función con tres productos diferentes.
console.log("Producto 1:", calcularPrecioFinal(100, 20), calcularPrecioFinalFlecha(100, 20));
console.log("Producto 2:", calcularPrecioFinal(50, 10), calcularPrecioFinalFlecha(50, 10));
console.log("Producto 3:", calcularPrecioFinal(80, 0), calcularPrecioFinalFlecha(80, 0));
// APARTADO: 4. Comprueba que ambas versiones producen el mismo resultado.
console.log("Coinciden:", calcularPrecioFinal(100,20) === calcularPrecioFinalFlecha(100,20), calcularPrecioFinal(50,10) === calcularPrecioFinalFlecha(50,10), calcularPrecioFinal(80,0) === calcularPrecioFinalFlecha(80,0));
