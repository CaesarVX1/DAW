// Ejercicio 08 - Gestión de temperaturas
// ENUNCIADO
// Una estación meteorológica almacena las temperaturas registradas durante varios días en un array.
// Apartados y condiciones:
// 1. Crea temperaturas con 18.5, 21, 19.2, 25.4 y 17.8.
// 2. Muestra longitud, primera y última por índices; cambia tercer día a 20.
// 3. Añade al final, elimina primera, recorre y muestra.
// 4. Explica acceso fuera de rango; modifica una copia y comprueba el original.
// Las respuestas teóricas están en README.md.

const temperaturas = [18.5, 21, 19.2, 25.4, 17.8];
// APARTADO: 1. Muestra el número de elementos del array.
console.log("Cantidad:", temperaturas.length);
// APARTADO: 2. Accede a la primera y última temperatura mediante índices.
console.log("Primera:", temperaturas[0]);
console.log("Última:", temperaturas[temperaturas.length - 1]);
// APARTADO: 3. Cambia la temperatura del tercer día a 20.
temperaturas[2] = 20;
// APARTADO: 4. Añade una temperatura al final y elimina la primera.
temperaturas.push(23);
temperaturas.shift();
// APARTADO: 5. Recorre el array y muestra cada temperatura.
for (let i = 0; i < temperaturas.length; i++) console.log(temperaturas[i]);
// APARTADO: 6. Comprueba el acceso a un índice inexistente.
console.log("Índice inexistente:", temperaturas[100]);
// APARTADO: 7. Crea una copia, modifícala y comprueba si afecta al original.
const copia = [...temperaturas];
copia[0] = 99;
console.log("Copia:", copia);
console.log("Original sin el cambio de la copia:", temperaturas);
