// Ejercicio 03 - Pedido con parámetros opcionales
// ENUNCIADO
// Una tienda aplica un descuento opcional a sus pedidos. Cuando no se indica, debe considerarse del 0 %.
// Apartados y condiciones:
// 1. Crea calcularImporte con precio unitario, unidades y descuento opcional por defecto 0.
// 2. Prueba con dos y tres argumentos y compara con comprobar undefined manualmente.
// 3. Explica por qué calcularImporte(20, 3) funciona.
// Las respuestas teóricas están en README.md.

// APARTADO: 1. Crea calcularImporte con un descuento opcional de 0 %.
function calcularImporte(precio, cantidad, descuento = 0) {
    return precio * cantidad * (1 - descuento / 100);
}
// APARTADO: 3. Compara con otra versión que compruebe undefined manualmente.
function calcularImporteManual(precio, cantidad, descuento) {
    if (descuento === undefined) descuento = 0;
    return precio * cantidad * (1 - descuento / 100);
}
// APARTADO: 2. Prueba llamadas con dos y tres argumentos.
console.log("Sin descuento:", calcularImporte(20, 3), calcularImporteManual(20, 3));
console.log("Con descuento:", calcularImporte(20, 3, 10), calcularImporteManual(20, 3, 10));
