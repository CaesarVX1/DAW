<?php
// Iniciamos la sesión para utilizar los datos del usuario
session_start();
?>


<!DOCTYPE html>
<html lang="en">


<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Formulario de acceso</title>
</head>


<body>
    <h1>Inicio de Sesión</h1>
    <p>Introduzca las credenciales para iniciar sesión.</p>


    <?php
   
    if (isset($_SESSION['message'])) {
        echo '<p style="color:red;">' . $_SESSION['message'] . '</p>';
        unset($_SESSION['message']);
    } // Fin if
   
    ?>


    <form action="login.php" method="post">


        <p>Usuario: <input type="text" name="usuario" /></p>
        <p>Contraseña: <input type="password" name="password" /></p>
        Seleccionar rol:
        <select name="rol">
            <option value="PROFESOR">Profesor</option>
            <option value="DELEGADO">Delegado</option>
            <option value="ESTUDIANTE">Estudiante</option>
        </select><br>
        <input type="submit" value="Enviar"/>
    </form>
</body>


</html>
