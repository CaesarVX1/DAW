// Ejercicio 06 - Fibonacci
// ENUNCIADO
// Devuelve Fibonacci con casos base 0 y 1 y dos llamadas recursivas. Sin bucles; valida entero no negativo. Implementa también una versión con caché como la vista en clase.
// No se permiten variables globales.
// Las respuestas teóricas están en README.md.

// APARTADO: Parte 1. Fibonacci recursivo con casos base 0 y 1 y validación de entrada.
function fibonacci(n) {
    if (!Number.isInteger(n) || n < 0) throw new Error("Entrada inválida");
    if (n === 0) return 0;
    if (n === 1) return 1;
    // APARTADO: Realiza dos llamadas recursivas y devuelve su suma.
    return fibonacci(n - 1) + fibonacci(n - 2);
}
// La caché pertenece a esta función, no es una variable global.
// APARTADO: Parte 2. Implementa la optimización con caché vista en clase.
function fibonacciMemo() {
    const cache = {};
    return function fib(n) {
        if (!Number.isInteger(n) || n < 0) throw new Error("Entrada inválida");
        if (n === 0) return 0;
        if (n === 1) return 1;
        if (n in cache) return cache[n];
        cache[n] = fib(n - 1) + fib(n - 2);
        return cache[n];
    };
}
// APARTADO: Comprueba las dos versiones y que no se usen variables globales.
function probar() {
    const fib = fibonacciMemo();
    console.log("Casos base:", fibonacci(0), fibonacci(1));
    console.log("Sin caché:", fibonacci(10));
    console.log("Con caché:", fib(10));
    console.log("Coinciden:", fibonacci(10) === fib(10));
    console.log("Fibonacci 50 con caché:", fib(50));
    try { fibonacci(-1); } catch (error) { console.log(error.message); }
    try { fib(1.5); } catch (error) { console.log(error.message); }
}
probar();
