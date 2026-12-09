<?php
// César Valverde Pardo
header('Content-Type: text/plain; charset=UTF-8');

$nombre = trim(filter_input(INPUT_POST, 'nombre') ?? '');
$cif = trim(filter_input(INPUT_POST, 'cif') ?? '');
$direccion = trim(filter_input(INPUT_POST, 'direccion') ?? '');

if ($nombre === '' || $cif === '' || $direccion === '') {
    http_response_code(400);
    echo 'Rellena el nombre, el CIF y la dirección.';
    exit();
} // Fin if

echo "Nombre: $nombre\n";
echo "CIF: $cif\n";
echo "Dirección: $direccion";
