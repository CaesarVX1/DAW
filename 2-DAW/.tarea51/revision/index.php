<?php 
session_start();
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Inicio de Sesión</title>
</head>
<body>
    <h1>Inicio de Sesión</h1>
    <?php
    if (isset($_SESSION['mensaje'])) {
        echo '<p style="color:red;">' . htmlspecialchars($_SESSION['mensaje'] ). '</p>';
        unset($_SESSION['mensaje']); // Limpia el mensaje de error después de mostrarlo
    }
    ?>
    <p>Introduzca las credenciales para iniciar sesión.</p>
    <form action="login.php" method="post">
    <label for="usuario">Usuario:</label>
    <input type="text" id="usuario" name="usuario">

    <label for="contraseña">Contraseña:</label>
    <input type="password" id="contraseña" name="contraseña">

    <label for="rol">Rol:</label>
    <select id="rol" name="rol">
        <option value="PROFESOR" selected>Profesor</option>
        <option value="DELEGADO">Delegado</option>
        <option value="ESTUDIANTE">Estudiante</option>
    </select>

    <br>
    <button type="submit">Entrar</button>

    </form>
</body>
</html>