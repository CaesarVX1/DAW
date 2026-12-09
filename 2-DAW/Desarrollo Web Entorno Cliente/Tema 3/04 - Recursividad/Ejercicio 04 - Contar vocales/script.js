// Ejercicio 04 - Contar vocales
// ENUNCIADO
// Cuenta recursivamente las vocales del texto de prueba, también mayúsculas y acentuadas. Reduce la cadena en un carácter por llamada. Sin bucles ni expresiones regulares ni métodos que cuenten o filtren vocales directamente.
// No se permiten variables globales.
// Las respuestas teóricas están en README.md.

// APARTADO: Devuelve el total de vocales, incluidas mayúsculas y acentuadas, sin bucles ni expresiones regulares.
function contarVocales(texto) {
    // APARTADO: Caso base: la cadena vacía no contiene vocales.
    if (texto.length === 0) return 0;
    // Convertimos un carácter a minúscula para no repetir las comparaciones.
    const letra = texto[0].toLowerCase();
    let cantidad = 0;
    if (letra === "a" || letra === "e" || letra === "i" || letra === "o" || letra === "u" ||
        letra === "á" || letra === "é" || letra === "í" || letra === "ó" || letra === "ú") {
        cantidad = 1;
    }
    // APARTADO: Reduce la cadena en un carácter y suma el resultado de la siguiente llamada.
    return cantidad + contarVocales(texto.substring(1));
}
function probar() {
    const texto = "El perro de San Roque no tiene rabo porque Ramón Ramírez se lo ha cortado";
    console.log("Vocales:", contarVocales(texto));
    console.log("Vacía:", contarVocales(""));
    console.log("Todas las vocales:", contarVocales("aeiouAEIOUáéíóúÁÉÍÓÚ"));
}
probar();
