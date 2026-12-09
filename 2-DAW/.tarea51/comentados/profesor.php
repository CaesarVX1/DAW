<?php
// Iniciamos la sesión para utilizar los datos del usuario
session_start();

// Incluimos la conexión con la base de datos
include('conexion.php');
?>
 <?php
   
    if (isset($_SESSION['message'])) {
        echo '<p style="color:red;">' . $_SESSION['message'] . '</p>';
        unset($_SESSION['message']);
    } // Fin if
   
    ?>


<!DOCTYPE html>
<html lang="es">


<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mantenimiento de Clientes</title>
</head>

 
<body>
    <form action="gestuser.php" method=post>

        <table border="1">
            <tr align="center">
                <td colspan="4"><label><b>Bienvenida <?php echo $_SESSION['usuario']; ?></b></label></td>
            </tr>
            <tr align="center">
                <td colspan="4"><label><b>Gestion de Usuarios</b></label></td>
            </tr>

            <tr style="background-color: orange;">
                <td colspan="4" align="center">
                    <input type="submit" value="Volver" name="volver">
                    <input type="submit" value="Nuevo" name="nuevo">
                    <input type="submit" value="Modificar" name="modificar">
                    <input type="submit" value="Eliminar" name="eliminar">

                </td>
            </tr>
            <tr align="center">
                <td colspan='4'><label><b>Introduzca los datos en el formulario</b></label></td>
            </tr>
            <tr align="center" style="color:gray">
                <td><input type="text" name="usuario" placeholder="USUARIO"></td>
                <td><input type="text" name="password" placeholder="PASSWORD"></td>
                <td><input type="text" name="rol" placeholder="ROL"></td>
            </tr>
            <tr align="center">
                <td colspan='4'><label><b>Listado de Usuarios</b></label></td>
            </tr>
            <tr align="center">
                <td><label>Usuario</label></td>
                <td><label>Contraseña</label></td>
                <td><label>Rol</label></td>
            </tr>

            <?php
            // Incluimos la conexión con la base de datos
            include('conexion.php');


            // Preparamos la consulta SQL
            $stmt = $conn->prepare("SELECT * FROM personal");
            // Ejecutamos la consulta preparada
            $stmt->execute();
            // Guardamos los resultados en un array asociativo
            $profesores = $stmt->fetchAll(PDO::FETCH_ASSOC);


            // Recorremos los resultados y mostramos una fila por registro
            foreach ($profesores as $profesor) {
                echo "<tr>";
                echo "<td>" . $profesor['usuario'] . "</td>";
                echo "<td>" . $profesor['password'] . "</td>";
                echo "<td>" . $profesor['rol'] . "</td>";
                echo "</tr>";
            } // Fin foreach


            ?>


        </table>
    </form>
</body>


</html>
