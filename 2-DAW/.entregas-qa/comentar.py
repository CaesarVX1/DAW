from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import re
base=Path('Desarrollo Web Entorno Cliente/Tema 3')
groups=[('02 - JS y Arrays','JS & Arrays. Ejercicios',9),('03 - Tipos de funciones','Tipos de funciones en JavaScript. Ejercicios',10),('04 - Recursividad','Recursividad en JavaScript. Ejercicios',6)]
# Comentarios junto a las partes principales para facilitar la corrección.
anchors={
('02 - JS y Arrays',8): [('let metrosBucle','1. Convierte las distancias a metros utilizando un bucle.'),('const metrosMap','2. Repite la operación con map(), guardando el resultado en otra variable.'),('const metrosFlecha','6. Repite la transformación utilizando una función flecha.'),('let iguales','4. Comprueba que los arrays obtenidos tienen el mismo contenido.'),('console.log("Original','5. Comprueba que el array original permanece intacto.')],
('02 - JS y Arrays',9): [('const nuevosEquipos','1. Usa map() para generar objetos con nombre, ram, precioIVA y categoria.'),('console.log("Originales','2. Comprueba que los precios originales siguen intactos.')],
('03 - Tipos de funciones',1): [('function calcularPrecioFinal(','1. Define calcularPrecioFinal mediante una declaración de función.'),('const calcularPrecioFinalFlecha','3. Crea una segunda versión mediante una función flecha.'),('console.log("Producto 1','2. Prueba la función con tres productos diferentes.'),('console.log("Coinciden','4. Comprueba que ambas versiones producen el mismo resultado.')],
('03 - Tipos de funciones',2): [('const celsiusAFahrenheit','1. Implementa ambas conversiones con funciones flecha y retorno implícito.'),('console.log("0','2. Prueba las conversiones con 0 °C, 100 °C y 32 °F.')],
('03 - Tipos de funciones',3): [('function calcularImporte(','1. Crea calcularImporte con un descuento opcional de 0 %.'),('function calcularImporteManual','3. Compara con otra versión que compruebe undefined manualmente.'),('console.log("Sin descuento','2. Prueba llamadas con dos y tres argumentos.')],
('03 - Tipos de funciones',4): [('function calcularMedia','1. Crea una función auxiliar para calcular la media.'),('function calcularEstadisticas','2. Devuelve suma, media y mayor; reutiliza la auxiliar y usa Math.max().'),('function mayorCondicional','4. Compara Math.max() con una solución que utilice condicionales.'),('console.log("Media','3. Usa Math.round() para mostrar la media redondeada a dos decimales.')],
('03 - Tipos de funciones',5): [('const precio = 100','1. Analiza el código original e indica qué valores muestra por consola.'),('try {','3. Intenta acceder a descuento desde fuera de aplicarDescuento().'),('function calcularConGlobal','4. Modifica el código para que la interna utilice el precio global.'),('{\n    const precio = 50','5. Añade una variable con el mismo nombre en otro ámbito.')],
('03 - Tipos de funciones',6): [('const sumar','1. Define sumar, restar, multiplicar y procesarOperacion como funciones flecha.'),('const potencia','4. Añade una operación que calcule la potencia mediante Math.pow().'),('console.log("Suma','2 y 3. Pasa cada operación como argumento y pruébalas con los mismos números.')],
('03 - Tipos de funciones',7): [('function sumarNumeros','1. Implementa sumarNumeros utilizando parámetros resto y devuelve la suma.'),('function sumarConArguments','3. Implementa otra versión tradicional que utilice arguments.'),('console.log("Sin argumentos','2. Prueba sin argumentos, con uno y con cinco.')],
('03 - Tipos de funciones',8): [('console.log("Cantidad','1. Muestra el número de elementos del array.'),('console.log("Primera','2. Accede a la primera y última temperatura mediante índices.'),('temperaturas[2] =','3. Cambia la temperatura del tercer día a 20.'),('temperaturas.push','4. Añade una temperatura al final y elimina la primera.'),('for (let i','5. Recorre el array y muestra cada temperatura.'),('console.log("Índice','6. Comprueba el acceso a un índice inexistente.'),('const copia','7. Crea una copia, modifícala y comprueba si afecta al original.')],
('03 - Tipos de funciones',9): [('function obtenerNotaMaxima','1. Implementa obtenerNotaMaxima, obtenerNotaMinima, calcularMedia y contarAprobados.'),('console.log("Máxima','2. Muestra los cuatro resultados por consola.'),('let iguales','3. Comprueba que las funciones no modifican el array original.')],
('03 - Tipos de funciones',10): [('function incrementarPrecios','1. Devuelve un nuevo array con los precios incrementados un 10 % mediante map().'),('function seleccionarPrecios','2. Devuelve solo los precios superiores a 30 € mediante filter().'),('function calcularTotal','3. Calcula el importe total mediante reduce().'),('function calcularPrecioMedio','4. Calcula el precio medio sin repetir el cálculo del total.'),('function contarProductos','5. Cuenta los productos que cuestan al menos 20 €.'),('console.log("Incrementados','6. Muestra los resultados con console.log().'),('let iguales','7. Comprueba que las operaciones no modifican el array original.')],
('04 - Recursividad',1): [('function quitarN','2. Corrige la función para no vaciar el array; la copia debe hacerse dentro.'),('const numeros','1. Comprueba si se puede usar el array después de la llamada recursiva.'),('const matrioskaOriginal','3. Prueba también con cadenas: Grande, Mediana, Pequeña y Diminuta.')],
('04 - Recursividad',2): [('function cuentaAtras','Muestra desde un entero positivo hasta cero con recursividad y template literal.'),('if (i === 0)','Caso base: detén las llamadas al llegar a cero.'),('cuentaAtras(i - 1)','Caso recursivo: reduce el parámetro en cada llamada.')],
('04 - Recursividad',3): [('function invertirCadena','Devuelve una cadena invertida usando recursividad, sin bucles, reverse, split ni join.'),('if (texto.length <= 1)','Caso base: contempla cadenas vacías y de un carácter.'),('return invertirCadena','Reduce la cadena y reconstruye el resultado mediante concatenación y return.')],
('04 - Recursividad',4): [('function contarVocales','Devuelve el total de vocales, incluidas mayúsculas y acentuadas, sin bucles ni expresiones regulares.'),('if (texto.length === 0)','Caso base: la cadena vacía no contiene vocales.'),('return cantidad +','Reduce la cadena en un carácter y suma el resultado de la siguiente llamada.')],
('04 - Recursividad',5): [('function factorial','Devuelve el factorial de un entero no negativo mediante recursividad.'),('if (!Number.isInteger','Valida la entrada y lanza throw new Error() si no es válida.'),('if (n === 0)','Caso base: 0! es 1.'),('return n *','Caso recursivo: reduce n y devuelve el producto.')],
('04 - Recursividad',6): [('function fibonacci(n)','Parte 1. Fibonacci recursivo con casos base 0 y 1 y validación de entrada.'),('return fibonacci(n - 1)','Realiza dos llamadas recursivas y devuelve su suma.'),('function fibonacciMemo','Parte 2. Implementa la optimización con caché vista en clase.'),('function probar','Comprueba las dos versiones y que no se usen variables globales.')]
}
count=0
for group,title,expected in groups:
 for d in sorted((base/group).glob('Ejercicio *')):
  n=int(d.name.split(' - ')[0].split()[-1]);p=d/'script.js';original=p.read_text(encoding='utf-8')
  md=(d/'README.md').read_text(encoding='utf-8')
  enunciado=md.split('## Enunciado',1)[1].split('## Preguntas y respuestas',1)[0]
  enunciado=re.sub(r'### Código de partida\s*```js.*?```','',enunciado,flags=re.S)
  enunciado=enunciado.replace('### Tareas y condiciones','Apartados y condiciones:')
  enunciado=enunciado.replace(' Las variables de prueba están dentro de probar().','')
  lines=[line.strip() for line in enunciado.splitlines() if line.strip()]
  header='// '+d.name+'\n// ENUNCIADO\n'+'\n'.join('// '+line for line in lines)+'\n// Las respuestas teóricas están en README.md.\n\n'
  body=original;inserted=[]
  for anchor,label in anchors.get((group,n),[]):
   assert anchor in body,(d,anchor)
   # Colocar el comentario en su propia línea, conservando toda la línea de código.
   pos=body.index(anchor);start=body.rfind('\n',0,pos)+1
   indent=body[start:pos]
   if indent.strip():indent=''
   comment=indent+'// APARTADO: '+label+'\n'
   body=body[:start]+comment+body[start:];inserted.append(comment)
  restored=body
  for comment in reversed(inserted):restored=restored.replace(comment,'',1)
  assert restored==original,'Se ha alterado algo distinto a comentarios'
  p.write_text(header+body,encoding='utf-8');count+=1
assert count==25
out=Path('ENTREGAS DWEC - César Valverde Pardo')
for group,title,expected in groups:
 source=base/group;files=sorted(p for p in source.rglob('*') if p.is_file());archive=out/(title+' - César Valverde Pardo.zip')
 with ZipFile(archive,'w',ZIP_DEFLATED) as z:
  for p in files:z.write(p,str(Path(title)/p.relative_to(source)))
 with ZipFile(archive) as z:
  assert z.testzip() is None
  for p in files:assert z.read(str(Path(title)/p.relative_to(source)).replace('\\','/'))==p.read_bytes()
  assert sum(x.endswith('/script.js') for x in z.namelist())==expected
print('Añadidos comentarios a 25 scripts sin cambiar su código. Los tres ZIP están actualizados y su contenido coincide con los archivos guardados.')
