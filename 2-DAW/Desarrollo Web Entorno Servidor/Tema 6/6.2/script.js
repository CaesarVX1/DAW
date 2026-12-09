// César Valverde Pardo
function lineas_producto() {
  const principal = document.getElementById("principal");
  const peticion = new XMLHttpRequest();
  peticion.open("GET", "datos_lineas_json.php");
  peticion.onreadystatechange = function () {
    if (peticion.readyState === 4) {
      if (peticion.status === 200) {
        const lista = document.createElement("ul");
        const lineas = JSON.parse(peticion.responseText);

        for (const linea of lineas) {
          const elemento = document.createElement("li");
          elemento.textContent = linea.nombre;
          lista.appendChild(elemento);
        } // Fin for

        principal.textContent = "";
        principal.appendChild(lista);
      } else {
        principal.textContent = "No se pudieron cargar las líneas de producto.";
      } // Fin if
    } // Fin if
  };
  peticion.send();

  // Evitamos que el enlace abra el fichero JSON.
  return false;
} // Fin lineas_producto
