<?php
session_start();

// Comprobamos que existe la sesión y que corresponde a esta página
if (!isset($_SESSION["usuario"]) || !isset($_SESSION["rol"]) || $_SESSION["rol"] != "DELEGADO") {
    header("Location: index.php");
    exit();
}

include("conexion.php");

// El delegado ve a los delegados y estudiantes, pero no a la profesora
$consulta = "SELECT usuario, rol FROM personal WHERE rol = 'DELEGADO' OR rol = 'ESTUDIANTE'";
$sql = $conn->prepare($consulta);

$sql->execute();
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DELEGADO PHP</title>
</head>
<body>
    <h1>Esta es la web del delegado</h1>
    <h2>Bienvenido <?php echo htmlspecialchars($_SESSION["usuario"]); ?></h2>
    <table border="1">
        <tr>
            <th>Usuario</th>
            <th>Rol</th>
        </tr>
        <?php while ($fila = $sql->fetch(PDO::FETCH_ASSOC)) { ?>
        <tr>
            <td><?php echo htmlspecialchars($fila["usuario"]); ?></td>
            <td><?php echo htmlspecialchars($fila["rol"]); ?></td>
        </tr>
        <?php } ?>
    </table>
    <br>
    <a href="index.php">VOLVER</a>
</body>
</html>
