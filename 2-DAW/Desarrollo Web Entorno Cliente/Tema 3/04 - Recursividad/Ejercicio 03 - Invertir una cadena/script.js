// Ejercicio 03 - Invertir una cadena
// ENUNCIADO
// Devuelve la cadena de prueba invertida mediante recursividad, subcadenas y concatenación. Sin bucles, reverse, split ni join. Contempla texto vacío y de un carácter. Justifica substring si lo usas.
// No se permiten variables globales.
// Las respuestas teóricas están en README.md.

// APARTADO: Devuelve una cadena invertida usando recursividad, sin bucles, reverse, split ni join.
function invertirCadena(texto) {
    // APARTADO: Caso base: contempla cadenas vacías y de un carácter.
    if (texto.length <= 1) return texto;
    // substring(1) devuelve el texto sin su primer carácter.
    // APARTADO: Reduce la cadena y reconstruye el resultado mediante concatenación y return.
    return invertirCadena(texto.substring(1)) + texto[0];
}
function probar() {
    const texto = "El perro de San Roque no tiene rabo porque Ramón Ramírez se lo ha cortado";
    console.log(invertirCadena(texto));
    console.log("Vacía:", invertirCadena(""));
    console.log("Un carácter:", invertirCadena("A"));
}
probar();
