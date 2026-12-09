// Ejercicio 07 - Suma de argumentos variables
// ENUNCIADO
// Se necesita una función capaz de sumar cualquier cantidad de números sin definir un parámetro para cada uno.
// Apartados y condiciones:
// 1. Implementa sumarNumeros con parámetros resto y devuelve la suma.
// 2. Prueba sin argumentos, con uno y con cinco.
// 3. Crea versión tradicional con arguments; explica su diferencia en flechas y compara ventajas.
// Las respuestas teóricas están en README.md.

// APARTADO: 1. Implementa sumarNumeros utilizando parámetros resto y devuelve la suma.
function sumarNumeros(...numeros) {
    let suma = 0;
    for (let numero of numeros) suma += numero;
    return suma;
}
// APARTADO: 3. Implementa otra versión tradicional que utilice arguments.
function sumarConArguments() {
    let suma = 0;
    for (let i = 0; i < arguments.length; i++) suma += arguments[i];
    return suma;
}
// APARTADO: 2. Prueba sin argumentos, con uno y con cinco.
console.log("Sin argumentos:", sumarNumeros(), sumarConArguments());
console.log("Con uno:", sumarNumeros(7), sumarConArguments(7));
console.log("Con cinco:", sumarNumeros(1, 2, 3, 4, 5), sumarConArguments(1, 2, 3, 4, 5));
