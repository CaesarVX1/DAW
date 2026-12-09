// Ejercicio 05 - Analiza el ámbito de las variables
// ENUNCIADO
// Analiza el código de partida sin ejecutarlo inicialmente.
// Apartados y condiciones:
// 1. Predice los valores por consola antes de ejecutar.
// 2. Explica por qué el precio global no cambia; intenta acceder a descuento desde fuera y explica.
// 3. Modifica para usar precio global en la interna; añade otra variable homónima en otro ámbito y explica cuál se usa.
// 4. Distingue declarar, acceder y modificar.
// Las respuestas teóricas están en README.md.

// APARTADO: 1. Analiza el código original e indica qué valores muestra por consola.
const precio = 100;
function calcular() {
    const precio = 80;
    function aplicarDescuento() {
        const descuento = 10;
        return precio - descuento;
    }
    return aplicarDescuento();
}
console.log(precio);
console.log(calcular());
// Probamos el acceso fuera de su ámbito sin detener el resto del programa.
// APARTADO: 3. Intenta acceder a descuento desde fuera de aplicarDescuento().
try {
    console.log(descuento);
} catch (error) {
    console.log("No se puede acceder a descuento:", error.name);
}
// Segunda versión: al quitar el precio local, la interna utiliza el global.
// APARTADO: 4. Modifica el código para que la interna utilice el precio global.
function calcularConGlobal() {
    function aplicarDescuento() {
        const descuento = 10;
        return precio - descuento;
    }
    return aplicarDescuento();
}
console.log("Usando el global:", calcularConGlobal());
// APARTADO: 5. Añade una variable con el mismo nombre en otro ámbito.
{
    const precio = 50;
    console.log("Precio del bloque:", precio);
}
console.log("Precio fuera del bloque:", precio);
