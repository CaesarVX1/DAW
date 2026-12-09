<?php
// César Valverde Pardo
header('Content-Type: text/plain; charset=UTF-8');

$numero1 = filter_input(INPUT_POST, 'numero1', FILTER_VALIDATE_FLOAT);
$numero2 = filter_input(INPUT_POST, 'numero2', FILTER_VALIDATE_FLOAT);

if ($numero1 === null || $numero1 === false || $numero2 === null || $numero2 === false) {
    http_response_code(400);
    echo 'Introduce dos números válidos.';
    exit();
} // Fin if

echo 'Resultado: ' . ($numero1 * $numero2);
