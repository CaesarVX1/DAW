<?php
session_start();
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Inicio Seisión</title>
</head>
<body>
    <h1>Inicio de Sesión</h1>
    <p>Introduce tus credenciales para iniciar sesión</p>
    
    <form action="login.php" method="post">
        <label for="usuario">Usuario</label>
        <input type="text" name="usuario" id="usuario">
        <br><br>
        <label for="pass">Contraseña:</label>
        <input type="text" name="pass" id="pass">
        <br><br>
        <input type="submit" value="Acceder">
    </form>
    <?php
    if(isset($_SESSION["error_message"])) {
        echo '<p style ="color:red;">'.$_SESSION['error_message'].'</p>';
        unset($_SESSION['error_message']);
    }
    ?>
</body>
</html>