// César Valverde Pardo
const hora = document.getElementById("hora");

function mostrarHora() {
  const peticion = new XMLHttpRequest();
  peticion.open("GET", "hora.php");
  peticion.onreadystatechange = function () {
    if (peticion.readyState === 4) {
      if (peticion.status === 200) {
        hora.textContent = peticion.responseText;
      } else {
        hora.textContent = "No se pudo cargar la hora.";
      } // Fin if
    } // Fin if
  };
  peticion.send();
} // Fin mostrarHora

// Pedimos la hora al entrar y luego cada 4 segundos.
mostrarHora();
setInterval(mostrarHora, 4000);
