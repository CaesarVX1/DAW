<?php 

session_start();

include("conexion.php");

// Quitamos el acceso anterior antes de comprobar los nuevos datos
unset($_SESSION["usuario"]);
unset($_SESSION["rol"]);

$usuario = trim($_POST["usuario"] ?? "");
$contraseña = $_POST["contraseña"] ?? "";
$rol = $_POST["rol"] ?? "";

if (empty($usuario) || empty($contraseña) || empty($rol)) {
    $_SESSION['mensaje'] = 'Por favor, rellene todos los campos.';
    header('Location: index.php');
    exit();
}

try {
    // Consulta SQL: Se comprueba el usuario y contraseña en texto plano en la BD

    $consulta = "SELECT * FROM personal WHERE usuario =:usuario AND password =:contrasena AND rol =:rol ";
    $sql = $conn->prepare($consulta); // $sql lo convertimos en un objeto PDOStatement 
    
    // Se vinculan los parámetros
    $sql->bindParam(":usuario", $usuario);
    $sql->bindParam(":contrasena", $contraseña);
    $sql->bindParam(":rol", $rol);

    // Ejecución de la consulta
    $sql->execute();

    // Evaluación del resultado de la consulta
    
    // Su la consulta devuelve filas, significa que coinciden los datos con la BBDD
    if ($sql->rowCount() > 0) {

        $_SESSION['usuario'] = $usuario;
        $_SESSION['rol'] = $rol;
        
        // Buscamos la página del rol en el array de la conexión
        // La misma comprobación sirve para todos los roles
        if (isset($paginasRol[$rol])) {
            header("Location: " . $paginasRol[$rol]);
            exit();
        }

        // Si el rol no tiene página configurada, no dejamos una sesión activa
        unset($_SESSION["usuario"]);
        unset($_SESSION["rol"]);
        $_SESSION["mensaje"] = "El rol no tiene una página asignada.";
        header("Location: index.php");
        exit();

    }else {
    
        $_SESSION["mensaje"] = "Usuario, contraseña o rol incorrectos.";
        header("Location: index.php");
        exit();
    }
} catch (PDOException $e) {

    echo "Error en la base de datos: " . $e->getMessage();
    
}

?>