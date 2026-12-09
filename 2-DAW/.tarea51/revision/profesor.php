<?php
session_start();

// Comprobamos que ha iniciado sesión y que es la profesora
if (!isset($_SESSION["usuario"]) || !isset($_SESSION["rol"]) || $_SESSION["rol"] != "PROFESOR") {
    header("Location: index.php");
    exit();
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gestión de usuarios</title>
</head>
<body>
    <?php
    // Mostramos el resultado de la operación y quitamos el mensaje de la sesión
    if (isset($_SESSION["mensaje"])) {
        echo "<p>" . htmlspecialchars($_SESSION["mensaje"]) . "</p>";
        unset($_SESSION["mensaje"]);
    }
    ?>

    <!-- Cada botón manda su propio nombre a gestuser.php -->
    <form action="gestuser.php" method="post">
        <table border="1">
            <tr align="center">
                <td colspan="3"><b>Bienvenida <?php echo htmlspecialchars($_SESSION["usuario"]); ?></b></td>
            </tr>
            <tr align="center">
                <td colspan="3"><b>GESTIÓN DE USUARIOS</b></td>
            </tr>
            <tr style="background-color: orange;" align="center">
                <td colspan="3">
                    <input type="submit" name="volver" value="VOLVER">
                    <input type="submit" name="nuevo" value="NUEVO">
                    <input type="submit" name="modificar" value="MODIFICAR">
                    <input type="submit" name="eliminar" value="ELIMINAR">
                </td>
            </tr>
            <tr align="center">
                <td colspan="3"><b>Introduzca los datos en el formulario</b></td>
            </tr>
            <!-- Para eliminar se rellena solo USUARIO; para el resto, todos -->
            <tr>
                <td><input type="text" name="usuario" placeholder="USUARIO" aria-label="Usuario"></td>
                <td><input type="text" name="password" placeholder="PASSWORD" aria-label="Contraseña"></td>
                <td><input type="text" name="rol" placeholder="ROL" aria-label="Rol"></td>
            </tr>
            <tr align="center">
                <td colspan="3"><b>Listado de usuarios</b></td>
            </tr>
            <tr>
                <th>Usuario</th>
                <th>Contraseña</th>
                <th>Rol</th>
            </tr>
            <?php
            include("conexion.php");

            // Consultamos todos los usuarios y los guardamos en un array
            $stmt = $conn->prepare("SELECT * FROM personal");
            $stmt->execute();
            $clientes = $stmt->fetchAll(PDO::FETCH_ASSOC);

            // Recorremos el array para mostrar una fila por usuario
            foreach ($clientes as $cliente) {
                echo "<tr>";
                echo "<td>" . htmlspecialchars($cliente["usuario"]) . "</td>";
                echo "<td>" . htmlspecialchars($cliente["password"]) . "</td>";
                echo "<td>" . htmlspecialchars($cliente["rol"]) . "</td>";
                echo "</tr>";
            } // Fin foreach
            ?>
        </table>
    </form>
</body>
</html>
