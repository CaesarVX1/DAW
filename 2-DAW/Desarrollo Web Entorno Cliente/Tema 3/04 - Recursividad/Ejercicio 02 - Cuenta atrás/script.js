// Ejercicio 02 - Cuenta atrás
// ENUNCIADO
// Muestra una cuenta atrás recursiva desde un entero positivo hasta cero, con salida ...5... hasta ...0... y plantilla de cadena. Sin bucles; caso base y reducción del parámetro.
// No se permiten variables globales.
// Las respuestas teóricas están en README.md.

// APARTADO: Muestra desde un entero positivo hasta cero con recursividad y template literal.
function cuentaAtras(i) {
    if (!Number.isInteger(i) || i < 0) throw new Error("Entrada inválida");
    console.log(`...${i}...`);
    // APARTADO: Caso base: detén las llamadas al llegar a cero.
    if (i === 0) return;
    // APARTADO: Caso recursivo: reduce el parámetro en cada llamada.
    cuentaAtras(i - 1);
}
cuentaAtras(5);
