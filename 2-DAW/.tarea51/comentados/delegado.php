<?php
// Iniciamos la sesión para utilizar los datos del usuario
session_start();

?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mantenimiento de Clientes</title>
</head>

<body>
    <h1>Página web del delegado.</h1>
    <p>Bienvenido <?php echo $_SESSION['usuario']; ?></p>

    <table border="1">
        <tr>
            <td colspan="3"><label><b>Listado de Adrian</b></label></td>
        </tr>
        <tr>
            <td><label>Usuario</label></td>
            <td><label>Rol</label></td>
        </tr>
        <?php
        // Incluimos la conexión con la base de datos
        include('conexion.php');

        // Preparamos la consulta SQL
        $stmt = $conn->prepare("SELECT * FROM personal WHERE rol = 'DELEGADO' OR rol = 'ESTUDIANTE' ");
        // Ejecutamos la consulta preparada
        $stmt->execute();
        // Guardamos los resultados en un array asociativo
        $delegado = $stmt->fetchAll(PDO::FETCH_ASSOC);

        // Recorremos los resultados y mostramos una fila por registro
        foreach ($delegado as $del) {
            echo "<tr>";
            echo "<td>" . $del['usuario'] . "</td>";
            echo "<td>" . $del['rol'] . "</td>";
            echo "</tr>";
        } // Fin foreach

        ?>

    </table>
    <p><a href="index.php"></a>Volver</p>
</body>

</html>
