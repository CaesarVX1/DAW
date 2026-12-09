const fs = require('fs');
const path = require('path');
const vm = require('vm');
const assert = require('assert');
const base = path.resolve('Desarrollo Web Entorno Cliente/Tema 3');
const groups = ['02 - JS y Arrays','03 - Tipos de funciones','04 - Recursividad'];
const contexts = {};
let total = 0;
for (let gi=0;gi<groups.length;gi++) {
  const group=groups[gi];
  const folders=fs.readdirSync(path.join(base,group)).filter(n=>n.startsWith('Ejercicio ')).sort();
  assert.equal(folders.length,[9,10,6][gi]);
  for (let i=0;i<folders.length;i++) {
    const dir=path.join(base,group,folders[i]);
    for(const file of ['index.html','script.js','README.md']) assert(fs.statSync(path.join(dir,file)).size>0);
    assert(fs.readFileSync(path.join(dir,'index.html'),'utf8').includes('src="script.js"'));
    const logs=[];
    const context=vm.createContext({console:{log:(...args)=>logs.push(args)}});
    const code=fs.readFileSync(path.join(dir,'script.js'),'utf8');
    vm.runInContext(code,context,{timeout:2000});
    assert(logs.length>0);
    contexts[gi+','+(i+1)]={context,code,logs};
    total++;
  }
}
function evaluate(key, expression) {return vm.runInContext(expression,contexts[key].context,{timeout:2000});}
function equal(key, expression, expected) {assert.deepStrictEqual(JSON.parse(JSON.stringify(evaluate(key,expression))),expected, key+' '+expression);}
equal('0,1','superioresMedia',[21,23.5,25,22]);
equal('0,2','costeTotal',1.134);
equal('0,3','[edadValida,notaValida,puedeEnviarse]',[false,true,false]);
equal('0,5','[inferiores,intermedias,superiores,maxima,minima,supera40]',[3,4,2,35,12,false]);
equal('0,5','[inferiores2,intermedias2,superiores2,maxima2,minima2,supera402]',[3,4,2,35,12,false]);
equal('0,6','copia1',[12,5,5,3,5,18,2]);
equal('0,6','copia2',[12,0,5,3,0,18,2]);
equal('0,6','stock',[12,0,5,3,0,18,2]);
equal('0,7','[aulaMayor,maxIncidencias,mayoresA2]',[2,7,2]);
equal('0,8','[iguales,metrosMap]',[true,[1500,3000,7200,10000,800]]);
equal('0,9','nuevosEquipos.map(e => e.categoria)',['Media','Media','Básica','Alta']);
equal('0,9','equipos.map(e => e.precio)',[450,700,300,1100]);
equal('1,1','calcularPrecioFinal(200,25)',150);
equal('1,2','[celsiusAFahrenheit(0),celsiusAFahrenheit(100),fahrenheitACelsius(32)]',[32,212,0]);
equal('1,3','[calcularImporte(20,3),calcularImporte(20,3,10),calcularImporteManual(20,3)]',[60,54,60]);
equal('1,4','calcularEstadisticas(3,6,9)',{suma:18,media:6,mayor:9});
equal('1,5','[precio,calcular(),calcularConGlobal()]',[100,70,90]);
equal('1,6','procesarOperacion(4,2,potencia)',16);
equal('1,7','[sumarNumeros(),sumarNumeros(7),sumarNumeros(1,2,3,4,5),sumarConArguments(1,2,3,4,5)]',[0,7,15,15]);
equal('1,8','temperaturas',[21,20,25.4,17.8,23]);
equal('1,9','[obtenerNotaMaxima(notas),obtenerNotaMinima(notas),calcularMedia(notas),contarAprobados(notas)]',[9,2.5,5.8125,5]);
equal('1,10','[calcularTotal(precios),calcularPrecioMedio(precios),contarProductos(precios),seleccionarPrecios(precios)]',[46.5,5.8125,0,[]]);
equal('2,1','(() => {const a=[1,2,3];quitarN(a);return a;})()',[1,2,3]);
const countdown=contexts['2,2'].logs.map(args=>args[0]);
assert.deepStrictEqual(countdown,['...5...','...4...','...3...','...2...','...1...','...0...']);
equal('2,3','[invertirCadena(""),invertirCadena("A"),invertirCadena("abc")]',["","A","cba"]);
const phrase='El perro de San Roque no tiene rabo porque Ramón Ramírez se lo ha cortado';
equal('2,3','invertirCadena('+JSON.stringify(phrase)+')',Array.from(phrase).reverse().join(''));
equal('2,4','contarVocales('+JSON.stringify(phrase)+')',Array.from(phrase).filter(c=>'aeiouáéíóú'.includes(c.toLowerCase())).length);
equal('2,4','[contarVocales(""),contarVocales("aeiouAEIOUáéíóúÁÉÍÓÚ"),contarVocales("xyz")]',[0,20,0]);
equal('2,5','[factorial(0),factorial(1),factorial(5)]',[1,1,120]);
equal('2,6','[fibonacci(0),fibonacci(1),fibonacci(10),fibonacciMemo()(50)]',[0,1,55,12586269025]);
for(const key of ['2,5','2,6']) for(const input of [-1,1.5,'5',null]) {
  const fn=key==='2,5'?'factorial':'fibonacci';
  assert.throws(()=>evaluate(key,fn+'('+JSON.stringify(input)+')'));
}
for(let n=0;n<=15;n++) assert.equal(evaluate('2,6',`fibonacci(${n})`),evaluate('2,6',`fibonacciMemo()(${n})`));
for(const key of ['2,2','2,3','2,4','2,5','2,6']) {
 const code=contexts[key].code.replace(/\/\/.*$/gm,'');
 assert(!/\b(for|while)\s*\(/.test(code),key+' contiene bucles');
 if(key==='2,3') assert(!/\.(reverse|split|join)\s*\(/.test(code));
}
// Repetimos el acceso con los cuatro escenarios que exige el ejercicio.
for(const [name,age,active,expected] of [['Carlos',19,true,'no está en la lista'],['Marta',15,true,'18 años'],['Marta',19,false,'no está activa'],['Marta',19,true,'Bienvenido']]) {
 let code=contexts['0,4'].code.replace('const usuarioIntroducido = "Marta";',`const usuarioIntroducido = "${name}";`).replace('const edad = 19;',`const edad = ${age};`).replace('const cuentaActiva = true;',`const cuentaActiva = ${active};`);
 let logs=[];vm.runInNewContext(code,{console:{log:(...args)=>logs.push(args.join(' '))}});
 assert(logs.some(line=>line.includes(expected)));
}
console.log('Correcto: '+total+' scripts ejecutados; resultados, permisos del acceso simulado, casos base, errores y restricciones comprobados.');
