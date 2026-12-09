
<?php
include("conexion.php");

// Recoger los datos del formulario
$usuario = $_POST["usuario"] ?? "";
$password = $_POST["password"] ?? "";
$rol = $_POST["rol"] ?? "";
$accion = $_POST["accion"] ?? "";

try {
    switch ($accion) {
        // INSERTAR
        case "insertar":

            $sql = "INSERT INTO personal (usuario, password, rol)
                    VALUES (:usuario, :password, :rol)";

            $stmt = $conn->prepare($sql);
            $stmt->execute([
                ":usuario" => $usuario,
                ":password" => $password,
                ":rol" => $rol
            ]);
            break;


        // MODIFICAR
        case "modificar":

            $sql = "UPDATE personal
                    SET password = :password, rol = :rol
                    WHERE usuario = :usuario";

            $stmt = $conn->prepare($sql);
            $stmt->execute([
                ":password" => $password,
                ":rol" => $rol,
                ":usuario" => $usuario
            ]);

            break;

        // ELIMINAR
        case "eliminar":

            $sql = "DELETE FROM personal
                    WHERE usuario = :usuario";

            $stmt = $conn->prepare($sql);
            $stmt->execute([
                ":usuario" => $usuario
            ]);
            break;

        // VOLVER
        case "volver":
            header("Location: index.php");
            exit();
    }
} catch (PDOException $e) {

    die("Error en la base de datos: " . $e->getMessage());
}

// Volver a profesor.php
header("Location: profesor.php");
exit();

?>
