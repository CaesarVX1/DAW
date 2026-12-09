<?php
session_start();

// Comprobamos que ha iniciado sesión y que es la profesora
if (!isset($_SESSION["usuario"]) || !isset($_SESSION["rol"]) || $_SESSION["rol"] != "PROFESOR") {
    header("Location: index.php");
    exit();
}

include("conexion.php");

// Recogemos los datos del formulario después de incluir la conexión
$usuario = trim($_POST["usuario"] ?? "");
$password = $_POST["password"] ?? "";
$rol = $_POST["rol"] ?? "";
$accion = $_POST["accion"] ?? "";

// VOLVER no necesita los datos del formulario
if ($accion == "volver") {
    header("Location: index.php");
    exit();
}

// Para eliminar solo necesitamos el usuario
if ($usuario == "") {
    $_SESSION["mensaje"] = "Introduce el usuario.";
    header("Location: profesor.php");
    exit();
}

// Para insertar o modificar comprobamos el formulario completo
if ($accion == "insertar" || $accion == "modificar") {
    if ($password == "" || ($rol != "PROFESOR" && $rol != "DELEGADO" && $rol != "ESTUDIANTE")) {
        $_SESSION["mensaje"] = "Para insertar o modificar rellena todos los campos con un rol válido.";
        header("Location: profesor.php");
        exit();
    }
}

try {
    switch ($accion) {
        // INSERTAR: añadimos un nuevo usuario
        case "insertar":
            $sql = "INSERT INTO personal (usuario, password, rol) VALUES (:usuario, :password, :rol)";
            $stmt = $conn->prepare($sql);
            $stmt->execute([":usuario" => $usuario, ":password" => $password, ":rol" => $rol]);
            $_SESSION["mensaje"] = "Usuario insertado correctamente.";
            break;

        // MODIFICAR: cambiamos la contraseña y el rol del usuario indicado
        case "modificar":
            $sql = "UPDATE personal SET password = :password, rol = :rol WHERE usuario = :usuario";
            $stmt = $conn->prepare($sql);
            $stmt->execute([":password" => $password, ":rol" => $rol, ":usuario" => $usuario]);
            if ($stmt->rowCount() > 0) {
                $_SESSION["mensaje"] = "Usuario modificado correctamente.";
            } else {
                $_SESSION["mensaje"] = "No se ha modificado ningún dato: el usuario no existe o los datos ya eran iguales.";
            }
            break;

        // ELIMINAR: borramos solo el usuario indicado
        case "eliminar":
            $sql = "DELETE FROM personal WHERE usuario = :usuario";
            $stmt = $conn->prepare($sql);
            $stmt->execute([":usuario" => $usuario]);
            if ($stmt->rowCount() > 0) {
                $_SESSION["mensaje"] = "Usuario eliminado correctamente.";
            } else {
                $_SESSION["mensaje"] = "El usuario no existe.";
            }
            break;

        default:
            $_SESSION["mensaje"] = "Selecciona una operación válida.";
    } // Fin switch
} catch (PDOException $e) {
    // Guardamos el error y volvemos al formulario
    $_SESSION["mensaje"] = "No se ha podido realizar la operación. Comprueba los datos y que el usuario no esté repetido.";
}

// Después de cada operación volvemos al listado de la profesora
header("Location: profesor.php");
exit();
