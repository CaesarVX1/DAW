<?php
session_start();
include("conexion.php");

// Capturamos los datos del formulario
$usuario = trim($_POST["usuario"] ?? "");
$pass = $_POST["pass"] ?? "";

// Borramos el acceso anterior antes de comprobar los nuevos datos
unset($_SESSION["usuario"]);
unset($_SESSION["rol"]);

// Vemos que ningún campo esté vacío
if ($usuario == "" || $pass == "") {
    $_SESSION["error_message"] = "Rellena todos los campos";
    header("Location: index.php");
    exit();
}

try {
    // Buscamos primero en la tabla profesor
    $consultaProfesor = "SELECT * FROM profesor WHERE usuario = :usuario AND password = :pass";
    $sqlProfesor = $conn->prepare($consultaProfesor);
    $sqlProfesor->bindParam(":usuario", $usuario);
    $sqlProfesor->bindParam(":pass", $pass);
    $sqlProfesor->execute();
    $profesor_db = $sqlProfesor->fetch(PDO::FETCH_ASSOC);

    if ($profesor_db) {
        $_SESSION["usuario"] = $profesor_db["usuario"];
        // El tipo de acceso se obtiene de la tabla, no del formulario
        $_SESSION["rol"] = "PROFESOR";
        header("Location: profesor.php");
        exit();
    } else {
        // Si no está en profesor, buscamos en estudiante
        $consultaEstudiante = "SELECT * FROM estudiante WHERE usuario = :usuario AND password = :pass";
        $sqlEstudiante = $conn->prepare($consultaEstudiante);
        $sqlEstudiante->bindParam(":usuario", $usuario);
        $sqlEstudiante->bindParam(":pass", $pass);
        $sqlEstudiante->execute();
        $estudiante_db = $sqlEstudiante->fetch(PDO::FETCH_ASSOC);

        if ($estudiante_db) {
            $_SESSION["usuario"] = $estudiante_db["usuario"];
            $_SESSION["rol"] = "ESTUDIANTE";
            header("Location: student.php");
            exit();
        } else {
            $_SESSION["error_message"] = "Usuario / Contraseña incorrectos";
            header("Location: index.php");
            exit();
        }
    }
} catch (PDOException $e) {
    echo "Error en la base de datos: " . htmlspecialchars($e->getMessage());
}
