// Ejercicio 09 - Análisis de notas de un grupo
// ENUNCIADO
// Un profesor almacena las calificaciones de su grupo en un array y necesita generar un resumen de los resultados.
// Apartados y condiciones:
// 1. Implementa obtenerNotaMaxima, obtenerNotaMinima, calcularMedia y contarAprobados (>= 5).
// 2. Usa Math.max y Math.min adecuadamente y callbacks flecha.
// 3. Muestra los cuatro resultados y comprueba que no cambia el original.
// 4. Explica obtener una nota frente a agregar la colección.
// Las respuestas teóricas están en README.md.

const notas = [4.5, 7, 8.25, 3.75, 9, 6.5, 5, 2.5];
// APARTADO: 1. Implementa obtenerNotaMaxima, obtenerNotaMinima, calcularMedia y contarAprobados.
function obtenerNotaMaxima(notas) { return Math.max(...notas); }
function obtenerNotaMinima(notas) { return Math.min(...notas); }
function calcularMedia(notas) {
    return notas.reduce((suma, nota) => suma + nota, 0) / notas.length;
}
function contarAprobados(notas) { return notas.filter(nota => nota >= 5).length; }
const copia = [...notas];
// APARTADO: 2. Muestra los cuatro resultados por consola.
console.log("Máxima:", obtenerNotaMaxima(notas));
console.log("Mínima:", obtenerNotaMinima(notas));
console.log("Media:", calcularMedia(notas));
console.log("Aprobados:", contarAprobados(notas));
// APARTADO: 3. Comprueba que las funciones no modifican el array original.
let iguales = true;
for (let i = 0; i < notas.length; i++) if (notas[i] !== copia[i]) iguales = false;
console.log("Original intacto:", iguales, notas);
