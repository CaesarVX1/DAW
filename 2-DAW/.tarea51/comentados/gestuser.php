<?php
// Iniciamos la sesión para utilizar los datos del usuario
session_start();
// Incluimos la conexión con la base de datos
include('conexion.php');


// Comprobamos si se ha enviado el formulario
if ($_POST) {
    // Recogemos los datos enviados por el formulario
    $usuario = trim($_POST['usuario'] ?? '');
    $password = trim($_POST['password'] ?? '');
    $rol = trim($_POST['rol'] ?? '');


    // Recogemos los botones para saber la operación seleccionada
    $volver = trim($_POST['volver'] ?? '');
    $eliminar = trim($_POST['eliminar'] ?? '');
    $nuevo = trim($_POST['nuevo'] ?? '');
    $modificar = trim($_POST['modificar'] ?? '');

    try {
        // VOLVER: redirigimos a la página principal
        if ($volver) {
            header('Location:index.php');
            exit();
        } // Fin if


        // ELIMINAR: borramos el usuario indicado
        if ($eliminar) {
            if (!empty($usuario) || empty($password) || empty($rol)) {
                // Preparamos la consulta SQL
                $stmt = $conn->prepare("DELETE FROM personal WHERE usuario = :usuario");
                $stmt->bindParam(':usuario', $usuario);
                // Ejecutamos la consulta preparada
                $stmt->execute();
                 if ($stmt->rowCount() > 0) {
                    $_SESSION['message'] = 'El registro se ha eliminado correctamente.';
                } else { // Fin if; siguiente condición
                    $_SESSION['message'] = 'No se pudo eliminar el registro.';
                } // Fin if else
                header('Location: profesor.php');
                exit();
            } else { // Fin if; siguiente condición
                $_SESSION['message'] = 'Debes introducir solo el usuario para eliminar';

                header('Location: profesor.php');
                exit();
            } // Fin if else
        } // Fin if

        // NUEVO: comprobamos los campos e insertamos el usuario
        if ($nuevo) {
            if (!empty($usuario) && !empty($password) && !empty($rol)) {
                // Preparamos la consulta SQL
                $stmt = $conn->prepare("INSERT INTO personal (usuario, password, rol) VALUES (:usuario, :password, :rol);");


                $stmt->bindParam(':usuario', $usuario);
                $stmt->bindParam(':password', $password);
                $stmt->bindParam(':rol', $rol);


                // Ejecutamos la consulta preparada
                $stmt->execute();


                if ($stmt->rowCount() > 0) {
                    $_SESSION['message'] = 'El registro se ha insertado correctamente.';
                } else { // Fin if; siguiente condición
                    $_SESSION['message'] = 'No se pudo insertar el registro.';
                } // Fin if else

                header('Location: profesor.php');


                exit();
            } else { // Fin if; siguiente condición
                $_SESSION['message'] = 'Para insertar debes rellenar todos los campos';


                header('Location: profesor.php');


                exit();
            } // Fin if else
        } // Fin if


        // MODIFICAR: comprobamos los campos y actualizamos el usuario
        if ($modificar) {
            if (!empty($usuario) && !empty($password) && !empty($rol)) {
                // Preparamos la consulta SQL
                $stmt = $conn->prepare("UPDATE personal SET usuario =:usuario, password =:password, rol =:rol WHERE usuario =:usuario");


                $stmt->bindParam(':usuario', $usuario);
                $stmt->bindParam(':password', $password);
                $stmt->bindParam(':rol', $rol);


                // Ejecutamos la consulta preparada
                $stmt->execute();


                if ($stmt->rowCount() > 0) {
                    $_SESSION['message'] = 'El registro se ha modificado correctamente.';
                } else { // Fin if; siguiente condición
                    $_SESSION['message'] = 'No se pudo modificar el registro.';
                } // Fin if else

                header('Location: profesor.php');


                exit();
            } else { // Fin if; siguiente condición
                $_SESSION['message'] = 'Para modificar debes rellenar todos';


                header('Location: profesor.php');


                exit();
            } // Fin if else
        } // Fin if
    } catch (PDOException $e) { // Fin try; recogemos el error
        $_SESSION['message'] = 'Error al guardar los datos: ' . $e->getMessage();
    } // Fin try catch
} // Fin if


?>
