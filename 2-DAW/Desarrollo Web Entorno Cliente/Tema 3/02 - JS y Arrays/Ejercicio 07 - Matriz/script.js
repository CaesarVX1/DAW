// Ejercicio 07 - Matriz
// ENUNCIADO
// Cada fila representa un aula y cada columna un tipo de incidencia.
// Apartados y condiciones:
// 1. Muestra cada valor con fila y columna.
// 2. Calcula el total por aula.
// 3. Calcula el total por tipo de incidencia.
// 4. Localiza el aula con más incidencias.
// 5. Cuenta posiciones con un valor superior a 2.
// 6. Añade una nueva fila y recalcula los totales.
// Las respuestas teóricas están en README.md.

// Ejercicio 7. Matriz

const incidencias = [[0, 2, 1, 0], [3, 0, 0, 1], [0, 1, 4, 2]];

// 1. Muestra cada valor indicando la fila y la columna.
console.log("--- Valores de la matriz ---");
for (let fila = 0; fila < incidencias.length; fila++) {
    for (let col = 0; col < incidencias[fila].length; col++) {
        console.log("Aula (fila)", fila, "- Tipo (columna)", col, ":", incidencias[fila][col]);
    } // Fin for columnas
} // Fin for filas

// 2. Calcula el total de incidencias por aula.
console.log("--- 2. Total por aula ---");
for (let fila = 0; fila < incidencias.length; fila++) {
    let totalAula = 0;
    for (let col = 0; col < incidencias[fila].length; col++) {
        totalAula += incidencias[fila][col];
    } // Fin for columnas
    console.log("Total incidencias del aula", fila, ":", totalAula);
} // Fin for filas

// 3. Calcula el total de cada tipo de incidencia.
console.log("--- 3. Total por tipo de incidencia ---");
const numColumnas = incidencias[0].length;
for (let col = 0; col < numColumnas; col++) {
    let totalTipo = 0;
    for (let fila = 0; fila < incidencias.length; fila++) {
        totalTipo += incidencias[fila][col];
    } // Fin for filas
    console.log("Total del tipo de incidencia", col, ":", totalTipo);
} // Fin for columnas


// 4. Localiza el aula con mayor número de incidencias.
console.log("--- 4. Aula con mayor número de incidencias ---");
let maxIncidencias = 0;
let aulaMayor = 0;

for (let fila = 0; fila < incidencias.length; fila++) {
    let totalAula = 0;
    for (let col = 0; col < incidencias[fila].length; col++) {
        totalAula += incidencias[fila][col];
    } // Fin for columnas

    if (totalAula > maxIncidencias) {
        maxIncidencias = totalAula;
        aulaMayor = fila;
    } // Fin if
} // Fin for filas
console.log("El aula con más incidencias es el aula", aulaMayor, "con", maxIncidencias, "incidencias.");

// 5. Cuenta cuántas posiciones tienen un valor superior a 2.
console.log("--- 5. Posiciones con valor superior a 2 ---");
let mayoresA2 = 0;

for (let fila = 0; fila < incidencias.length; fila++) {
    for (let col = 0; col < incidencias[fila].length; col++) {
        if (incidencias[fila][col] > 2) {
            mayoresA2++;
        } // Fin if
    } // Fin for columnas
} // Fin for filas
console.log("Posiciones con valor superior a 2:", mayoresA2);

// 6. Añade una nueva fila de incidencias y vuelve a calcular los totales.
console.log("--- 6. Nuevos totales tras añadir una fila ---");
incidencias.push([2, 3, 1, 0]);

// Nuevo total por aula
for (let fila = 0; fila < incidencias.length; fila++) {
    let totalAula = 0;
    for (let col = 0; col < incidencias[fila].length; col++) {
        totalAula += incidencias[fila][col];
    } // Fin for columnas
    console.log("Total incidencias del aula", fila, ":", totalAula);
} // Fin for filas

// Nuevo total por tipo de incidencia
for (let col = 0; col < numColumnas; col++) {
    let totalTipo = 0;
    for (let fila = 0; fila < incidencias.length; fila++) {
        totalTipo += incidencias[fila][col];
    } // Fin for filas
    console.log("Total del tipo de incidencia", col, ":", totalTipo);
} // Fin for columnas