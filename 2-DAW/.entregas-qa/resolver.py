from pathlib import Path
import re
base=Path('Desarrollo Web Entorno Cliente/Tema 3')
a=base/'02 - JS y Arrays'; f=base/'03 - Tipos de funciones'; r=base/'04 - Recursividad'
def folder(g,n): return next(g.glob(f'Ejercicio {n:02d} - *'))
def js(g,n,code): (folder(g,n)/'script.js').write_text(code.strip()+'\n',encoding='utf-8')
def answer(g,n,text):
 p=folder(g,n)/'README.md';old=p.read_text(encoding='utf-8') if p.exists() else '# '+p.parent.name+'\n'
 # Mantener enunciado y sustituir las preguntas vacías por las respuestas.
 old=old.split('## Preguntas y respuestas')[0].split('## Respuestas')[0]
 p.write_text(old.rstrip()+'\n\n## Preguntas y respuestas\n\n'+text.strip()+'\n',encoding='utf-8')

# Arrays: conservar las soluciones existentes que ya cumplen el enunciado.
p=folder(a,6)/'script.js';p.write_text(p.read_text(encoding='utf-8').replace('copia[i] += 5','copia1[i] += 5'),encoding='utf-8')
js(a,5,'''
// Contamos con acumuladores sin filter, map, reduce ni Math.max/Math.min.
const temperaturas = [18, 22, 31, 27, 14, 35, 29, 12, 30];
let inferiores = 0;
let intermedias = 0;
let superiores = 0;
let maxima = temperaturas[0];
let minima = temperaturas[0];
let supera40 = false;
for (let i = 0; i < temperaturas.length; i++) {
    if (temperaturas[i] < 20) inferiores++;
    else if (temperaturas[i] <= 30) intermedias++;
    else superiores++;
    if (temperaturas[i] > maxima) maxima = temperaturas[i];
    if (temperaturas[i] < minima) minima = temperaturas[i];
    if (temperaturas[i] > 40) supera40 = true;
}
console.log("Con for:", inferiores, intermedias, superiores, maxima, minima, supera40);
// Reto: repetimos los cálculos con for...of.
let inferiores2 = 0, intermedias2 = 0, superiores2 = 0;
let maxima2 = temperaturas[0], minima2 = temperaturas[0];
let supera402 = false;
for (let temperatura of temperaturas) {
    if (temperatura < 20) inferiores2++;
    else if (temperatura <= 30) intermedias2++;
    else superiores2++;
    if (temperatura > maxima2) maxima2 = temperatura;
    if (temperatura < minima2) minima2 = temperatura;
    if (temperatura > 40) supera402 = true;
}
console.log("Con for...of:", inferiores2, intermedias2, superiores2, maxima2, minima2, supera402);
''')
answer(a,5,'### ¿Cómo se comparan las dos soluciones?\nAmbas dan 3 temperaturas inferiores a 20, 4 entre 20 y 30 y 2 superiores a 30. La máxima es 35 y la mínima 12; ninguna supera 40. Con for usamos el índice y con for...of obtenemos directamente cada temperatura.')
js(a,8,'''
const distanciasKm = [1.5, 3, 7.2, 10, 0.8];
let metrosBucle = [];
for (let i = 0; i < distanciasKm.length; i++) {
    metrosBucle.push(distanciasKm[i] * 1000);
}
const metrosMap = distanciasKm.map(function (km) {
    return km * 1000;
});
const metrosFlecha = distanciasKm.map(km => km * 1000);
let iguales = true;
for (let i = 0; i < metrosBucle.length; i++) {
    if (metrosBucle[i] !== metrosMap[i] || metrosMap[i] !== metrosFlecha[i]) iguales = false;
}
console.log("Bucle:", metrosBucle);
console.log("Map:", metrosMap);
console.log("Flecha:", metrosFlecha);
console.log("Mismo contenido:", iguales);
console.log("Original intacto:", distanciasKm);
''')
answer(a,8,'### ¿Qué devuelve map()? ¿Qué pasa sin return con llaves?\nDevuelve un array nuevo con el resultado del callback para cada elemento. Si usamos llaves y no escribimos return, cada llamada devuelve undefined y el nuevo array contiene esos valores.\n\nLas tres conversiones dan [1500, 3000, 7200, 10000, 800]. El original conserva los kilómetros.')
js(a,9,'''
const equipos = [
    { nombre: "PC01", ram: 8, precio: 450 },
    { nombre: "PC02", ram: 16, precio: 700 },
    { nombre: "PC03", ram: 4, precio: 300 },
    { nombre: "PC04", ram: 32, precio: 1100 }
];
const nuevosEquipos = equipos.map(equipo => {
    let categoria;
    if (equipo.ram === 4) categoria = "Básica";
    else if (equipo.ram <= 16) categoria = "Media";
    else categoria = "Alta";
    // Devolvemos un objeto nuevo sin cambiar el equipo original.
    return { nombre: equipo.nombre, ram: equipo.ram, precioIVA: equipo.precio * 1.21, categoria: categoria };
});
console.log("Con IVA y categoría:", nuevosEquipos);
console.log("Originales:", equipos);
''')
answer(a,9,'### ¿Por qué devolver un objeto en cada callback?\nPorque cada posición del nuevo array debe guardar juntas las propiedades de un equipo. El objeto nuevo conserva nombre y ram y calcula precioIVA y categoria. No asignamos valores al objeto original, así que sus precios siguen siendo 450, 700, 300 y 1100.\n\nLos precios con IVA son 544,50; 847; 363 y 1331 €. Las categorías son Media, Media, Básica y Alta.')
# Añadir un operador lógico al ejemplo de acceso y comprobar el ámbito sin provocar un error sin capturar.
p=folder(a,4)/'script.js';t=p.read_text(encoding='utf-8');t+='\nconsole.log("Cumple todos los requisitos:", estaRegistrado && edad >= 18 && cuentaActiva);\nconsole.log("Fuera del bloque, mensajeBloque:", typeof mensajeBloque);\n';p.write_text(t,encoding='utf-8')

js(f,1,'''
function calcularPrecioFinal(precio, descuento) {
    return precio - precio * descuento / 100;
}
const calcularPrecioFinalFlecha = (precio, descuento) => precio - precio * descuento / 100;
console.log("Producto 1:", calcularPrecioFinal(100, 20), calcularPrecioFinalFlecha(100, 20));
console.log("Producto 2:", calcularPrecioFinal(50, 10), calcularPrecioFinalFlecha(50, 10));
console.log("Producto 3:", calcularPrecioFinal(80, 0), calcularPrecioFinalFlecha(80, 0));
console.log("Coinciden:", calcularPrecioFinal(100,20) === calcularPrecioFinalFlecha(100,20), calcularPrecioFinal(50,10) === calcularPrecioFinalFlecha(50,10), calcularPrecioFinal(80,0) === calcularPrecioFinalFlecha(80,0));
''')
answer(f,1,'Las dos versiones reciben los datos como parámetros y dan los mismos precios: 80, 45 y 80 €. No usan variables globales para guardar los parámetros.')
js(f,2,'''
const celsiusAFahrenheit = celsius => celsius * 9 / 5 + 32;
const fahrenheitACelsius = fahrenheit => (fahrenheit - 32) * 5 / 9;
console.log("0 °C:", celsiusAFahrenheit(0), "°F");
console.log("100 °C:", celsiusAFahrenheit(100), "°F");
console.log("32 °F:", fahrenheitACelsius(32), "°C");
''')
answer(f,2,'### ¿Qué ocurre si quitamos return en una función con llaves?\nLa operación se puede calcular, pero la función no devuelve su resultado y obtenemos undefined. Sin llaves, la expresión de la función flecha se devuelve de forma implícita.\n\n0 °C son 32 °F, 100 °C son 212 °F y 32 °F son 0 °C.')
js(f,3,'''
function calcularImporte(precio, cantidad, descuento = 0) {
    return precio * cantidad * (1 - descuento / 100);
}
function calcularImporteManual(precio, cantidad, descuento) {
    if (descuento === undefined) descuento = 0;
    return precio * cantidad * (1 - descuento / 100);
}
console.log("Sin descuento:", calcularImporte(20, 3), calcularImporteManual(20, 3));
console.log("Con descuento:", calcularImporte(20, 3, 10), calcularImporteManual(20, 3, 10));
''')
answer(f,3,'### Comparación con undefined\nLas dos versiones dan 60 sin descuento y 54 con un descuento del 10 %. El parámetro predeterminado evita escribir el if.\n\n### ¿Por qué funciona calcularImporte(20, 3)?\nEl tercer argumento se omite y se usa el valor 0. Por eso se multiplican 20 por 3 sin aplicar descuento.')
js(f,4,'''
function calcularMedia(a, b, c) {
    return (a + b + c) / 3;
}
function calcularEstadisticas(a, b, c) {
    return { suma: a + b + c, media: calcularMedia(a, b, c), mayor: Math.max(a, b, c) };
}
function mayorCondicional(a, b, c) {
    let mayor = a;
    if (b > mayor) mayor = b;
    if (c > mayor) mayor = c;
    return mayor;
}
const resultado = calcularEstadisticas(5, 8, 10);
console.log("Suma:", resultado.suma);
console.log("Media con dos decimales:", Math.round(resultado.media * 100) / 100);
console.log("Mayor:", resultado.mayor);
console.log("Mayor con if:", mayorCondicional(5, 8, 10));
''')
answer(f,4,'### Math.max frente a condicionales\nAmbas versiones devuelven 10. Math.max es más corto; con if comparamos cada número con el mayor encontrado.\n\n### Funciones propias y predefinidas\ncalcularMedia, calcularEstadisticas y mayorCondicional las definimos nosotros. Math.max y Math.round ya vienen en JavaScript. La suma es 23 y la media redondeada es 7,67.')
js(f,5,'''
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
try {
    console.log(descuento);
} catch (error) {
    console.log("No se puede acceder a descuento:", error.name);
}
// Segunda versión: al quitar el precio local, la interna utiliza el global.
function calcularConGlobal() {
    function aplicarDescuento() {
        const descuento = 10;
        return precio - descuento;
    }
    return aplicarDescuento();
}
console.log("Usando el global:", calcularConGlobal());
{
    const precio = 50;
    console.log("Precio del bloque:", precio);
}
console.log("Precio fuera del bloque:", precio);
''')
answer(f,5,'### Valores del código original\nMuestra 100 y 70. La función usa su precio local de 80 y le resta 10.\n\n### ¿Por qué el precio global no cambia?\nEl precio de dentro es otra variable, aunque se llame igual. No se asigna nada al global.\n\n### Acceso a descuento desde fuera\nDa ReferenceError porque solo existe en aplicarDescuento. El try/catch permite observar el error y continuar.\n\n### Usar el precio global\nAl quitar la declaración local de precio, la función interna utiliza 100 y devuelve 90.\n\n### Otro ámbito\nDentro del bloque se muestra 50; fuera vuelve a mostrarse 100. Declarar crea una variable, acceder consulta su valor y modificar cambia el valor de una variable existente; una const no se puede reasignar.')
js(f,6,'''
const sumar = (a, b) => a + b;
const restar = (a, b) => a - b;
const multiplicar = (a, b) => a * b;
const procesarOperacion = (a, b, operacion) => operacion(a, b);
const potencia = (a, b) => Math.pow(a, b);
console.log("Suma:", procesarOperacion(4, 2, sumar));
console.log("Resta:", procesarOperacion(4, 2, restar));
console.log("Multiplicación:", procesarOperacion(4, 2, multiplicar));
console.log("Potencia:", procesarOperacion(4, 2, potencia));
''')
answer(f,6,'### ¿Por qué recibe una función?\nPara poder decidir qué operación ejecutar con los dos números. Si pasamos sumar(4, 2), estaríamos pasando el número 6 y no una función que procesarOperacion pueda llamar.\n\nCon 4 y 2 los resultados son 6, 2, 8 y 16. El enunciado nombra inicialmente tres operaciones matemáticas; la cuarta probada es la potencia que pide añadir.')
js(f,7,'''
function sumarNumeros(...numeros) {
    let suma = 0;
    for (let numero of numeros) suma += numero;
    return suma;
}
function sumarConArguments() {
    let suma = 0;
    for (let i = 0; i < arguments.length; i++) suma += arguments[i];
    return suma;
}
console.log("Sin argumentos:", sumarNumeros(), sumarConArguments());
console.log("Con uno:", sumarNumeros(7), sumarConArguments(7));
console.log("Con cinco:", sumarNumeros(1, 2, 3, 4, 5), sumarConArguments(1, 2, 3, 4, 5));
''')
answer(f,7,'### ¿Por qué arguments es diferente en una flecha?\nLas funciones flecha no tienen su propio arguments. Si existe uno en una función exterior, lo heredan. Los parámetros resto sí pueden usarse en flechas.\n\n### Ventajas\nLos parámetros resto tienen nombre y son un array, por lo que resultan más claros. arguments permite consultar los argumentos en una función tradicional, pero no es un array completo. Ambas versiones devuelven 0, 7 y 15 en las pruebas.')
js(f,8,'''
const temperaturas = [18.5, 21, 19.2, 25.4, 17.8];
console.log("Cantidad:", temperaturas.length);
console.log("Primera:", temperaturas[0]);
console.log("Última:", temperaturas[temperaturas.length - 1]);
temperaturas[2] = 20;
temperaturas.push(23);
temperaturas.shift();
for (let i = 0; i < temperaturas.length; i++) console.log(temperaturas[i]);
console.log("Índice inexistente:", temperaturas[100]);
const copia = [...temperaturas];
copia[0] = 99;
console.log("Copia:", copia);
console.log("Original sin el cambio de la copia:", temperaturas);
''')
answer(f,8,'### Índice que no existe\nDevuelve undefined. El array tenía inicialmente 5 elementos. Después de cambiar, añadir y eliminar queda [21, 20, 25.4, 17.8, 23].\n\n### Modificar una copia\nCon [...temperaturas] se crea otro array. Al poner 99 en su primera posición, el original sigue empezando por 21.')
js(f,9,'''
const notas = [4.5, 7, 8.25, 3.75, 9, 6.5, 5, 2.5];
function obtenerNotaMaxima(notas) { return Math.max(...notas); }
function obtenerNotaMinima(notas) { return Math.min(...notas); }
function calcularMedia(notas) {
    return notas.reduce((suma, nota) => suma + nota, 0) / notas.length;
}
function contarAprobados(notas) { return notas.filter(nota => nota >= 5).length; }
const copia = [...notas];
console.log("Máxima:", obtenerNotaMaxima(notas));
console.log("Mínima:", obtenerNotaMinima(notas));
console.log("Media:", calcularMedia(notas));
console.log("Aprobados:", contarAprobados(notas));
let iguales = true;
for (let i = 0; i < notas.length; i++) if (notas[i] !== copia[i]) iguales = false;
console.log("Original intacto:", iguales, notas);
''')
answer(f,9,'### Obtener una nota frente a agregar\nObtener una nota es consultar un elemento concreto. Calcular un valor agregado es usar toda la colección para obtener un resumen, como la media.\n\nLa máxima es 9, la mínima 2,5, la media 5,8125 y hay 5 aprobados. Los puntos suspensivos pasan las notas como argumentos separados a Math.max y Math.min. Ninguna de estas funciones modifica el array.')
js(f,10,'''
// El enunciado pide reutilizar el array anterior, aunque allí eran notas.
const precios = [4.5, 7, 8.25, 3.75, 9, 6.5, 5, 2.5];
function incrementarPrecios(precios) { return precios.map(precio => precio * 1.10); }
function seleccionarPrecios(precios) { return precios.filter(precio => precio > 30); }
function calcularTotal(precios) { return precios.reduce((suma, precio) => suma + precio, 0); }
function calcularPrecioMedio(precios) { return calcularTotal(precios) / precios.length; }
function contarProductos(precios) { return precios.filter(precio => precio >= 20).length; }
const copia = [...precios];
console.log("Incrementados:", incrementarPrecios(precios));
console.log("Superiores a 30:", seleccionarPrecios(precios));
console.log("Total:", calcularTotal(precios));
console.log("Media:", calcularPrecioMedio(precios));
console.log("Al menos 20:", contarProductos(precios));
let iguales = true;
for (let i = 0; i < precios.length; i++) if (precios[i] !== copia[i]) iguales = false;
console.log("Original intacto:", iguales, precios);
''')
answer(f,10,'### Transformar, seleccionar y agregar\nmap transforma cada precio y devuelve un array nuevo. filter selecciona los precios que cumplen una condición. reduce acumula los precios para devolver un único total.\n\nSe usa el array del ejercicio 9 porque así lo indica Moodle. Todos sus valores son menores de 20: no hay precios superiores a 30 ni productos de al menos 20. El total es 46,5 y la media 5,8125. El array original no cambia.')

names=['Matrioskas','Cuenta atrás','Invertir una cadena','Contar vocales','Factorial','Fibonacci']
requirements=[
'Explica qué le ocurre al array del ejemplo que usa pop. Corrige la función sin copiar el array fuera de ella ni restaurarlo después. Prueba también Grande, Mediana, Pequeña y Diminuta.',
'Muestra una cuenta atrás recursiva desde un entero positivo hasta cero, con salida ...5... hasta ...0... y plantilla de cadena. Sin bucles; caso base y reducción del parámetro.',
'Devuelve la cadena de prueba invertida mediante recursividad, subcadenas y concatenación. Sin bucles, reverse, split ni join. Contempla texto vacío y de un carácter. Justifica substring si lo usas.',
'Cuenta recursivamente las vocales del texto de prueba, también mayúsculas y acentuadas. Reduce la cadena en un carácter por llamada. Sin bucles ni expresiones regulares ni métodos que cuenten o filtren vocales directamente.',
'Devuelve el factorial mediante recursividad, sin bucles, con caso base y reducción del parámetro. Valida entero no negativo y lanza throw new Error si no lo es.',
'Devuelve Fibonacci con casos base 0 y 1 y dos llamadas recursivas. Sin bucles; valida entero no negativo. Implementa también una versión con caché como la vista en clase.'
]
for n,name in enumerate(names,1):
 d=r/f'Ejercicio {n:02d} - {name}';d.mkdir(parents=True,exist_ok=True)
 (d/'README.md').write_text(f'# Ejercicio {n}. {name}\n\n[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1546198)\n\n## Enunciado\n\n{requirements[n-1]}\n\nNo se permiten variables globales. Las variables de prueba están dentro de probar().\n',encoding='utf-8')
 (d/'index.html').write_text(f'<!DOCTYPE html>\n<html lang="es">\n<head>\n    <meta charset="UTF-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n    <title>{name}</title>\n</head>\n<body>\n    <h1>{name}</h1>\n    <p>Abre la consola del navegador (F12) para ver los resultados.</p>\n    <script src="script.js"></script>\n</body>\n</html>\n',encoding='utf-8')
js(r,1,'''
function quitarN(matrioska) {
    console.log(`quedan ${matrioska.length}`);
    if (matrioska.length === 0) return;
    // Creamos la copia dentro de la función y quitamos el último elemento de la copia.
    const copia = matrioska.slice();
    copia.pop();
    return quitarN(copia);
}
function probar() {
    const numeros = [1, 2, 3, 4, 5];
    quitarN(numeros);
    console.log("Números después:", numeros);
    const matrioskaOriginal = ["Grande", "Mediana", "Pequeña", "Diminuta"];
    quitarN(matrioskaOriginal);
    console.log("Textos después:", matrioskaOriginal);
}
probar();
''')
answer(r,1,'### ¿Qué le ocurre al array original?\nEl ejemplo de clase lo vacía porque pop elimina elementos del mismo array que recibe. Después de la recursión ya no quedan niveles.\n\n### Corrección\nLa copia con slice se hace dentro de la función. Solo se modifica esa copia y se pasa a la siguiente llamada. El original conserva todos sus elementos.\n\n### ¿Cambia algo al usar cadenas?\nNo, el caso base depende de length y no del tipo de los elementos. La prueba de texto muestra 4, 3, 2, 1 y 0 elementos restantes.')
js(r,2,'''
function cuentaAtras(i) {
    if (!Number.isInteger(i) || i < 0) throw new Error("Entrada inválida");
    console.log(`...${i}...`);
    if (i === 0) return;
    cuentaAtras(i - 1);
}
cuentaAtras(5);
''')
answer(r,2,'El caso base es i === 0. Antes de parar también muestra el cero. Cada llamada resta uno. La salida es ...5..., ...4..., ...3..., ...2..., ...1... y ...0..., cada valor en una línea.')
js(r,3,'''
function invertirCadena(texto) {
    if (texto.length <= 1) return texto;
    // substring(1) devuelve el texto sin su primer carácter.
    return invertirCadena(texto.substring(1)) + texto[0];
}
function probar() {
    const texto = "El perro de San Roque no tiene rabo porque Ramón Ramírez se lo ha cortado";
    console.log(invertirCadena(texto));
    console.log("Vacía:", invertirCadena(""));
    console.log("Un carácter:", invertirCadena("A"));
}
probar();
''')
answer(r,3,'### ¿Por qué usar substring?\nsubstring(1) permite reducir el texto quitando el primer carácter sin modificar la cadena original. La llamada recursiva invierte el resto y al volver añade el primer carácter al final.\n\nSi la longitud es cero o uno se devuelve la misma cadena. El resultado se devuelve mediante return y solo se imprime al llamar a la función.')
js(r,4,'''
function contarVocales(texto) {
    if (texto.length === 0) return 0;
    // Convertimos un carácter a minúscula para no repetir las comparaciones.
    const letra = texto[0].toLowerCase();
    let cantidad = 0;
    if (letra === "a" || letra === "e" || letra === "i" || letra === "o" || letra === "u" ||
        letra === "á" || letra === "é" || letra === "í" || letra === "ó" || letra === "ú") {
        cantidad = 1;
    }
    return cantidad + contarVocales(texto.substring(1));
}
function probar() {
    const texto = "El perro de San Roque no tiene rabo porque Ramón Ramírez se lo ha cortado";
    console.log("Vocales:", contarVocales(texto));
    console.log("Vacía:", contarVocales(""));
    console.log("Todas las vocales:", contarVocales("aeiouAEIOUáéíóúÁÉÍÓÚ"));
}
probar();
''')
answer(r,4,'toLowerCase sirve para comparar mayúsculas y minúsculas con las mismas condiciones. substring(1) pasa el texto restante a la siguiente llamada. Por cada vocal sumamos 1; los demás caracteres suman 0. La cadena vacía devuelve 0 y la prueba con todas las vocales devuelve 20.')
js(r,5,'''
function factorial(n) {
    if (!Number.isInteger(n) || n < 0) throw new Error("Entrada inválida");
    if (n === 0) return 1;
    return n * factorial(n - 1);
}
console.log("0!:", factorial(0));
console.log("1!:", factorial(1));
console.log("5!:", factorial(5));
function probarErrores() {
    try { factorial(-1); } catch (error) { console.log(error.message); }
    try { factorial(2.5); } catch (error) { console.log(error.message); }
}
probarErrores();
''')
answer(r,5,'El caso base es 0, cuyo factorial es 1. Cada llamada multiplica n por el factorial de n - 1. Las pruebas dan 1, 1 y 120. Los negativos y decimales lanzan un error que las pruebas capturan con try/catch para poder continuar.')
js(r,6,'''
function fibonacci(n) {
    if (!Number.isInteger(n) || n < 0) throw new Error("Entrada inválida");
    if (n === 0) return 0;
    if (n === 1) return 1;
    return fibonacci(n - 1) + fibonacci(n - 2);
}
// La caché pertenece a esta función, no es una variable global.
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
''')
answer(r,6,'Los casos base son fibonacci(0) = 0 y fibonacci(1) = 1. El caso recursivo suma dos llamadas. Para 10 ambas versiones dan 55. La versión normal repite cálculos; la caché guarda los resultados y los reutiliza. Se sigue el ejemplo de clase fibonacciMemo: devuelve una función que conserva su caché local. Para 50 devuelve 12586269025 sin repetir todos los subproblemas. Se rechazan negativos y números no enteros.')

# Quitar comentarios de plantilla que ya no corresponden a soluciones terminadas.
for group in [a,f,r]:
 for p in group.glob('*/script.js'):
  t=p.read_text(encoding='utf-8');t=re.sub(r'^// Datos de partida.*\n','',t,flags=re.M);t=re.sub(r'^// TODO:.*\n','',t,flags=re.M);p.write_text(t,encoding='utf-8')
 if group==r:
  (group/'README.md').write_text('# Recursividad en JavaScript. Ejercicios\n\n'+ '\n'.join(f'- [{n}. {name}](<Ejercicio {n:02d} - {name}/README.md>)' for n,name in enumerate(names,1))+'\n',encoding='utf-8')
print('Soluciones guardadas: 9 arrays, 10 funciones y 6 recursividad.')
