// Ejercicio 04 - Sistema de control de acceso simulado
// ENUNCIADO
// Permite el acceso cuando el usuario exista en la lista, tenga al menos 18 años y la cuenta esté activa.
// Apartados y condiciones:
// 1. Normaliza el nombre para evitar diferencias entre mayúsculas y minúsculas.
// 2. Comprueba si el usuario está registrado.
// 3. Muestra un mensaje distinto para cada causa de denegación.
// 4. Declara una variable dentro de un bloque y comprueba su ámbito.
// 5. Modifica los datos para probar todos los resultados.
// 6. Condición: usa operadores lógicos, includes() y bloques if...else.
// Las respuestas teóricas están en README.md.

// Ejercicio 4. Sistema de control de acceso simulado

const usuarios = ["ana", "luis", "marta", "pedro"];
const usuarioIntroducido = "Marta";
const edad = 19;
const cuentaActiva = true;

// 1. Normaliza el nombre introducido para evitar diferencias entre mayúsculas y minúsculas.
let usuarioNormalizado = usuarioIntroducido.toLowerCase();

// 2. Comprueba que el usuario esté registrado
let estaRegistrado;
if(usuarios.includes(usuarioNormalizado)) {
    estaRegistrado = true;
} else {
    estaRegistrado = false;
} // Fin if else
console.log("Usuario registrado: ", estaRegistrado);

if(estaRegistrado == false) {
    console.log("Acceso denegado: El usuario no está en la lista");
} else if (edad < 18) {
    console.log("Acceso denegado, tienes que tener al menos 18 años");
} else if (cuentaActiva == false) {
    console.log("La cuenta no está activa");
} else {
    // Hacer una variable en un bloque y comprobar desde donde se puede usar
    let mensajeBloque = "Acceso de concedida. Bienvenido " + usuarioNormalizado;
    console.log(mensajeBloque);
}
// console.log(mensajeBloque);

// Apartado 5
// Pruebas hechas cambiando las variables iniciales
// Con usuarioIntroducido = Carlos sale Acceso denegado, no estás en la lista...""
// Con edad = 15 sale "Acceso denegado, tienes que ser mayor de edad..."
// Con cuentaActiva = false sale que acceso denegado por no tener la cuenta activa
// Y con los originales sale concedido y el mensaje de bienvenida
console.log("Cumple todos los requisitos:", estaRegistrado && edad >= 18 && cuentaActiva);
console.log("Fuera del bloque, mensajeBloque:", typeof mensajeBloque);
