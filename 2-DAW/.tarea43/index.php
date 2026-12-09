<?php
session_start();
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Inicio de Sesión</title>
</head>
<body>
    <h1>Inicio de Sesión</h1>
    <p>Introduzca las credenciales para iniciar sesión.</p>

    <form action="login.php" method="post">
        <label for="usuario">Usuario:</label>
        <input type="text" name="usuario" id="usuario" required>
        <br><br>
        <label for="pass">Contraseña:</label>
        <input type="password" name="pass" id="pass" required>
        <br><br>
        <input type="submit" value="Acceder">
    </form>
    <?php
    // Mostramos el error una sola vez
    if (isset($_SESSION["error_message"])) {
        echo '<p style="color:red;">' . htmlspecialchars($_SESSION["error_message"]) . '</p>';
        unset($_SESSION["error_message"]);
    }
    ?>
</body>
</html>
