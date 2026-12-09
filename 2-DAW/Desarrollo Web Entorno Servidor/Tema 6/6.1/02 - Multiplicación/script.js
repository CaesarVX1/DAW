// César Valverde Pardo
const formulario = document.getElementById("formulario");
const resultado = document.getElementById("resultado");

formulario.addEventListener("submit", function (evento) {
  // Enviamos los datos por AJAX y evitamos que se recargue la página.
  evento.preventDefault();
  const datos = new FormData(formulario);
  const peticion = new XMLHttpRequest();
  peticion.open("POST", "multiplicar.php");
  peticion.onreadystatechange = function () {
    if (peticion.readyState === 4) {
      resultado.textContent = peticion.responseText || "No se pudo conectar con el servidor.";
    } // Fin if
  };
  peticion.send(datos);
});
