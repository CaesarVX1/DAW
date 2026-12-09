<?php
session_start();
if (empty($_SESSION["usuario"])) {
    echo "<a href='index.php'>
        <button type='button'>VOLVER</button>
        </a>";
    exit();
}
?>
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=ç, initial-scale=1.0">
    <title>Document</title>
</head>

<body>
    <h1>Esta es la web de la profesora</h1>

    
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
                <td colspan="<?php echo count($columnas); ?>"><label><b>Listado de Clientes</b></label></td>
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