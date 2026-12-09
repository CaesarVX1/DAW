<?php
$host = "localhost";
$bd = "instituto";
$usuario = "root";
$password = "";

try {
    $conn = new PDO(
        "mysql:host=$host;dbname=$bd;charset=utf8",
        $usuario,
        $password
    );
    $conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (PDOException $e) {
    die("Error de conexión: " . $e->getMessage());
}
?>