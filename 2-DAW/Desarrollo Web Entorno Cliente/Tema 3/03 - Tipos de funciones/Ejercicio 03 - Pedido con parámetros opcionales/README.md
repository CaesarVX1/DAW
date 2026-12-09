# Ejercicio 3. Pedido con parámetros opcionales

[Enunciado en Moodle](https://aulavirtual.murciaeduca.es/mod/assign/view.php?id=1536681)

## Enunciado

Una tienda aplica un descuento opcional a sus pedidos. Cuando no se indica, debe considerarse del 0 %.

### Tareas y condiciones

1. Crea calcularImporte con precio unitario, unidades y descuento opcional por defecto 0.
2. Prueba con dos y tres argumentos y compara con comprobar undefined manualmente.
3. Explica por qué calcularImporte(20, 3) funciona.

## Preguntas y respuestas

### Comparación con undefined
Las dos versiones dan 60 sin descuento y 54 con un descuento del 10 %. El parámetro predeterminado evita escribir el if.

### ¿Por qué funciona calcularImporte(20, 3)?
El tercer argumento se omite y se usa el valor 0. Por eso se multiplican 20 por 3 sin aplicar descuento.
