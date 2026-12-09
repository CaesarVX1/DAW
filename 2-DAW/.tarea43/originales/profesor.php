<?php
session_start();

// Miramos que existe la sesión
if(isset($_SESSION["usuario"]) || $_SESSION["rol"] != "PROFESOR") {
    header("Location: index.php");
    exit();
} // Fin if

include("conexion.php");

// Consultamos la tabla personal de la BBDD
$consulta = "SELECT * FROM personal";
$sql = $conn->prepare($consulta);
$sql->execute();
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PROFESOR PHP</title>
</head>
<body>
    <h1>Esta es la web de la profesora</h1>
    <h2>Bienvenida <?php echo $_SESSION["usuario"]; ?></h2>
    <table border="1">
        <tr>
            <th>Usuario</th>
            <th>Contraseña</th>
            <th>Rol</th>
        </tr>
        <?php while($fila = $sql->fetch(PDO::FETCH_ASSOC)) { ?>
        <tr>
            <td><?php echo $fila ["usuario"]; ?></td>
            <td><?php echo $fila ["password"]; ?></td>
            <td><?php echo $fila ["rol"]; ?></td>
        </tr>
        <?php } ?>
    </table>
    <br>
    <a href="index.php">VOLVER</a>
</body>
</html>