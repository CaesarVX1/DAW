// Ejercicio 01 - Matrioskas
// ENUNCIADO
// Explica qué le ocurre al array del ejemplo que usa pop. Corrige la función sin copiar el array fuera de ella ni restaurarlo después. Prueba también Grande, Mediana, Pequeña y Diminuta.
// No se permiten variables globales.
// Las respuestas teóricas están en README.md.

// APARTADO: 2. Corrige la función para no vaciar el array; la copia debe hacerse dentro.
function quitarN(matrioska) {
    console.log(`quedan ${matrioska.length}`);
    if (matrioska.length === 0) return;
    // Creamos la copia dentro de la función y quitamos el último elemento de la copia.
    const copia = matrioska.slice();
    copia.pop();
    return quitarN(copia);
}
function probar() {
    // APARTADO: 1. Comprueba si se puede usar el array después de la llamada recursiva.
    const numeros = [1, 2, 3, 4, 5];
    quitarN(numeros);
    console.log("Números después:", numeros);
    // APARTADO: 3. Prueba también con cadenas: Grande, Mediana, Pequeña y Diminuta.
    const matrioskaOriginal = ["Grande", "Mediana", "Pequeña", "Diminuta"];
    quitarN(matrioskaOriginal);
    console.log("Textos después:", matrioskaOriginal);
}
probar();
