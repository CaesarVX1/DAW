<?php

// Iniciamos la sesión para utilizar los datos del usuario
session_start();

// Incluimos la conexión con la base de datos
include('conexion.php');



// 1. Captura y limpieza inicial de datos enviados por POST

$usuario = trim($_POST["usuario"] ?? ""); 

$pass = $_POST["password"] ?? "";

$rol = $_POST["rol"];

// Verificar que los campos no estén vacíos

if (empty($usuario) || empty($pass) || empty($rol)) {

    $_SESSION['message'] = 'Por favor, rellene todos los campos.';

    header('Location: index.php');

    exit();

} // Fin if



try {

    // 2. Consulta SQL: Comprobamos el usuario Y la contraseña (en texto plano) en la BD

    $consulta = "SELECT * FROM personal WHERE usuario = :usuario AND password = :pass AND rol = :rol";

    $sql = $conn->prepare($consulta); // $sql es un objeto PDOStatement

    

    // 3. Vinculación de parámetros

    $sql->bindParam(":usuario", $usuario);

    $sql->bindParam(":pass", $pass);

    $sql->bindParam(":rol", $rol);

    

    // 4. Ejecución de la consulta

    $sql->execute();

    

    // 5. Evaluación del resultado de la consulta

    // Si la consulta devuelve filas, significa que coinciden ambos datos en la BD

    if ($sql->rowCount() > 0) {

        // Obtenemos los datos del registro como array asociativo (opcional por si se necesitan más datos)

        // $usuario_db = $sql->fetch(PDO::FETCH_ASSOC);

        

        // Autenticación correcta: Iniciamos sesión

        $_SESSION['usuario'] = $usuario;

        if($rol === 'PROFESOR'){
            header("Location: profesor.php");
            exit();
        }elseif ($rol === 'DELEGADO') { // Fin if; siguiente condición
            header("Location: delegado.php");
            exit();
        }elseif($rol === 'ESTUDIANTE'){ // Fin if else; siguiente condición
            header("Location: student.php");
            exit();
        } // Fin if else
        header("Location: index.php");
        exit();

    } // Fin if

    

    // Si rowCount() es 0, significa que el usuario, la contraseña o ambos están mal

    $_SESSION['message'] = 'Usuario o contraseña incorrectos.';

    header('Location: index.php'); 

    exit(); 



} catch (PDOException $e) { // Fin try; recogemos el error

    // Para entornos de desarrollo en el aula, mostramos el error:

    echo "Error en la base de datos: " . $e->getMessage();

} // Fin try catch

?>
