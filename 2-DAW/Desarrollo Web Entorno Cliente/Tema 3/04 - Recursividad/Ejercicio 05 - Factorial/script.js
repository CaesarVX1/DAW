// Ejercicio 05 - Factorial
// ENUNCIADO
// Devuelve el factorial mediante recursividad, sin bucles, con caso base y reducción del parámetro. Valida entero no negativo y lanza throw new Error si no lo es.
// No se permiten variables globales.
// Las respuestas teóricas están en README.md.

// APARTADO: Devuelve el factorial de un entero no negativo mediante recursividad.
function factorial(n) {
    // APARTADO: Valida la entrada y lanza throw new Error() si no es válida.
    if (!Number.isInteger(n) || n < 0) throw new Error("Entrada inválida");
    // APARTADO: Caso base: 0! es 1.
    if (n === 0) return 1;
    // APARTADO: Caso recursivo: reduce n y devuelve el producto.
    return n * factorial(n - 1);
}
console.log("0!:", factorial(0));
console.log("1!:", factorial(1));
console.log("5!:", factorial(5));
function probarErrores() {
    try { factorial(-1); } catch (error) { console.log(error.message); }
    try { factorial(2.5); } catch (error) { console.log(error.message); }
}
probarErrores();
