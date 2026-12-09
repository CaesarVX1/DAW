// Ejercicio 02 - Bucle de arrays
// ENUNCIADO
// Una instalación dispone de varios equipos con distintas potencias. Todos funcionan durante las mismas horas.
// Apartados y condiciones:
// 1. Calcula el consumo diario de cada equipo, suponiendo las mismas horas de funcionamiento.
// 2. Calcula el coste diario de cada equipo.
// 3. Muestra por consola qué equipos consumen más de 1 kWh al día.
// 4. Indica el coste total de todos los equipos.
// 5. Comenta las operaciones y decisiones.
// 6. Condición: utiliza for e if. No utilices map() ni reduce().
// Las respuestas teóricas están en README.md.

// Ejercicio 2. Bucle de arrays

const potencias = [120, 250, 80, 450, 150];
const horas = 6;
const precioKWh = 0.18;

// Calcule el consumo diario de cada equipo, suponiendo que todos funcionan durante las mismas horas.
let consumo = [];
let costeTotal = 0;

// Recorremos el array
for(let i = 0;i<potencias.length;i++) {
    // Paso de W a kW y multiplico por las horas de uso
    consumo[i] = (potencias[i]/1000)*horas;
    // Calculamos el coste diario multiplicando el consumo por el precio del KWh
    let coste = consumo[i]*precioKWh;
    // Sumamos el coste de este equipo 
    costeTotal += coste;
    
    console.log("El equipo en posición", i, "consume: ", consumo[i], "KWh", " y cuesta: ", coste);   
    // Comprobamos mediante un bloque if si el equipo supera el umbral de 1 kWh al día
    if (consumo[i] > 1) {
        console.log("  -> AVISO: El equipo en posición", i, "(", potencias[i], "W ) consume más de 1 kWh al día.");
    } // Fin if 
} // Fin for

// 4. Mostramos el coste total de toda la instalación al finalizar el recorrido
console.log("Coste total diario de todos los equipos:", costeTotal, "€");