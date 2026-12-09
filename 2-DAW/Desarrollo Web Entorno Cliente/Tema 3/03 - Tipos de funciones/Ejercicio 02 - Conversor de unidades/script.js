// Ejercicio 02 - Conversor de unidades
// ENUNCIADO
// Un programa de una tienda de electrónica debe convertir temperaturas entre grados Celsius y Fahrenheit.
// Apartados y condiciones:
// 1. Crea celsiusAFahrenheit y fahrenheitACelsius como funciones flecha con retorno implícito cuando sea posible.
// 2. Prueba 0 °C, 100 °C y 32 °F.
// 3. Explica qué ocurre al quitar return en una versión con llaves.
// Las respuestas teóricas están en README.md.

// APARTADO: 1. Implementa ambas conversiones con funciones flecha y retorno implícito.
const celsiusAFahrenheit = celsius => celsius * 9 / 5 + 32;
const fahrenheitACelsius = fahrenheit => (fahrenheit - 32) * 5 / 9;
// APARTADO: 2. Prueba las conversiones con 0 °C, 100 °C y 32 °F.
console.log("0 °C:", celsiusAFahrenheit(0), "°F");
console.log("100 °C:", celsiusAFahrenheit(100), "°F");
console.log("32 °F:", fahrenheitACelsius(32), "°C");
