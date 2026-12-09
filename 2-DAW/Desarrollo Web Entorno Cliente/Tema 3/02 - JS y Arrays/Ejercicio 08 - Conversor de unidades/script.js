// Ejercicio 08 - Conversor de unidades
// ENUNCIADO
// Convierte las distancias en kilómetros a metros y compara distintas formas de transformar el array.
// Apartados y condiciones:
// 1. Convierte las distancias a metros con un bucle.
// 2. Repite con map().
// 3. Guarda los resultados en variables diferentes.
// 4. Comprueba que los arrays tienen el mismo contenido.
// 5. Comprueba que el original permanece intacto.
// 6. Repite la transformación con una función flecha.
// Las respuestas teóricas están en README.md.

const distanciasKm = [1.5, 3, 7.2, 10, 0.8];
// APARTADO: 1. Convierte las distancias a metros utilizando un bucle.
let metrosBucle = [];
for (let i = 0; i < distanciasKm.length; i++) {
    metrosBucle.push(distanciasKm[i] * 1000);
}
// APARTADO: 2. Repite la operación con map(), guardando el resultado en otra variable.
const metrosMap = distanciasKm.map(function (km) {
    return km * 1000;
});
// APARTADO: 6. Repite la transformación utilizando una función flecha.
const metrosFlecha = distanciasKm.map(km => km * 1000);
// APARTADO: 4. Comprueba que los arrays obtenidos tienen el mismo contenido.
let iguales = true;
for (let i = 0; i < metrosBucle.length; i++) {
    if (metrosBucle[i] !== metrosMap[i] || metrosMap[i] !== metrosFlecha[i]) iguales = false;
}
console.log("Bucle:", metrosBucle);
console.log("Map:", metrosMap);
console.log("Flecha:", metrosFlecha);
console.log("Mismo contenido:", iguales);
// APARTADO: 5. Comprueba que el array original permanece intacto.
console.log("Original intacto:", distanciasKm);
