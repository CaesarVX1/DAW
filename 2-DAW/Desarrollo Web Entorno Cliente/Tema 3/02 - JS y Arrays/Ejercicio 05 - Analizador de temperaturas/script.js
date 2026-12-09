// Ejercicio 05 - Analizador de temperaturas
// ENUNCIADO
// Recorre el array de temperaturas y calcula los datos solicitados mediante acumuladores y un bucle.
// Apartados y condiciones:
// 1. Cuenta temperaturas inferiores a 20 °C.
// 2. Cuenta temperaturas entre 20 y 30 °C incluidos.
// 3. Cuenta temperaturas superiores a 30 °C.
// 4. Calcula la máxima y la mínima.
// 5. Comprueba si existe alguna superior a 40 °C.
// 6. Usa acumuladores y un bucle; no uses filter(), map(), reduce(), Math.max() ni Math.min().
// 7. Reto: repite con for...of y compara.
// Las respuestas teóricas están en README.md.

// Contamos con acumuladores sin filter, map, reduce ni Math.max/Math.min.
const temperaturas = [18, 22, 31, 27, 14, 35, 29, 12, 30];
let inferiores = 0;
let intermedias = 0;
let superiores = 0;
let maxima = temperaturas[0];
let minima = temperaturas[0];
let supera40 = false;
for (let i = 0; i < temperaturas.length; i++) {
    if (temperaturas[i] < 20) inferiores++;
    else if (temperaturas[i] <= 30) intermedias++;
    else superiores++;
    if (temperaturas[i] > maxima) maxima = temperaturas[i];
    if (temperaturas[i] < minima) minima = temperaturas[i];
    if (temperaturas[i] > 40) supera40 = true;
}
console.log("Con for:", inferiores, intermedias, superiores, maxima, minima, supera40);
// Reto: repetimos los cálculos con for...of.
let inferiores2 = 0, intermedias2 = 0, superiores2 = 0;
let maxima2 = temperaturas[0], minima2 = temperaturas[0];
let supera402 = false;
for (let temperatura of temperaturas) {
    if (temperatura < 20) inferiores2++;
    else if (temperatura <= 30) intermedias2++;
    else superiores2++;
    if (temperatura > maxima2) maxima2 = temperatura;
    if (temperatura < minima2) minima2 = temperatura;
    if (temperatura > 40) supera402 = true;
}
console.log("Con for...of:", inferiores2, intermedias2, superiores2, maxima2, minima2, supera402);
