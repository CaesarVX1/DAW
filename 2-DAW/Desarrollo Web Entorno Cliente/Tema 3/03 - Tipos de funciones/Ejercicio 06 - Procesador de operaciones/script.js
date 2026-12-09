// Ejercicio 06 - Procesador de operaciones
// ENUNCIADO
// Una aplicación debe ejecutar distintas operaciones matemáticas utilizando una única función de procesamiento.
// Apartados y condiciones:
// 1. Define sumar, restar, multiplicar y procesarOperacion mediante funciones flecha.
// 2. procesarOperacion recibe dos números y una función, la ejecuta y devuelve el resultado.
// 3. Prueba las operaciones con los mismos números y añade potencia con Math.pow.
// 4. El enunciado dice "cuatro operaciones" pero inicialmente enumera tres; conserva esta observación y consulta al profesor si hace falta otra.
// 5. Explica función como argumento frente al resultado de llamarla.
// Las respuestas teóricas están en README.md.

// APARTADO: 1. Define sumar, restar, multiplicar y procesarOperacion como funciones flecha.
const sumar = (a, b) => a + b;
const restar = (a, b) => a - b;
const multiplicar = (a, b) => a * b;
const procesarOperacion = (a, b, operacion) => operacion(a, b);
// APARTADO: 4. Añade una operación que calcule la potencia mediante Math.pow().
const potencia = (a, b) => Math.pow(a, b);
// APARTADO: 2 y 3. Pasa cada operación como argumento y pruébalas con los mismos números.
console.log("Suma:", procesarOperacion(4, 2, sumar));
console.log("Resta:", procesarOperacion(4, 2, restar));
console.log("Multiplicación:", procesarOperacion(4, 2, multiplicar));
console.log("Potencia:", procesarOperacion(4, 2, potencia));
