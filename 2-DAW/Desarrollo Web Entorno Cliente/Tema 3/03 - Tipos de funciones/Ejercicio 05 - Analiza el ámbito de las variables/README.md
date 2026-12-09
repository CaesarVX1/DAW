# Ejercicio 5. Analiza el ámbito de las variables

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1536681)

## Enunciado

Analiza el código de partida sin ejecutarlo inicialmente.

### Código de partida

```js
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
```

### Tareas y condiciones

1. Predice los valores por consola antes de ejecutar.
2. Explica por qué el precio global no cambia; intenta acceder a descuento desde fuera y explica.
3. Modifica para usar precio global en la interna; añade otra variable homónima en otro ámbito y explica cuál se usa.
4. Distingue declarar, acceder y modificar.

## Preguntas y respuestas

### Valores del código original
Muestra 100 y 70. La función usa su precio local de 80 y le resta 10.

### ¿Por qué el precio global no cambia?
El precio de dentro es otra variable, aunque se llame igual. No se asigna nada al global.

### Acceso a descuento desde fuera
Da ReferenceError porque solo existe en aplicarDescuento. El try/catch permite observar el error y continuar.

### Usar el precio global
Al quitar la declaración local de precio, la función interna utiliza 100 y devuelve 90.

### Otro ámbito
Dentro del bloque se muestra 50; fuera vuelve a mostrarse 100. Declarar crea una variable, acceder consulta su valor y modificar cambia el valor de una variable existente; una const no se puede reasignar.
