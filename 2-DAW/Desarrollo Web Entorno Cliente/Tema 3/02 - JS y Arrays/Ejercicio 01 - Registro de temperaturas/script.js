// Ejercicio 01 - Registro de temperaturas
// ENUNCIADO
// Una estación meteorológica registra las temperaturas de una jornada.
// Apartados y condiciones:
// 1. Muestra todas las temperaturas con un for tradicional y después con for...of.
// 2. Calcula la media sin utilizar reduce().
// 3. Obtén un array con las temperaturas superiores a la media.
// 4. Crea una copia y añade una nueva temperatura al principio y otra al final sin modificar el original.
// 5. Muestra la tercera y la última temperatura usando dos formas distintas de acceso.
// 6. Comprueba temperaturas.at(-2).
// Las respuestas teóricas están en README.md.

// Ejercicio 1. Registro de temperaturas

const temperaturas = [18.5, 21, 23.5, 19, 16, 25, 22];

// 1. Muestra todas las temperaturas mediante un bucle for tradicional y, después, mediante for...of.
console.log("-- For tradicional --");
for (let i = 0; i < temperaturas.length; i++) {
    console.log("Posición", i, ":", temperaturas[i], "ºC");
} // Fin for

console.log("-- For...of --");
for (let temp of temperaturas) {
    console.log(temp, "ºC ");
} // Fin forof

// 2. Calcula la temperatura media sin utilizar reduce().
let suma = 0;
for(let i = 0; i<temperaturas.length;i++) {
    suma += temperaturas[i];
} // Fin for

let media = suma / temperaturas.length;
console.log("Temperatura media:", media, "ºC");

// 3. Obtén un array con las temperaturas superiores a la media.
let superioresMedia = [];
for (let i = 0;i<temperaturas.length;i++) {
    if(temperaturas[i] > media) {
        superioresMedia.push(temperaturas[i]);
    } // Fin fi
} // Fin for
console.log("Superiores a la media: ", superioresMedia);

// 4. Crea una copia del array y añade una nueva temperatura al principio y otra al final, sin modificar el original
let copiaTemperaturas = [12, ...temperaturas, 40];
console.log("Copia modificada: ", copiaTemperaturas);
console.log("Original: ", temperaturas);

// 5. Muestra la tercera temperatura y la última utilizando dos formas distintas de acceso.
console.log("Tercera (Con corcchetes", temperaturas[2]);
console.log("Tercera (Con el método at", temperaturas.at(2));

console.log("Última (Con el length -1): ", temperaturas[temperaturas.length-1]);
console.log("Última temperatura (Con at -1 literal)", temperaturas.at(-1));

// 6. Comprueba qué ocurre al usar temperaturas.at(-2);
console.log("at(-2) devuelve la penúltima: ", temperaturas.at(-2));