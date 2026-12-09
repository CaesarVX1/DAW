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
    <h1>Bienvenida <?php echo htmlspecialchars($_SESSION["usuario"]); ?></h1>
    <h2>GESTIÓN DE USUARIOS</h2>

    <?php
    // Mostramos el resultado de la última operación
    if (isset($_SESSION["mensaje"])) {
        echo "<p>" . htmlspecialchars($_SESSION["mensaje"]) . "</p>";
        unset($_SESSION["mensaje"]);
    }
    ?>

    <!-- El formulario envía la operación a gestuser.php -->
    <form action="gestuser.php" method="post">
        <button type="submit" name="accion" value="volver">VOLVER</button>
        <button type="submit" name="accion" value="insertar">NUEVO</button>
        <button type="submit" name="accion" value="modificar">MODIFICAR</button>
        <button type="submit" name="accion" value="eliminar">ELIMINAR</button>
        <p>Introduzca los datos en el formulario</p>
        <p>Para eliminar, rellena solo USUARIO. Para insertar o modificar, rellena todos los campos.</p>
        <label for="usuario">USUARIO:</label>
        <input type="text" name="usuario" id="usuario">
        <label for="password">PASSWORD:</label>
        <input type="password" name="password" id="password">
        <label for="rol">ROL:</label>
        <select name="rol" id="rol">
            <option value="">Seleccione un rol</option>
            <option value="PROFESOR">Profesor</option>
            <option value="DELEGADO">Delegado</option>
            <option value="ESTUDIANTE">Estudiante</option>
        </select>
    </form>
    <br>
    <table border="1">

        <tr ><td colspan="3">Bienvenido <?php echo htmlspecialchars($_SESSION["usuario"]); ?></td></tr>

        <?php
        include('conexion.php');
        // Preparamos y ejecutamos la consulta
        $stmt = $conn->prepare("SELECT * FROM personal");

        $stmt->execute();
        // Guardamos todos los resultados en un array de memoria
        $clientes = $stmt->fetchAll(PDO::FETCH_ASSOC);

        // Verificamos si la consulta ha devuelto algún registro antes de pintar

        if (!empty($clientes)) {

            // 1. OBTENER COLUMNAS: Sacamos las claves del primer registro para los encabezados
            $columnas = array_keys($clientes[0]);

        ?>
            <!-- Título de la tabla ocupando el total de columnas dinámicas -->
            <tr>
                <td colspan="<?php echo count($columnas); ?>"><label><b>Listado de usuarios</b></label></td>
            </tr>

            <!-- Encabezados dinámicos (th) -->

            <tr>
                <?php foreach ($columnas as $columna): ?>
                    <td><label><b><?php echo htmlspecialchars(ucfirst($columna)); ?></b></label></td>
                <?php endforeach; ?>

            </tr>

            <!-- 2. RECORRER FILAS: Iteramos sobre el array completo de resultados -->

            <?php foreach ($clientes as $cliente): ?>
                <tr>

                    <!-- Celdas dinámicas para cada fila -->
                    <?php foreach ($cliente as $valor): ?>
                        <td><?php echo htmlspecialchars($valor); ?></td>
                    <?php endforeach; ?>
                </tr>
        <?php endforeach;
        } else {

            // Mensaje alternativo si la tabla está vacía
            echo "<tr><td>No se encontraron registros en la tabla.</td></tr>";
        }
        ?>
    </table>
</body>
</html>