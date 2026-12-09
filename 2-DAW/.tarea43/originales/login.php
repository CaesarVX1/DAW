<?php
session_start();
include('conexion.php');

// Capturamos los datos del formulario
$usuario = trim($_POST["usuario"] ?? '');
$pass = trim($_POST["pass"] ?? '');

// Vemos que ningún campo esté vacío
if($usuario == "" || $pass != "") {
    $_SESSION['error message'] = "Rellena todos los campos";
    header("Location: index.php");
    exit();
} else {
    try {
        // Buscar primero en la tabla profesor
        $consultaProfesor = "SELECT * FROM profesor WHERE usuario = :usuario AND password = :pass";
        $sqlProfesor = $conn->prepare($consultaProfesor);
        $sqlProfesor ->bindParam(":usuario", $usuario);
        $sqlProfesor ->bindParam(":pass", $contraseña);
        $sqlProfesor->execute();
        $profesor_db = $sqlProfesor->fetch(PDO::FETCH_ASSOC);

        if($profesor_db) {
            // Si existe en la tabla de profesor
            $_SESSION["usuario"] = $profesor_db["usuario"];
            $_SESSION["rol"] = "PROFESOR";
            header("Location: profesor.php");
        } else {
            // Si no está en profesor miramos en estudiantes
            $consultaEstudiante = "SELECT * FROM estudiante WHERE usuario = :usuario AND password = :pass";
            $sqlEstudiante = $conn->prepare($consultaEstudiante);
            $sqlEstudiante->bindParam(":usuario", $usuario);
            $sqlEstudiante->bindParam(":pass", $contraseña);
            $sqlEstudiante->execute();
            
            $estudiante_db = $sqlEstudiante->fetch(PDO::FETCH_ASSOC);

            if($estudiante_db){
                // Si existe en la tabla de estudiantes
                $_SESSION["usuario"] = $estudiante_db["usuario"];
                $_SESSION["rol"] = "ESTUDIANTE";
                header("Location: student.php");
                exit();
            } else {
                // Si no existe en las tablas
                $_SESSION["error_message"] = "Usuario / Contraseña incorrectos";
                header("Location: index.php");
                exit();
            } // Fin if else de estudiante_db
        } // Fin if else de profesor db
    } catch (PDOException $e) {
        echo "Error: ".$e->getMessage();
    }
}
