<?php
session_start();

// Comprobamos que existe la sesión y que corresponde a esta página
if (!isset($_SESSION["usuario"]) || !isset($_SESSION["rol"]) || $_SESSION["rol"] != "PROFESOR") {
    header("Location: index.php");
    exit();
}

include("conexion.php");

// Consultamos los datos que puede ver este usuario
$consulta = "SELECT usuario, password FROM profesor";
$sql = $conn->prepare($consulta);

$sql->execute();
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PROFESOR PHP</title>
</head>
<body>
    <h1>Esta es la web de la profesora</h1>
    <h2>Bienvenida <?php echo htmlspecialchars($_SESSION["usuario"]); ?></h2>
    <h3>Profesora</h3>
    <table border="1">
        <tr>
            <th>Usuario</th>
            <th>Contraseña</th>
        </tr>
        <?php while ($fila = $sql->fetch(PDO::FETCH_ASSOC)) { ?>
        <tr>
            <td><?php echo htmlspecialchars($fila["usuario"]); ?></td>
            <td><?php echo htmlspecialchars($fila["password"]); ?></td>
        </tr>
        <?php } ?>
    </table>

    <?php
    // Mostramos también los estudiantes en otra tabla
    $consulta = "SELECT usuario, password FROM estudiante";
    $sql = $conn->prepare($consulta);
    $sql->execute();
    ?>
    <h3>Estudiantes</h3>
    <table border="1">
        <tr>
            <th>Usuario</th>
            <th>Contraseña</th>
        </tr>
        <?php while ($fila = $sql->fetch(PDO::FETCH_ASSOC)) { ?>
        <tr>
            <td><?php echo htmlspecialchars($fila["usuario"]); ?></td>
            <td><?php echo htmlspecialchars($fila["password"]); ?></td>
        </tr>
        <?php } ?>
    </table>
    <br>
    <a href="index.php">VOLVER</a>
</body>
</html>
