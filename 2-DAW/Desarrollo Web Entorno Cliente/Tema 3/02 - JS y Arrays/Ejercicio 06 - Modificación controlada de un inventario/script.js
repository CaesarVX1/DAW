// Ejercicio 06 - Modificación controlada de un inventario
// ENUNCIADO
// Trabaja con el inventario proporcionado conservando intacto el array original.
// Apartados y condiciones:
// 1. Muestra las posiciones con stock cero.
// 2. Cuenta cuántos productos están agotados.
// 3. Crea una copia y aumenta en 5 el stock de los agotados.
// 4. Sustituye por cero los valores negativos de una segunda copia.
// 5. Comprueba que el original no ha cambiado.
// 6. Explica modificar stock[i] frente a const copia = stock.
// Las respuestas teóricas están en README.md.

// Ejercicio 6. Modificación controlada de un inventario

const stock = [12, 0, 5, 3, 0, 18, 2];

// 1. Muestra las posiciones cuyo stock sea cero.
// 2. Cuenta cuántos productos están agotados.
let agotados = 0;

for (let i = 0;i<stock.length;i++) {
    if(stock[i] == 0) {
        console.log("Producto agotado en la posición: ", i);
        agotados++;
    } // Fin If
} // Fin for
console.log("Total de productos agotados: ", agotados);

// 3. Crea una copia del array y aumenta en 5 unidades el stock de los productos agotados.
let copia1 = [...stock];

for (let i = 0;i<copia1.length;i++) {
    if(copia1[i] == 0) {
        copia1[i] += 5;
    } // Fin if
} // Fin for
console.log(copia1);

// 4. Sustituye por cero los valores negativos de una segunda copia.
// (Como el array original no tiene negativos, creamos la copia y metemos alguno o partimos de ella para probarlo)
const copia2 = [...stock];
copia2[1] = -3; // Metemos un negativo de prueba en la copia
copia2[4] = -1; // Metemos otro negativo de prueba en la copia

for (let i = 0; i < copia2.length; i++) {
    if (copia2[i] < 0) {
        copia2[i] = 0;
    } // Fin if
} // Fin for
console.log(copia2);

// 5. Comprueba que el array original no ha cambiado.
console.log("Array original stock: ", stock);

// El 6 está en el readme