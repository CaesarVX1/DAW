// Ejercicio 04 - Calculadora de estadísticas
// ENUNCIADO
// Un programa necesita calcular estadísticas básicas a partir de tres valores numéricos.
// Apartados y condiciones:
// 1. Crea calcularEstadisticas para tres números: suma, media y mayor.
// 2. Reutiliza una auxiliar para la media; usa Math.max y Math.round para mostrar media con dos decimales.
// 3. Compara máximo con condicionales y distingue funciones propias y predefinidas.
// Las respuestas teóricas están en README.md.

// APARTADO: 1. Crea una función auxiliar para calcular la media.
function calcularMedia(a, b, c) {
    return (a + b + c) / 3;
}
// APARTADO: 2. Devuelve suma, media y mayor; reutiliza la auxiliar y usa Math.max().
function calcularEstadisticas(a, b, c) {
    return { suma: a + b + c, media: calcularMedia(a, b, c), mayor: Math.max(a, b, c) };
}
// APARTADO: 4. Compara Math.max() con una solución que utilice condicionales.
function mayorCondicional(a, b, c) {
    let mayor = a;
    if (b > mayor) mayor = b;
    if (c > mayor) mayor = c;
    return mayor;
}
const resultado = calcularEstadisticas(5, 8, 10);
console.log("Suma:", resultado.suma);
// APARTADO: 3. Usa Math.round() para mostrar la media redondeada a dos decimales.
console.log("Media con dos decimales:", Math.round(resultado.media * 100) / 100);
console.log("Mayor:", resultado.mayor);
console.log("Mayor con if:", mayorCondicional(5, 8, 10));
