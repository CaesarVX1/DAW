// Ejercicio 03 - Validación de datos de un formulario
// ENUNCIADO
// Un formulario web recibe una edad y una nota como texto, junto con la aceptación de condiciones.
// Apartados y condiciones:
// 1. Muestra el tipo de cada variable con typeof.
// 2. Convierte la edad a entero y la nota a decimal.
// 3. Comprueba si la edad es igual o superior a 18.
// 4. Comprueba si la nota está entre 0 y 10 incluidos.
// 5. Determina si puede enviarse: edad válida, nota válida y aceptación de condiciones.
// 6. Repite las comprobaciones con "diecisiete" como edad y explica los resultados.
// Las respuestas teóricas están en README.md.

// Ejercicio 3. Validación de datos de un formulario

const edadTexto = "17";
const notaTexto = "6.5";
const aceptaCondiciones = true;

// 1. Muestra el tipo de cada variable mediante typeof.
console.log("Tipo de edadTexto: ", typeof edadTexto);
console.log("Tipo de notaTexto: ", typeof notaTexto);
console.log("Tipo de aceptaCondiciones: ", typeof aceptaCondiciones);

// 2. Convierte la edad a número entero y la nota a número decimal.
let edad = parseInt(edadTexto);
let nota = parseFloat(notaTexto);

// 3. Comprueba si la edad es igual o superior a 18
let edadValida;
if(edad >= 18) {
    edadValida = true;
} else {
    edadValida = false;
} // Fin if else
console.log("La edad es válida? → ", edadValida);

// 4. Comprueba si la nota está entre 0 y 10, ambos incluidos
let notaValida;
if(nota >= 0 && nota <= 10) {
    notaValida = true;
} else {
    notaValida = false;
} // Fin if else
console.log("La nota es válida? →", notaValida);

// 5. Determina si el formulario puede enviarse, debe tener una edad válida, una nota válida y la aceptación de condiciones
let puedeEnviarse;
if(edadValida == true && notaValida == true && aceptaCondiciones == true) {
    puedeEnviarse = true;
} else {
    puedeEnviarse = false;
} // Fin fielse
console.log("Se puede enviar el formulario? → ", puedeEnviarse);


// 6. Repite las comprobaciones con "diecisiete" como edad y explica los resultados
console.log("Prueba con el diecisiete");
edad = parseInt("diecisiete");

if(edad >= 18) {
    edadValida = true;
} else {
    edadValida = false;
} // Fin ifelse;

if(edadValida == true && notaValida == true && aceptaCondiciones == true) {
    puedeEnviarse = true;
} else {
    puedeEnviarse = false;
} // Fin fielse
console.log("Se puede enviar el formulario? → ", puedeEnviarse);
console.log("Edad tras parseInt: ", edad);
console.log("Edad válida? ", edadValida);
console.log("Se puede enviar el form? ", puedeEnviarse);

